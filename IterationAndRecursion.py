#Samantha Cameorn
#C261
#Lab: Iterative and Recursive

def factorial_iterative(n):
    result = 1
    for n in range(1, n + 1):
        result *= n
    return result

def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

#Testing both functions
numbers = [5, 10, 25, 50, 100]

print("Iterative results:")
for num in numbers:
    print(f"{num}! = {factorial_iterative(num)}")

print("\nRecursive results:")
for num in numbers:
    print(f"{num}! = {factorial_recursive(num)}")
