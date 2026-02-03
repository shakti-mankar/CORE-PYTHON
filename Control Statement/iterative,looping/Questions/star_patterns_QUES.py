
# 15. WAP to print below mentioned pattern.
# *
# * *
# * * *
# * * * *
# * * * * *

n = int(input("Enter any value: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print('*', end=' ')
    print()


# 16. WAP to print below mentioned pattern.
#         *
#       * *
#     * * *
#   * * * *
# * * * * *

n = int(input("Enter any value: "))

for i in range(1, n + 1):
    print("  " * (n - i), end="")   # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()


# 17. WAP to print below mentioned pattern.
#     *
#    * *
#   * * *
#  * * * *
# * * * * *

n = int(input("Enter any value: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")   # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()




# 18. WAP to print below mentioned pattern.
# * * * * *
# * * * *
# * * *
# * *
# *

n = int(input("Enter any value: "))

for i in range(n, 0, -1):       
    for j in range(1, i + 1):  
        print("*", end=" ")
    print()




# 19. WAP to print below mentioned pattern.
# * * * * *
#   * * * *
#     * * *
#       * *
#         *

n = int(input("Enter any value: "))

for i in range(n, 0, -1):
    print("  " * (n - i), end="")     # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()



# 20. WAP to print below mentioned pattern.
# * * * * *
#  * * * *
#   * * *
#    * *
#     *

n = int(input("Enter any value: "))

for i in range(n, 0, -1):
    print(" " * (n - i), end="")   # single space before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()



# 21. WAP to print below mentioned pattern.
# *
# * *
# * * *
# * * * *
# * * * * *
# * * * *
# * * *
# * *
# *

n = int(input("Enter any value: "))

# Upper part
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

# Lower part
for i in range(n - 1, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()




# 22. WAP to print below mentioned pattern.
#         *
#       * *
#     * * *
#   * * * *
# * * * * *
#   * * * *
#     * * *
#       * *
#         *

n = int(input("Enter any value: "))

# Upper part
for i in range(1, n + 1):
    print("  " * (n - i), end="")     # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

# Lower part
for i in range(n - 1, 0, -1):
    print("  " * (n - i), end="")     # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()




# 23. WAP to print below mentioned pattern.
#     *
#    * *
#   * * *
#  * * * *
# * * * * *
#  * * * *
#   * * *
#    * *
#     *

n = int(input("Enter any value: "))

# Upper part
for i in range(1, n + 1):
    print(" " * (n - i), end="")     # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

# Lower part
for i in range(n - 1, 0, -1):
    print(" " * (n - i), end="")     # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()



# 24. WAP to print below mentioned pattern.
# * * * * *
#   * * * *
#     * * *
#       * *
#         *
#       * *
#     * * *
#   * * * *
# * * * * *

n = int(input("Enter any value: "))

# Upper inverted pyramid
for i in range(n, 0, -1):
    print("  " * (n - i), end="")     # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

# Lower pyramid
for i in range(2, n + 1):
    print("  " * (n - i), end="")     # spaces before stars
    for j in range(1, i + 1):
        print("*", end=" ")
    print()


# 25. WAP to print below mentioned pattern.
# * * * * *
# * * * *
# * * *
# * *
# *
# * *
# * * *
# * * * *
# * * * * *

n = int(input("Enter any value: "))

# Upper inverted triangle
for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

# Lower normal triangle
for i in range(2, n + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
