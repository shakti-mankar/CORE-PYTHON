#WAP TO COUNT TOTAL NUMBERS OF DIGITS

n=int(input("Enter any number:"))

total_digit=0

while (n>0):
    total_digit=total_digit+1
    n=n//10 

print(f'Total digit in given number is {total_digit}')


