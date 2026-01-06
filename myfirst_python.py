#creating a simple calculator
num_1=int(input("the first number"))
num_2=int(input("the second number "))

operation=input(" what operation do you want to take on these numbers")

if operation == "+":
   sum = num_1 + num_2
   print(sum)
elif operation == "-":
     difference = num_1 - num_2
     print(differenc)
elif operation == "÷":
     qoutient = num_1/num_2
     print(qoutient)
elif operation == "×":
     product = num_1 * num_2
     print(product)
else:
     print("wrong operation inputed")
