
# PATTERN NUMBER QUESTIONS 

#1. ==========================================================

n = int(input("Enter how many rows you want:"))

for j in range(1,n+1):
    for i in range(1,n+1):
        print(i,end=' ')


    print()   



#2 ===============================================

n = int(input("Enter a number: "))

for j in range(1,n+1):
    for i in range(1,j+1):
        print(i,end=' ')

    print()





#3 ===============================================


n = int(input("Enter a number:"))

for j in range(1,n+1):
    for i in range(1,j+1):
        print(i*2-1,end=' ')

    print()




#4 ===============================================

n = int(input("Enter a number:"))

for j in range(1,n+1):
    for i in range(1,j+1):
        print(i*2,end=' ')

    print()




#5 ===============================================


n = int(input("Enter a number:"))

x=1
for i in range(1,n+1):
    for _ in range(1,i):
        print(x*2,end=' ')
        x=x+1

    print()



# 6. WAP to print below mentioned pattern.
#     1
#    1 2
#   1 2 3
#  1 2 3 4
# 1 2 3 4 5

rows = 5
for i in range(1, rows + 1):
    print(" " * (rows - i), end="")  # for spaces
    for j in range(1, i + 1):
        print(j, end=" ")
    print()  # move to next line


# 7. WAP to print below mentioned pattern.
#     2
#    2 4
#   2 4 6
#  2 4 6 8
# 2 4 6 8 10

rows = 5
for i in range(1, rows + 1):
    print(" " * (rows - i), end="")  # print spaces
    for j in range(1, i + 1):
        print(2 * j, end=" ")
    print()  # move to next line
