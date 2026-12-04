# Hey, this is test out different mathematical operands in python 
import math

a = 3
b = 4
print (a+b, a-b, a*b, a/b, a**b, a//b, a%b)

# This is to show declaration of variables and printing them out. And the use of the input function.
name = input("What is your name? ")
family_name = input("What is your family name? ")
country = input("What is your country? ")
print(f"My name is {name} {family_name} and I am from {country}. I am enjoying 30 days of python.")

# This is to test out the function that check the data type of values.
print(type(9.8))
print(type(3.14))
print(type(4-4j))
print(type(['Asabeneh', 'Python', 'Finland']))
print(type(name))
print(type(family_name))
print(type(country))

# Finding the Euclidisian Distance between points (2,3) and (10,8)
point_a = (2,3)
point_b = (10,8)

distance = math.sqrt((point_b[0] - point_a[0]) + (point_b[1] - point_a[1]))
print(f"The Euclidisian distance is {distance}")