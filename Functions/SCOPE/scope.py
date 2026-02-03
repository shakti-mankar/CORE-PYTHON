# #1 SCOPE 

# x = 10     # global scope 
# def show():

#     print(x)      # local scope 

# show()
# print(x)



# #=============================================================

# x = 10 

# def show():
#     x = 20
#     print(x)


# show()
# print(x)




# #=============================================================

# x = 10 

# def show():
#     x = 20
#     print(x)

# print(x)
# show()
# print(x)




#=============================================================

x = 10 

def show():

    

    x = 20
    print(globals()['x  '])
    

show()


