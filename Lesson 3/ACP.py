total_days = int(input("Enter total number of working days: "))
absent_days = int(input("Enter total number of days absent: "))

present_days = total_days - absent_days

percentage = (present_days / total_days) * 100

print(f"\nAttendance Percentage: {percentage:.2f}%")

if percentage < 75:
    print("Status: Not eligible to sit in the exam.")
else:
    print("Status: Eligible to sit in the exam.")
