from typing import List, Dict
from dataclasses import dataclass


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    if len(print_jobs) == 0:
        return {"print_order": [], "total_time": 0}

    jobs = [
        PrintJob(
            id=job["id"],
            volume=job["volume"],
            priority=job["priority"],
            print_time=job["print_time"],
        )
        for job in print_jobs
    ]

    printer_constraints = PrinterConstraints(
        max_volume=constraints["max_volume"], max_items=constraints["max_items"]
    )

    jobs.sort(key=lambda job: job.priority)

    print_order = []
    total_time = 0

    current_group = []
    current_volume = 0

    for job in jobs:
        can_add_by_volume = (
            current_volume + job.volume <= printer_constraints.max_volume
        )
        can_add_by_items = len(current_group) < printer_constraints.max_items

        if can_add_by_volume and can_add_by_items:
            current_group.append(job)
            current_volume += job.volume
        else:
            group_time = max(item.print_time for item in current_group)
            total_time += group_time

            for item in current_group:
                print_order.append(item.id)

            current_group = [job]
            current_volume = job.volume

    if len(current_group) > 0:
        group_time = max(item.print_time for item in current_group)
        total_time += group_time

        for item in current_group:
            print_order.append(item.id)

    return {"print_order": print_order, "total_time": total_time}


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
    ]

    constraints = {"max_volume": 300, "max_items": 2}

    print("Тест 1:")
    print(optimize_printing(test1_jobs, constraints))

    print("Тест 2:")
    print(optimize_printing(test2_jobs, constraints))

    print("Тест 3:")
    print(optimize_printing(test3_jobs, constraints))


if __name__ == "__main__":
    test_printing_optimization()
