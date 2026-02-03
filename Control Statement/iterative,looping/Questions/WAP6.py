# WAP  TO PRINT multiplication OF N NATURAL NUMBERS 


n=int(input("Enter how many numbers you want to print:"))

multi = 1
i=1
while i<=n :
    multi=multi*i
    if i<=(n-1):
        print(i,end='*')

    else :
        print(i,end='=')

    i=i+1

print(multi)
