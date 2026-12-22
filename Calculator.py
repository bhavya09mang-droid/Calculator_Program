num1=input("Enter first number: \n")
operator=input("Enter operator: \n")
num2=input("Enter second number: \n")
if operator == '+':
    result=num1+num2
    print(result)
elif operator == '-':
    result=num1-num2
    print(result)
elif operator == '*':
    result=num1*num2
    print(result)
elif operator == '/':
    result=float(num1/num2)
    print(result)
else:
    print("Invalid operator")

    