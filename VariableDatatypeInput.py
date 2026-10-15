# Variable
a = 5
print(a);
b = 12
print(b);
c = 10.34
print(c);
x="Python"
print(x);
y=True
print(y);
num=45645464654654654564654654654564
print(num);
# Datatype
print(type(a));
print(type(b));
print(type(c));
print(type(x));
print(type(y));
print(type(num));# even though it's output is int but it's a long number cause python merge long and int to int
# Input
a = input()
print(a);
print(type(a));# it's output is string because we use input function
# for solving this we can use Typecasting or Type Conversion
a = int(input("Please input a whole number : "))
print("value of a is : ",a,"and its type is : ",type(a));
b = float(input("Please input a decimal number : "))
print("value of b is : ",b,"and its type is : ",type(b));
x = bool(input("Please input a boolean value : "))
print("value of x is : ",x,"and its type is : ",type(x));

#input with split
a,b,c = input("Please input a,b,c : ").split()
print("value of a is : ",a,"and its type is : ",type(a));
print("value of b is : ",b,"and its type is : ",type(b));
print("value of c is : ",c,"and its type is : ",type(c));

# we can use ast module to parse the string into its actual Python type
import ast # This module provides a function called literal_eval() that safely parses a string containing a Python literal or container structure. It can be used to safely evaluate strings
raw_inputs = input("Please input a,b,c : ").split()
# Dynamically parse each string into its actual Python type
a, b, c = [ast.literal_eval(val) for val in raw_inputs]
print(type(a), type(b), type(c))
# If you input: 5 4.2 [1,2]
# Output: <class 'int'> <class 'float'> <class 'list'>
