def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b

choice = input("Enter your choice (add,sub,multiply,divide): ")
try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
except ValueError:
    print("ValueError!")
if choice == "add":
    result = add(num1,num2)
    print(f"Result: {result}")
elif choice == "sub":
    result = sub(num1,num2)
    print(f"Result: {result}")
elif choice == "divide":
    try:
        result = div(num1,num2)
        print(f"Result: {result}")
    except ZeroDivisionError:
        print("ZeroDivisionError!")
elif choice == "multiply":
    result = mul(num1,num2)
    print(f"Result: {result}")
else:
    print("Error!")