n=int(input("Enter any number:"))

td=0
x=y=n
sum=0

while n>0:
    td=td+1
    n=n//10

while x>0:
    ld=x%10
    sum=sum+ld**td

    x=x//10

if y==sum:
    print(f'The given number {y} is ARMSTRONG!!!')

else :
    print(f'The given number {y} is not an ARMSTRONG ')