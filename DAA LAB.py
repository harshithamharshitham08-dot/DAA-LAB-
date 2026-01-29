# write a program to check if a number is even or odd

num = int(input("Enter a number:"))
if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is odd")


# create a python function that returns the square of a number

def square(num):
    return num * num
number = int(input("Enter a number:"))
print("Square is:", square(number))

# write a python program to find the largest of the 3 numbers

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
if num1 >= num2 and num1 >= num3:
    largest = num1
elif num2 >= num1 and num2 >= num3:
    largest = num2
else:
    largest = num3
print(f"The largest number is: {largest}")

# Write a python program to calculate the sum of all the elements in a list

numbers = [10, 20, 30, 40, 50]
total = 0
for num in numbers:
    total += num
print("Sum of all elements:", total)

#Write a python program to reverse a string

text = input("Enter a string: ")
reversed_text = text[::-1]
print("Reversed string:", reversed_text)

# Write a  program to check if the given word is a palindrome

word = input("Enter a word: ")
word_lower = word.lower()
if word_lower == word_lower[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")

# Write a python program to find the factorial of a number using recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
num = int(input("Enter a number: "))
print("Factorial of", num, "is:", factorial(num))

# Write a program to check if the given number is Prime number

num = int(input("Enter a number: "))
if num <= 1:
    print("Not a prime number")
else:
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print("Prime number")
    else:
        print("Not a prime number")

# Program for Sequential (Linear) Search

arr = [10, 25, 39, 45, 57, 60]   # sample list
key = int(input("Enter the element to search: "))

found = False

for i in range(len(arr)):
    if arr[i] == key:
        found = True
        print("Element found at position:", i)
        break

if not found:
    print("Element not found in the list")



