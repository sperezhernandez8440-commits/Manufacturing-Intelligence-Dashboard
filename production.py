production_target = 1200
units_produced = 1145
defective_units = 12
downtime_minutes = 47
shift_hours = 8

print("Manufacturing Intelligence Dashboard")
print("Production Target:", production_target)
print("Units Produced:", units_produced)
print("Defective Units:", defective_units)
print("Downtime:", downtime_minutes)
print("Shift Hours:", shift_hours)

# Manufacturing performance calculations

production_attainment = (units_produced / production_target) * 100

production_shortfall = production_target - units_produced

good_units = units_produced - defective_units

defect_rate = (defective_units / units_produced) * 100

shift_minutes = shift_hours * 60

operating_minutes = shift_minutes - downtime_minutes

availability = (operating_minutes / shift_minutes) * 100

average_cycle_time = (operating_minutes * 60) / units_produced

print("\n================================")
print("MANUFACTURING PERFORMANCE REPORT")
print("================================")

print(f"Production Attainment: {production_attainment:.2f}%")
print(f"Production Shortfall: {production_shortfall} units")
print(f"Good Units: {good_units}")
print(f"Defect Rate: {defect_rate:.2f}%")
print(f"Operating Time: {operating_minutes} minutes")
print(f"Availability: {availability:.2f}%")
print(f"Average Cycle Time: {average_cycle_time:.2f} seconds")

# Production performance alerts

print("\nPRODUCTION STATUS")

if production_attainment >= 100:
    print("EXCELLENT - Production target achieved")

elif production_attainment >= 95:
    print("WARNING - Production slightly below target")

else:
    print("CRITICAL - Production significantly behind target")

    # Downtime monitoring

if downtime_minutes > 60:
    print("CRITICAL - Excessive equipment downtime")

elif downtime_minutes > 30:
    print("WARNING - Investigate equipment downtime")

else:
    print("NORMAL - Downtime within acceptable limits")


# Quality monitoring

if defect_rate > 3:
    print("CRITICAL - Quality investigation required")

elif defect_rate > 1:
    print("WARNING - Review product quality")

else:
    print("NORMAL - Quality within acceptable limits")