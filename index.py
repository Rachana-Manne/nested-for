# Create a Python script that uses a for loop to iterate over a list of numbers, printing each number and its square
l=[1,2,3,4]
for x in l:
    square= x**2
    print(x,square)
# Write a Python function that takes a string as input and uses a for loop to print each character in the string, along with its index.
n=input("enter a string:")
for x in range(len(n)):
    print(x,n[x])
# Use a for loop to find and print the sum of all even numbers in a given list of integers
n=[1,2,3,4]
sum_of_even=0
for x in n:
    if x%2==0:
       sum_of_even+=x
print(sum_of_even)
# Implement a Python program that utilizes a for loop to iterate over a dictionary, printing each key-value pair.
phone_num={
    "rachana":987654322,
    "vinnu":1238904746,
    "navya":789654321
}
for name, number in phone_num.items():
    print(name, number)
# Generate a list of numbers from 1 to 100 using a for loop, then use another loop to print the numbers that are divisible by 3 or 5.
for x in range(1,101):
    if x%3==0 or x%5==0:
        print(x)
    

