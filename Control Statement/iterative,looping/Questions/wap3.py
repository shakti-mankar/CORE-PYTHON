#WAP TO PRINT MULTIPLICATION  OF EVEN N NATURA NUMBERS


n = int(input("Enter how many even natural numbers you want to multiply: "))

multi = 1
i = 1

while i <= n:
    multi *= 2 * i
    if i < n:
        print(2 * i, end=' * ')
    else:
        print(2 * i, end=' = ')
    i += 1

print(multi)
