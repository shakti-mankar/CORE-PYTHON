# #1. Positional argument

# def Add(r,p,q):

#     pass

# Add(10, 20, 30)


#1. Positional argument

# def Add(x=0,y=0,z=0):

#     print(x,y,z)

# Add(10, 20,)



#2. variable length position argument (* args)

# def add(* args):
#     print(args)
#     print(type(args))

# add(10,20,30,40,[1,2,3,4])

#=============QUe

# def add(*n):
#     sum=0

#     for i in n:
#         sum=sum+i

#     print("Sum =" ,sum)


# add(10)



# tuple of tuple 
 

# def add(*n):

#     print(n)
#     print(type(n))


# x= int(input("Enter any value:"))

# add(x)

# add of tuple of tuple 

# def add(*n):
#     sum=0
#     for i in n:
#         sum=sum+i

#     print("Sum = ", sum)

# x = eval(input("Enter value:"))

# # add(*x)

# #===========================using all three 

# def add(x=0,*y,z):

#     print(x)
#     print(y)
#     print(z)

# add(1,2,3,4)



#===================4.keyword positional argument
 
# def add(x,y,z):
#     print(x)
#     print(y)
#     print(z)

# add(y=20,v=30,x=50)



#===================4. default keyword positional argument
 
# def add(x=0,y=0,z=0):
#     print(x)
#     print(y)
#     print(z)

# add()


#===================4. variable default keyword positional argument
 
# def add(**kwargs):
#     print(kwargs)
#     print(type(kwargs))

# add()



# #** 

# def display(**n):

#     for i,j in n.items:
#         print(i,'=',j)

# x = eval(input("Enter a value:"))

# # display(x)


# display(**x)





#===============================================================================
#ON THE BASIS OF ARGUMENT AND RETURN TYPE


#1. WTIH ARGUMENT AND WITH RETURN TYPE
# def display(n):
    
#     for i in range(1,n+1):
#         print(n)
#         return "hello"


# x=int(input("Enter any value:"))
# x = display(n)




#2. WTIH ARGUMENT AND WITHout RETURN TYPE
# def display(n):
    
#     for i in range(1,n+1):
#         print(n)
#         return 'hello'


# x=int(input("Enter any value:"))
# display(x)





#3. WTIHout ARGUMENT AND WITH RETURN TYPE
def display():
    
    for i in range(1,n+1):
        print(n)
        return 'hello'


x=int(input("Enter any value:"))
display(x)




#4. WTIHout ARGUMENT AND WITHout RETURN TYPE
def display(n):

    print(n)
    


x=int(input("Enter any value:"))
display(x)