#WAP TO PRINT FACTORIAL OF A NUMBER



def Factorial(n):
    Fact=1
    for i in range(1,n+1):
        Fact=Fact*i

        if i<n:
            print(i,end='*')


        else :
            print(i,end='=')

    print(Fact)


x =int(input("Enter any value:"))



Factorial(x)



