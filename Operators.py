#There are 5 types of operators in python
#1. Arithmetic Operators
# Addition
a = 20
b = 10
print(f'=============Arithmetic Operators=============\na: {a}, b: {b}')
print(f'Addition a+b: {a+b}')
# Substraction
print(f'Substraction a-b: {a-b}')
# Multiplecation
print(f"Multiplication a*b: {a*b}")
# Division
print(f"Division a/b: {a/b}")
# Mudolus
print(f"Modulus(Remainder) of 33%10: {33%10}")
# Exponent Base(left)**Power(right)
print(f"Exponent 2**4: {2**4}")
# Floor Division
print(f"Division of 10/3: {10/3} <= VS => Floor dvision 10//3: {10//3}")
#2. Comparison Operators
a = 20
b = 10
print(f'=============Comparison Operators=============\na: {a}, b: {b}')
print(f"a==b: {a==b}")
print(f"a!=b: {a!=b}")
print(f"a>b: {a>b}")
print(f"a<b: {a<b}")
print(f"a>=b: {a>=b}")
print(f"a<=b: {a<=b}")
# 3. Bitwise Operators
a = 5
b = 3
print(f'=============Bitwise Operators=============\na: {a}')
print(f"a now :{a} and it's binary form: {a:b}\nb: {b} and it's binary form: {bin(b)}\n\n")
print(f"a&b: {a&b} and it's binary form: {a&b:b}")
print(f"a|b: {a|b} and it's binary form: {a|b:b}")
print(f"a^b: {a^b} and it's binary form: {a^b:b}")
print(f"~a: {~a} and it's binary form: {~a:b}")
print(f"b<<1: {b<<1} and it's binary form: {b<<1:b}")
print(f"b>>1: {b>>1} and it's binary form: {b>>1:b}")
"""
Bitwise AND operators (&)
  0101 = 5
& 0011 = 3
------
  0001 = 1
==============================
Bitwise OR operators (|)
  0101 = 5
| 0011 = 3
------
  0111 = 7
==============================
Bitwise XOR operators (^)
Returns 1 when the two bits are different.
A	B 	A ^ B
0	0	    0
0	1	    1
1	0	    1
1	1	    0
  0101 = 5
^ 0011 = 3
------
  0110 = 6
==============================
Bitwise NOT operators (~)
Returns the one's complement of a number
~0 = 1
~1 = 0
 5 = 0101
~5 = signed reverse 1010 = 4 + 2 = 6
~5 = -(5+1) = -6
==============================
Bitwise Left Shift operators (<<)
3 = 0011
3<<1 = 0110 = 2+4 = 6
==============================
Bitwise Right Shift operators (>>)
3 = 0011
3>>1 = 0001 = 1
"""

#4. Assignment Operators
a = 20
b = 10
print(f'=============Assignment Operators=============\na: {a}')
print(f"A now :{a}")
a+=2
print(f"After a+=2 now a: {a}")
a=20
print(f"A now :{a}")
a-=2
print(f"After a-=2 now a: {a}")
a=20
print(f"A now :{a}")
a*=2
print(f"After a*=2 now a: {a}")
a=20
print(f"A now :{a}")
a/=2
print(f"After a/=2 now a: {a}")
a=20
print(f"A now :{a}")
a%=2
print(f"After a%=2 now a: {a}")
a=20
print(f"A now :{a}")
a**=2
print(f"After a**=2 now a: {a}")

#5. Logical Operators
a = 20
b = 10
print(f'=============Logical Operators=============\na: {a} and b: {b}')
print(f"in Python there are Three Logical Operators:\n1. and\n2. or\n3. not\n\n")


# #Binary Numbers in python
# a = 16
# b = 4
# print(f"Ways to print binary number of a: \n1. With fstring:\n\ti. f string{{a:b}} : {a:b},\n\tii. with 8 bits:{{a:08b}} : {a:08b},\n\tiii. with right align:{{a:>8b}} : {a:>8b},\n\tiv. with center aligh: {{a:^8b}} : {a:^8b}\n So Pattern is variable:alignments(>,<,^)fill(0)width(bits)\n2. With bin(a) function:\n\ti. bin(a) : {bin(a)}\n\tii. with 8 bits: bin(a)[2:].zfill(8) : {bin(a)[2:].zfill(8)}\n\tiv. with right align: bin(a)[2:].rjust(8) : {bin(a)[2:].rjust(8)}\n\tv. with center aligh: bin(a)[2:].center(8) : {bin(a)[2:].center(8)}\n\tvi. we can just remove 0b by using list method [2:] : {bin(a)[2:]}\n3. With format(a) functions:\n\ti. format(a,'b') : {format(a,'b')}\n\tii. we can do it like bin(a) function format(a,'#b'):{format(a,'#b')}\n\t======Here we can use fill and alignment like f string======\n\tiii. with 8 bits: format(a,'08b'):{format(a,'08b')}\n\tiv. with right align: format(a,'>08b'):{format(a,'>08b')}\n\tv. with center aligh: format(a,'^08b'):{format(a,'^08b')}")