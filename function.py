# def disp(ename,sal):
#     print("hello,",ename,"your salary is",sal)

    
# disp("amit",45000)

# def disp(*ename):
#     print(ename,type(ename))
#     for a in ename:
#         print(a)

# disp()
# disp("amit")
# disp("amit","sumit","raju")

def disp(**ename):
    print(ename,type(ename))
    for a in ename:
        print(a)

disp()
disp(t1="amit",t2="manoj")
