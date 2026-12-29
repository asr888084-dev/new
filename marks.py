marks=float(input("enter the marks obtain in 500 :"))
percentage=marks/500*100
print("percentage",percentage)

if percentage>=30 and percentage <45:
    print("pass")
elif percentage>=45 and percentage <60:
    print("second")
elif percentage>=60 and percentage <=100:
    print("first")
   
else: 
    print("fail")   
   
