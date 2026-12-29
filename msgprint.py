#1. Wap in “Python‟ language to display “Python is General Purpose language” five times.
# for a in range(1,6):
#     print('“Python is General Purpose language” ')


#2 Wap in “Python‟ language to display “I like „Python‟ very much!” three times and each after two lines.


# i=1
# while i<=3:
#     print("\"I like \"python\" very much!\"\n\n")
#     i=i+1

#3. Wap in “Python‟ language to display “I like „Python‟ very much!” continuously until a zero ispressed.

#4. Wap in “Python‟ language to display the counting starting from 1 and up to 30.

# for a in range(1,31):
#     print(a)
    
# 5. Wap in “Python‟ language to display the following format:-
#  1 2 3......................... Up to 19
#  1 3 5......................... Up to 19
#  1 4 7......................... Up to 19
#  19 18 17.................... Up to 1
#  19 17 15.................... Up to 1
#  19 16 13.................... Up to 1
#  2 4 8.......................... Up to 20
#  3 6 9.......................... Up to 30
#  4 8 12........................ Up to 40
#  20 18 16..................... Up to 2
#  30 27 23..................... Up to 3
#  40 38 36..................... Up to 4
#  1 4 9........................... Up to 100
#  1 8 27......................... Up to 1000
#  1 16 81....................... Up to 10000
#  1 10 100..................... Up to 1000000000
#  1000000000................... Up to 1 

# for a in range(19,0,-1):
#    print(a)

# for a in range(4,41,4):
#     print(a)
    
# for a in range(30,2,-3):
#     print(a)

# i=1
# while i*i<=100:
#     print(i*i)
#     i += 1

# i=1
# while i**3<=1000:
#      print(i**3)
#      i += 1

# i=1
# while i**4<=1000:
#      print(i**4)
#      i +=1
# for a in range(1,1000000001,10):
#     print(a)

# for a in range(1000000000,0,-10):
#     print(a)

#8. Wap in “Python‟ language to accept N numbers calculate and display the total count of even andodd numbers.
# n=int(input("how many no u want"))
# i=1
# even=odd=0
# while i<=n:
#     num=int(input("enter the number "))
#     if num%2==0:
#        even=even+1

#     else:
#         odd=odd+1

#     i=i+1
#     print("total even=",even,"\ntotal odd =",odd)
    
#30. Wap in “Python‟ language to display 20 terms of Fibonacci series . (i.e 0,1,1,2,3,.).

# n=int(input("how man terms u wants "))
# a=0
# b=1
# i=2

# print("fibonaci series are:",a,b,end=" ")

# while i<n:
#     c=a+b
#     a=b
#     b=c
#     print(c,end=" ")
#     i=i+1

# for i in range(2,n):
#     c=a+b
#     a=b
#     b=c
#     print(c,end=" ")

