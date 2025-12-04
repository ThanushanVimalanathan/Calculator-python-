# Python Calculator

operator = input("Enter an Operator (+ - /  *): ")
   
if operator == "+" or operator == "-" or operator == "/" or operator == "*":
    num1 = float(input("Enter the 1st number : "))
    num2 = float(input("Enter the 2nd number : "))

    if operator == "+":
      print(num1 + num2)
    elif operator == "-":
      print(num1 - num2)
    elif operator == "/":
      print(num1 / num2)
    elif operator == "*":
      print(num1 * num2)
    else:
      print("Invalid Operator!!!")

else:
    print("Invalid operators!")