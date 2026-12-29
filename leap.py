year=1700
while year<=2025:
    if year%100==0 and year%400==0:
        print(year,end=",")

    elif year%100!=0 and year%4==0:
        print(year,end=",")

    year=year+1