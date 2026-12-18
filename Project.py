print("===Project===\n\n")

print("Finding subsets")
num=int(input("Enter how many elements to find subsets: "))
subsets=2**num
print(f"A set with {num} elements has {subsets} subsets\n")

print("Enumerating sets")
print("Set = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)")
original=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
new=set()
binary=int(input("Enter a number for bitmasking: "))
bina=bin(binary)[2:]
print(bina)
for i in range(1, len(bina)+1):
    temp=bina[-i]
    if temp=="1":
        new.add(original[i-1])
    else:
        continue

print(new)
print("\n")
print("Bit Probe")

num1=int(input("Enter a number: "))
place=int(input("Enter the place: "))
print(bin(num1)[2:])
for i in range(0, place-1):
    num1>>=1

if num1&1==1:
    print("This bit is ON")

else:
    print("This bit is OFF")

print("\nBit difference")

num1=int(input("Enter a number: "))
num2=int(input("Enter 2nd number: "))

print(f"The binary value of {num1} is {bin(num1)[2:]} whereas binary value of {num2} is {bin(num2)[2:]}")
dif=num2^num1

guess=int(input("Enter binary difference guess: "))

if guess==dif:
    print(f"Correct! Their binary difference is {dif}")

else:
    print(f"Wrong. Their binary difference is {dif}")

print(f"Binary value of difference is {bin(dif)[2:]}")