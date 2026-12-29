n=input("enter a no ")
b=len(n)
n=int(n)
s=0
temp=n
while n>0:
    a=n%10
    s=s+a**b
    n=n//10

if temp==s:
    print("armstrong",temp)

else:
    print("not armstrong",temp)