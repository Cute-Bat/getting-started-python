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

    # print(calculate_pay(25, 20))

def calculate_monthly_pay(wk_1_hours, wk_2_hours, wk_3_hours, wk_4_hours, pay_per_hour):
    week1_pay = calculate_pay(wk_1_hours, pay_per_hour)
    #return week1_pay
    #print(week1_pay)
    week2_pay = calculate_pay(wk_2_hours, pay_per_hour)
    #return week2_pay
    #print(week2_pay)
    week3_pay = calculate_pay(wk_3_hours, pay_per_hour)
    #return week3_pay
    #print(week3_pay)
    week4_pay = calculate_pay(wk_4_hours, pay_per_hour)
    #return week4_pay
    #print(week4_pay)
    #return week1_pay and week2_pay and week3_pay and week4_pay
    monthly_pay = week1_pay + week2_pay + week3_pay + week4_pay
    #print(monthly_pay)
        # use 'return' ONLY here or you don't get the right result!!!
    return monthly_pay

print(calculate_monthly_pay(40, 50, 35, 40, 50))

# Worked 40 hours at $20 an hour
    # print(calculate_pay(40,20))
# Worked 50 hours at $20 an hour
    # print(calculate_pay(50,20))
# Worked 40 hours at $12 an hour
    # print(calculate_pay(40,12))