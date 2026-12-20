"""Ready-mix split optimization and multi-pour fleet scheduling."""
import argparse
import csv
import json
import math


def fill_first(order_yd3, capacity_yd3):
    if order_yd3 <= 0 or capacity_yd3 <= 0:
        raise ValueError("order and capacity must be positive")
    loads = []
    remaining = order_yd3
    while remaining > 1e-9:
        load = min(capacity_yd3, remaining)
        loads.append(load)
        remaining -= load
    return loads


def even_split(order_yd3, capacity_yd3):
    count = math.ceil((order_yd3 - 1e-12) / capacity_yd3)
    return [order_yd3 / count] * count


def fee_for(loads, threshold_yd3, fee):
    return sum(fee for load in loads if load < threshold_yd3 - 1e-9)


def compare_strategies(order_yd3, capacity_yd3=10.0, threshold_yd3=5.0, short_load_fee=150.0):
    fill = fill_first(order_yd3, capacity_yd3)
    even = even_split(order_yd3, capacity_yd3)
    fill_fee = fee_for(fill, threshold_yd3, short_load_fee)
    even_fee = fee_for(even, threshold_yd3, short_load_fee)
    return {
        "order_yd3": order_yd3,
        "capacity_yd3": capacity_yd3,
        "threshold_yd3": threshold_yd3,
        "fill_first_loads": fill,
        "fill_first_fee": fill_fee,
        "even_split_loads": even,
        "even_split_fee": even_fee,
        "saving_yd3_fee": fill_fee - even_fee,
        "recommended": "even_split" if even_fee < fill_fee else "fill_first",
    }


def schedule_pours(rows, capacity_yd3=10.0, threshold_yd3=5.0, short_load_fee=150.0,
                   truck_count=2, round_trip_min=60.0, placement_yd3_min=0.5,
                   load_gap_min=10.0, price_per_yd3=150.0):
    if truck_count < 1 or placement_yd3_min <= 0:
        raise ValueError("truck_count and placement rate must be positive")
    available = [0.0] * truck_count
    schedule, summaries = [], []
    for row in rows:
        order = float(row["order_yd3"])
        comparison = compare_strategies(order, capacity_yd3, threshold_yd3, short_load_fee)
        loads = comparison[comparison["recommended"] + "_loads"]
        previous_arrival = None
        pour_finish = 0.0
        for index, load in enumerate(loads, 1):
            truck = min(range(truck_count), key=lambda i: available[i])
            earliest = float(row.get("earliest_start_min") or 0) if index == 1 else previous_arrival + load_gap_min
            arrival = max(earliest, available[truck])
            finish = arrival + load / placement_yd3_min
            available[truck] = finish + round_trip_min
            previous_arrival = arrival
            pour_finish = max(pour_finish, finish)
            schedule.append({
                "pour_id": row["pour_id"], "load_index": index, "truck_id": truck + 1,
                "load_yd3": round(load, 4), "arrival_min": round(arrival, 2),
                "finish_min": round(finish, 2),
                "short_load_fee": short_load_fee if load < threshold_yd3 - 1e-9 else 0.0,
            })
        summaries.append({
            "pour_id": row["pour_id"], "order_yd3": order, "truck_loads": len(loads),
            "strategy": comparison["recommended"], "short_load_fees": comparison[comparison["recommended"] + "_fee"],
            "material_cost": order * price_per_yd3, "estimated_total": order * price_per_yd3 + comparison[comparison["recommended"] + "_fee"],
            "pour_finish_min": round(pour_finish, 2),
        })
    return schedule, summaries


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--capacity", type=float, default=10.0)
    parser.add_argument("--threshold", type=float, default=5.0)
    parser.add_argument("--fee", type=float, default=150.0)
    parser.add_argument("--trucks", type=int, default=2)
    parser.add_argument("--round-trip", type=float, default=60.0)
    parser.add_argument("--placement-rate", type=float, default=0.5)
    args = parser.parse_args(argv)
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    schedule, summaries = schedule_pours(rows, capacity_yd3=args.capacity, threshold_yd3=args.threshold,
        short_load_fee=args.fee, truck_count=args.trucks, round_trip_min=args.round_trip,
        placement_yd3_min=args.placement_rate)
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(schedule[0]))
        writer.writeheader(); writer.writerows(schedule)
    with open(args.summary, "w", encoding="utf-8") as f:
        json.dump(summaries, f, indent=2)
    print(json.dumps(summaries, indent=2))


if __name__ == "__main__":
    main()
