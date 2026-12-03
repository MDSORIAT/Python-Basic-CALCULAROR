#calculator in python

num1 = float(input("Enter The 1st Number: "))
oparator = input("Enter Oparator (+, -, *, /, %): ")
num2 = float(input("Enter The 2st Number: "))

if oparator == '+':
    print(num1 + num2)
elif oparator == '-':
    print(num1 - num2)
elif  oparator == '*':
    print(num1 * num2)
elif  oparator == '/':
    print(num1 / num2)
else:
    print("INVALID OPARATION")