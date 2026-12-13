print("Bit Difference")

num=int(input("Enter a number: "))
num1=int(input("Enter 2nd number: "))

print(f"The binary value of {num} is {bin(num)[2:]} whereas binary value of {num1} is {bin(num1)[2:]}")
dif=num^num1

guess=int(input("Enter binary difference guess: "))

if guess==dif:
    print(f"Correct! Their binary difference is {dif}")

else:
    print(f"Wrong. Their binary difference is {dif}")

print(f"Binary value of difference is {bin(dif)[2:]}")