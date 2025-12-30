current_hour = int(input("Enter the current hour (0-23): "))
wait_hours = int(input("Enter the number of hours to wait: "))

alarm_time = (current_hour + wait_hours) % 24

print(f"\nYour alarm will go off at {alarm_time}:00")
