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
print(f'=============Bitwise Operators=============\na: {a}')
print(f"a now :{a} and it's binary form: {a:b}\nb: {b} and it's binary form: {bin(b)}")

#4. Assignment Operators
# a = 20
# print(f'=============Assignment Operators=============\na: {a}')
# print(f"a now :{a}")
# a+=2
# print(f"After a+=2:{a}")
# print(f"a now :{a}")
# a-=2
# print(f"After a-=2:{a}")


#Binary Numbers in python
a = 16
b = 4
print(f"Ways to print binary number of a: \n1. With fstring:\n\ti. f string{{a:b}} : {a:b},\n\tii. with 8 bits:{{a:08b}} : {a:08b},\n\tiii. with right align:{{a:>8b}} : {a:>8b},\n\tiv. with center aligh: {{a:^8b}} : {a:^8b}\n So Pattern is variable:alignments(>,<,^)fill(0)width(bits)\n2. With bin(a) function:\n\ti. bin(a) : {bin(a)}\n\tii. with 8 bits: bin(a)[2:].zfill(8) : {bin(a)[2:].zfill(8)}\n\tiv. with right align: bin(a)[2:].rjust(8) : {bin(a)[2:].rjust(8)}\n\tv. with center aligh: bin(a)[2:].center(8) : {bin(a)[2:].center(8)}\n\tvi. we can just remove 0b by using list method [2:] : {bin(a)[2:]}\n3. With format(a) functions:\n\ti. format(a,'b') : {format(a,'b')}\n\tii. we can do it like bin(a) function format(a,'#b'):{format(a,'#b')}\n\t======Here we can use fill and alignment like f string======\n\tiii. with 8 bits: format(a,'08b'):{format(a,'08b')}\n\tiv. with right align: format(a,'>08b'):{format(a,'>08b')}\n\tv. with center aligh: format(a,'^08b'):{format(a,'^08b')}")