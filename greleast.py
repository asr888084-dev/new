n=int(input("how man num u want :"))
i=1
while i<=n:
    num=int(input("enter a no :"))
    if i==1:
        gt=lt=num
    elif num>gt:
        gt=num
    elif num<lt:
        lt=num
    i=i+1
