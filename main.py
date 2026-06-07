number = int(input("Enter a positive integer: "))

product = 1
reverse = 0
original_number = number
sum = 0

while number > 0:
    sum = sum + (number % 10)
    number = number // 10

print("Sum of the digits = ", sum)


while original_number > 0:
    digit = original_number % 10
    product = product * digit
    reverse = (reverse * 10) + digit
    original_number = original_number // 10


if number == reverse:
    print(f"{number} IS a palindrome!")
else:
    print(f"{number} is NOT a palindrome.")


largest = 0
smallest = 9
even_count = 0
odd_count = 0
temp = number

while temp > 0:
    digit = temp % 10

    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit

    if digit % 2 == 0:
        even_count = even_count + 1
    else:
        odd_count = odd_count + 1

    temp = temp // 10


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print(f"Original: {number}")
print(f"Product: {product}")
print(f"Reversed: {reverse}")
print(f"Original: {number}")
print(f"Largest digit: {largest}")
print(f"Smallest digit: {smallest}")
print(f"Even digits: {even_count}")
print(f"Odd digits: {odd_count}")
print(f"Factorial of {number}: {factorial(number)}")
