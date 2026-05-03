def calculator(a, o, b):
    if o == "1" :
        return f"{a} + {b} = {a + b}  "
    elif o == "2":
        return f"{a} - {b} = {a - b}  "
    elif o == "3":
        return f"{a} * {b} = {a * b}  "
    else:
        return f"{a} / {b} = {a / b}  "
    

a = int(input("Enter Number:"))
print("Chose operator: 1) +  -- 2) - -- 3) * -- 4) /")
o = input(":")
b = int(input("Enter Number:"))
print(calculator(a,o,b))