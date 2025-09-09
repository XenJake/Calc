print("Welcome to the calculator")
print("------------------------------")
print("1. Subtraction)
print("2. Addition")
print("3. Division")
print("4. Multiplication")
command = int(input("Select an operation "))
print(command)
if command == "1":
  sub1 = int(input("First number: "))
  sub2 = int(input("Second number: "))
  sub = sub1-sub2
  print(sub)
elif command == "2":
  add1 = int(input("First number: "))
  add2 = int(input("Second number: "))
  add = add1+add2
  print(add)
elif command == "3":
  div1 = int(input("First number: "))
  div2 = int(input("Second number: "))
  div = div1/div2
  print(div)
elif command == "4":
  mul1 = int(input("First number: "))
  mul2 = int(input("Second number: "))
  mult = mul1*mul2
  print(mult)
else:
  print("Your command is not recognized"
