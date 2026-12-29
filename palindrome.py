num=int(input("enter the six digit number"))
temp = n
d1=num%10
num=num//10
d2=num%10
num=num//10
d2=num%10
num=num//10
d2=num%10
num=num//10
d2=num%10
num=num//10
rev=d1*100000+d2*10000+d3*1000+d4*100+d5*10+n

if temp==rev:
    print("palindrone")

elif:
    print("not palindrone")

