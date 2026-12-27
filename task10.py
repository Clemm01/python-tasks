# Write a program that takes the date of birth of a person and the program outputs the age in terms of years,months,days TODAY.datetime

from datetime import datetime
import calendar

def calculate_age(dob_input):
    dob = datetime.strptime(dob_input, "%Y-%m-%d").date()
    today = datetime.today().date()

    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        months -= 1
        prev_month = today.month - 1 if today.month > 1 else 12
        prev_year = today.year if today.month > 1 else today.year - 1
        days += calendar.monthrange(prev_year, prev_month)[1]

    if months < 0:
        years -= 1
        months += 12

    return f"You are {years} years, {months} months, and {days} days old."


dob_str = input("Enter your date of birth (YYYY-MM-DD): ")
print(calculate_age(dob_str))