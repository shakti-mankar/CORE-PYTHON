#WAP TO PRINT EVEN NUMBERS 

# def even(n):

#     for i in range(1,n+1):
#         print(i*2,end=' ')

# x = int(input("Enter how many numbes you want:"))


# even(x)



#UPTO N NATURAL NUMBERS

# def even(n):

#     for i in range(2,n+1,2):
#         print(i)

# x=int(input("Enter any value:"))

# even(x)


# odd

def Odd(n):

    for i in range(1,n):
        if i % 2 != 0:
            print(i)

x=int(input("Enter any value:"))

Odd(x)