# Write function here
def calculate_pay (hours_worked, pay_per_hour):
    regular_pay = 40 * pay_per_hour
    if hours_worked > 40: # more then 40 hrs
        overtime_hours = hours_worked - 40
        overtime_pay = overtime_hours * pay_per_hour * 2
        return overtime_pay + regular_pay
    elif hours_worked == 40: # precisely 40 hrs
        return regular_pay
    else: # less then 40 hrs
        salary = hours_worked * pay_per_hour
        return salary

print(calculate_pay(25, 20))

# Worked 40 hours at $20 an hour
    # print(calculate_pay(40,20))
# Worked 50 hours at $20 an hour
    # print(calculate_pay(50,20))
# Worked 40 hours at $12 an hour
    # print(calculate_pay(40,12))