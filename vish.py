rent =int(input("enter your room rent="))


food= int(input("enter the amount of food ="))

electricity_charge =int(input("enter the toral of electricity charge="))

person=int(input("enter the total student="))

total_bill=electricity_charge*10

total_amount=(food+rent+total_bill)//person

print(total_amount)

