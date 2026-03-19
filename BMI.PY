height=int(input("enter your height in centimetres:"))
weight=int(input("enter your mass in kilograms:"))
BMI=weight/(height/100)**2
if BMI <= 18.4:
    print("you are underweight")
elif BMI <= 24.9:
    print("You are healthy")
elif BMI <= 29.9:
    print("You are overweight")
elif BMI <=34.9:
    print("You are severely overweight")
else:
    print("you are obese")
import datetime
print(datetime.datetime.now())
import calendar
print(calendar.calendar(2026))