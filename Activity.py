num=int(input("Enter how many elements to find subsets: "))
guess=int(input("Enter how many subsets u think will be: "))

subsets=2**num

if guess==subsets:
    print(f"You are correct! {num} elements has {subsets} subsets")

else:
    print(f"You are wrong. {num} elements has {subsets} subsets")

print("\n\nBinary subset selector\n")

print(f"Mask 5 = binary {bin(5)[2:]} selects positions 2 and 0")