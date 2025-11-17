def firstsetbit(n):
    count=1
    while(n):
        if n&1==1:
            break
        count+=1
        n>>=1
    return count
n=int(input("Enter a number"))
print("The position of the first set bit is:",firstsetbit(n))