# Break/Continue in Loops
# 1. Break Statement
for number in range(1,11):
    if number == 5:
        print("Breaking the loop at number:", number)
        break
    print("Current number:", number)

# 2. Continue Statement
for number in range(1,11): 
    if number % 2 == 0:
        continue
    print("Current odd number:", number)