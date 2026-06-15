l = int(input("Enter the lower range:"))
u = int(input("Enter the upper range:"))
print("The numbers between",l,"and",u,"are:")
for num in range(l,u+1):
    if num>1:
        for i in range(2,num//2):
            if (num%i == 0):
                break
        else:
            print(num, end = ", ")