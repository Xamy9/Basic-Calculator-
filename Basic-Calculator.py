# Display calculator's name
print("XAMY9 CALCULATOR")


# Operator options
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

# Get user to choose an operator 
operator = input(("Choose an operator(+,-,*,/): "))


#Get numbers
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

# Perform calculations
if operator == "+":
   print("Result:",(x + y))
   
elif operator == "-":
   print("Result:",(x - y))
   
elif operator =="*":
   print("Result:",(x * y))
   
elif operator =="/":
   print("Result:",(x / y))
   
else:
   print("INVALID INPUT")
