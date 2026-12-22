def calculate_kpis(target, produced, defects, downtime, shift_hours):

    shift_minutes = shift_hours * 60

    operating_minutes = shift_minutes - downtime

    attainment = (produced / target) * 100

    good_units = produced - defects

    defect_rate = (defects / produced) * 100

    availability = (operating_minutes / shift_minutes) * 100

    cycle_time = (operating_minutes * 60) / produced

    return {
        "attainment": round(attainment, 2),
        "good_units": good_units,
        "defect_rate": round(defect_rate, 2),
        "availability": round(availability, 2),
        "cycle_time": round(cycle_time, 2)
    }

if __name__ == "__main__":

    results = calculate_kpis(1200, 1145, 12, 47, 8)

    print(results)