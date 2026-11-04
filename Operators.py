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
a = 1
b = 0
print(f'=============Logical Operators=============\na: {a} and b: {b}')
print(f"in Python there are Three Logical Operators:\n1. and\n2. or\n3. not\n\n")
'''
Logical and
and operator truth table:
A	B  A and B
0	0	    0
0	1	    0
1	0	    0
1	1	    1
'''
print(f"a: {a}, b: {b} => a and b: {a and b}") # a = 1 and b = 0 so, a and b = 0
b = 1
print(f"We have updated b = 0 to b = 1, Now")
print(f"a: {a}, b: {b} => a and b: {a and b}") # a = 1 and b = 1 so, a and b = 1

'''
Logical or
and operator truth table:
A	B   A or B
0	0	    0
0	1	    1
1	0	    1
1	1	    1
'''
print(f"a: {a}, b: {b} => a or b: {a or b}") # a = 1 and b = 0 so, a or b = 0
b = 1
print(f"We have updated b = 0 to b = 1, Now")
print(f"a: {a}, b: {b} => a or b: {a or b}") # a = 1 and b = 1 so, a or b = 1

'''
Logical not
and operator truth table:
    _
A   A
0   1
1   0
'''
print(f"a: {a}, => not a: {not a}") # a = 1 so, False
a = 0
print(f"We have updated a = 1 to a = 0, Now")
print(f"a: {a}, => a: {not a}") # a = 0 so, True

print(f"Using these three logical operator we can write complex logical expressions with other operators like:")
x = 10
y = 20
z = 30
print(f"x: {x}, y: {y}, z: {z}")
print(f"x > y and x > z: {x > y and x < z}, Here we are checking if x is biggest between y and z")
print(f"x < y or x < z: {x < y or x < z}, Here we are checking if x is smaller than  y or z")
print(f"x+y == z or x-y == z: {x+y == z or x-y == z}, Here we are checking if x+y is equal to z or x-y is equal to z")
# so by using those  we can make complex logical expressions with other operators specially with if-else statements and while loops and comparison operators

# Membership Operators => in, not in : those used to check if a value is present in a sequence or not
a="Bangledesh"
print(f'=============Membership Operators=============\na: {a}')
print(f"'desh' in a: {'desh' in a}")
print(f"'desh' not in a: {'desh' not in a}")

# Identity Operators => is, is not : those used to check if two objects are same or not
a = 10
b = 10
print(f'=============Identity Operators=============\na: {a} and b: {b}')
print(f"a is b: {a is b}")
print(f"a is not b: {a is not b}")

a=6000
b=6000
print(f"Now we have updated a = 10 to a = 6000 and b = 10 to b = 6000, Now\na is b: {a is b}")



# #Binary Numbers in python
# a = 16
# b = 4
print(f"""
Ways to print binary representation of a:

1. With f-string:
    i.   Basic binary: {{a:b}} : {a:b}
    ii.  With 8 bits: {{a:08b}} : {a:08b}
    iii. With right align: {{a:>8b}} : {a:>8b}
    iv.  With left align: {{a:<8b}} : {a:<8b}
    v.   With center align: {{a:^8b}} : {a:^8b}
    vi.  With custom fill: {{a:*^8b}} : {a:*^8b}
    vii. With 0b prefix: {{a:#b}} : {a:#b}

    Formula / General Syntax:
        {{variable:[[fill]align][width][type]}}

    Components:
        variable : The value to format.
        fill     : Character used to fill empty spaces.
        align    : Alignment direction (>, <, ^).
        width    : Minimum total width (number of characters).
        type     : Number representation (b = binary).

    Alignment:
        > : Right align
        < : Left align
        ^ : Center align
        = : Padding after sign but before digits (numeric types).

    Fill:
        0 : Fill empty spaces with zeros.
        * : Fill empty spaces with asterisks.
        Default: Spaces.

    Examples:
        {{a:08b}}  : Zero-fill to a minimum width of 8.
        {{a:>8b}}  : Right align within 8 characters.
        {{a:<8b}}  : Left align within 8 characters.
        {{a:^8b}}  : Center align within 8 characters.
        {{a:*^8b}} : Center align with * as fill character.

    Number types:
        b : Binary
        o : Octal
        d : Decimal
        x : Hexadecimal (lowercase)
        X : Hexadecimal (uppercase)


2. With bin(a) function:
    i.   Basic binary: bin(a) : {bin(a)}
    ii.  Remove 0b prefix: bin(a)[2:] : {bin(a)[2:]}
    iii. With 8 bits: bin(a)[2:].zfill(8) : {bin(a)[2:].zfill(8)}
    iv.  With right align: bin(a)[2:].rjust(8) : {bin(a)[2:].rjust(8)}
    v.   With left align: bin(a)[2:].ljust(8) : {bin(a)[2:].ljust(8)}
    vi.  With center align: bin(a)[2:].center(8) : {bin(a)[2:].center(8)}
    vii. With custom fill: bin(a)[2:].center(8, '*') : {bin(a)[2:].center(8, '*')}

    Useful string methods:
        zfill(width)       : Adds zeros to the left.
        rjust(width)       : Adds spaces to the left (right alignment).
        ljust(width)       : Adds spaces to the right (left alignment).
        center(width)      : Centers the string using spaces.
        center(width, '*') : Centers the string using * as fill.

    Important:
        bin(a) returns a string with a '0b' prefix.
        [2:] removes the first two characters (0b).
        These string methods return a NEW string; they don't modify the original.


3. With format(a) function:
    i.   Basic binary: format(a, 'b') : {format(a, 'b')}
    ii.  Include 0b prefix: format(a, '#b') : {format(a, '#b')}

    ===== Here we can use fill and alignment like f-string =====

    iii. With 8 bits: format(a, '08b') : {format(a, '08b')}
    iv.  With right align: format(a, '>8b') : {format(a, '>8b')}
    v.   With left align: format(a, '<8b') : {format(a, '<8b')}
    vi.  With center align: format(a, '^8b') : {format(a, '^8b')}
    vii. With custom fill: format(a, '*^8b') : {format(a, '*^8b')}
    viii. Zero fill + right align: format(a, '0>8b') : {format(a, '0>8b')}


Important Notes:
    1. Width is the MINIMUM width, not maximum width.
       If binary representation exceeds the width, Python won't truncate it.

    2. '08b' is shorthand for zero-padding to a minimum width of 8.

    3. '0>8b' explicitly means:
       0 = Fill character
       > = Right alignment
       8 = Minimum width
       b = Binary representation

    4. '08b' and '0>8b' produce the same output for positive integers,
       but their formatting specifications are different.

    5. bin(a)[2:] removes the prefix only for positive integers.
       For negative integers, it also removes the '-0' part incorrectly.

    6. For negative integers, use format(a, 'b') or f"{{a:b}}"
       to preserve the negative sign.

    7. Zero-padding and alignment are different concepts:
       Zero-padding adds zeros, while alignment positions the text
       within a specified width.

""")