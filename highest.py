#Accept two number from keyboard check and display higer number


a=float(input("enter first no"))
b=float(input("enter second no"))
if a>b:
    print("highest is a",a)

else:

    if a==b:
        print("both are same") 
#OR 
# elif a==b:
#         print("both are same") 

    else:
       print("highest is b",b)
