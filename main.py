from analytics import calculate_kpis
from database import create_table, insert_production
from datetime import date

create_table()

today = date.today().isoformat()

production_lines = [
    {
        "name": "Assembly Line 1",
        "target": 1200,
        "produced": 1145,
        "defects": 12,
        "downtime": 47,
        "shift_hours": 8
    },
    {
        "name": "Assembly Line 2",
        "target": 1200,
        "produced": 950,
        "defects": 45,
        "downtime": 85,
        "shift_hours": 8
    },
    {
        "name": "Assembly Line 3",
        "target": 1200,
        "produced": 1250,
        "defects": 5,
        "downtime": 15,
        "shift_hours": 8
    },
    {
        "name": "Assembly Line 4",
        "target": 1200,
        "produced": 1080,
        "defects": 18,
        "downtime": 55,
        "shift_hours": 8
    }
]

for line in production_lines:

    results = calculate_kpis(
        line["target"],
        line["produced"],
        line["defects"],
        line["downtime"],
        line["shift_hours"]
    )

    insert_production(today, line)

    print("\n==============================")
    print(line["name"])
    print("==============================")

    print(f"Attainment: {results['attainment']}%")
    print(f"Good Units: {results['good_units']}")
    print(f"Defect Rate: {results['defect_rate']}%")
    print(f"Availability: {results['availability']}%")
    print(f"Cycle Time: {results['cycle_time']} seconds")

    if results["attainment"] >= 100:
        print("Status: EXCELLENT")

    elif results["attainment"] >= 95:
        print("Status: WARNING")

    else:
        print("Status: CRITICAL")