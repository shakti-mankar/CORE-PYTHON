while True:
    print("1.Addition\n 2.Subtraction\n 3.Multiplication\n 4.Division\n 5.OFF")

    n=int(input("Enter any one option:"))
    x=(1,2,3,4,5)
    if n in x:
        y=(1,2,3,4)
        if n in y:
            if n==1:
                tn = int(input("Enter how many numbers you want to add:"))
                l=[]
                for i in range(1,tn+1):
                    value=int(input("Enter value:"))
                    l.append(value)

                sum=0
                for i in l:
                    sum=sum+i

                print(f'sum of given values {l} is {sum}')

            elif n==2:
                

            

        else:
            break

