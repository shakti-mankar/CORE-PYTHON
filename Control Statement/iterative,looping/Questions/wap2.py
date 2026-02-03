#WAP TO PRINT SUM OF EVEN N NATURA NUMBERS

n = int(input("Enter how many numbers you want to print:"))

sum=0

i=1
while i<=n:
    sum=sum+i
    if i<=n:
        print(2*i,end='+')

    else:
        print(i,end='=')

    i=i+1

print(sum)

    

