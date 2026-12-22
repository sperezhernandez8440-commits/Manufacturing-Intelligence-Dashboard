import random
from datetime import date, timedelta
from database import create_table, insert_production


def generate_history():

    random.seed(42)

    production_lines = [
        {
            "name": "Assembly Line 1",
            "downtime_range": (15, 50),
            "defect_range": (0.005, 0.015),
            "cycle_time": 22
        },
        {
            "name": "Assembly Line 2",
            "downtime_range": (45, 110),
            "defect_range": (0.025, 0.055),
            "cycle_time": 25
        },
        {
            "name": "Assembly Line 3",
            "downtime_range": (5, 25),
            "defect_range": (0.002, 0.009),
            "cycle_time": 21
        },
        {
            "name": "Assembly Line 4",
            "downtime_range": (25, 75),
            "defect_range": (0.010, 0.030),
            "cycle_time": 24
        }
    ]

    create_table()

    today = date.today()

    for days_ago in range(89, -1, -1):

        production_date = today - timedelta(days=days_ago)

        for line in production_lines:

            downtime = random.randint(
                *line["downtime_range"]
            )

            defect_rate = random.uniform(
                *line["defect_range"]
            )

            shift_hours = 8

            operating_minutes = (
                shift_hours * 60
            ) - downtime

            cycle_time = random.uniform(
                line["cycle_time"] - 1,
                line["cycle_time"] + 1
            )

            produced = int(
                operating_minutes * 60 / cycle_time
            )

            defects = int(produced * defect_rate)

            record = {
                "name": line["name"],
                "target": 1200,
                "produced": produced,
                "defects": defects,
                "downtime": downtime,
                "shift_hours": shift_hours
            }

            insert_production(
                production_date.isoformat(),
                record
            )

    print("Historical manufacturing data generation complete.")


if __name__ == "__main__":
    generate_history()

    