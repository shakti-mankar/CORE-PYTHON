# 8. WAP to print below mentioned pattern.
# A B C D E
# A B C D E
# A B C D E
# A B C D E
# A B C D E

n = int(input("Enter any value: "))

for i in range(1, n + 1):
    ch = 'A'
    for j in range(1, n + 1):
        print(ch, end=' ')
        ch = chr(ord(ch) + 1)   # move to next alphabet
    print()

# 9. WAP to print below mentioned pattern.
# A
# A B
# A B C
# A B C D
# A B C D E

n = int(input("Enter any value: "))

for i in range(1, n + 1):
    ch = 'A'
    for j in range(1, i + 1):
        print(ch, end=' ')
        ch = chr(ord(ch) + 1)   # go to next alphabet
    print()


# 10. WAP to print below mentioned pattern.
# A
# B C
# D E F
# G H I J
# K L M N O

n = int(input("Enter any value: "))

ch = 'A'   # start from A
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(ch, end=' ')
        ch = chr(ord(ch) + 1)   # move to next alphabet
    print()


# 11. WAP to print below mentioned pattern.
# A
# A C
# A C E
# A C E G
# A C E G I

n = int(input("Enter any value: "))

for i in range(1, n + 1):
    ch = 'A'
    for j in range(1, i + 1):
        print(ch, end=' ')
        ch = chr(ord(ch) + 2)   # skip one alphabet each time
    print()


# 12. WAP to print below mentioned pattern.
#     A
#    A B
#   A B C
#  A B C D
# A B C D E

n = int(input("Enter any value: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")  # spaces before letters
    ch = 'A'
    for j in range(1, i + 1):
        print(ch, end=' ')
        ch = chr(ord(ch) + 1)     # next alphabet
    print()


# 13. WAP to print below mentioned pattern.
#     A
#    B C
#   D E F
#  G H I J
# K L M N O

n = int(input("Enter any value: "))

ch = 'A'
for i in range(1, n + 1):
    print(" " * (n - i), end="")  # spaces for pyramid
    for j in range(1, i + 1):
        print(ch, end=' ')
        ch = chr(ord(ch) + 1)     # next alphabet
    print()


# 14. WAP to print below mentioned pattern.
#     A
#    A C
#   A C E
#  A C E G
# A C E G I

n = int(input("Enter any value: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")  # spaces
    ch = 'A'
    for j in range(1, i + 1):
        print(ch, end=' ')
        ch = chr(ord(ch) + 2)     # skip one alphabet each time
    print()


