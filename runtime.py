'''a=10
b=20
print(a+b)'''

'''a=3
b=4
c=a+b
print(c)'''

#print(7+9)

#run_time input()

'''a=int(input("enter the a value"))
b=int(input("enter the b value"))
print(a+b)'''

'''a=float(input("enter the a value"))
b=float(input("enter the b value"))
print(a+b)'''

'''a=float(input("enter the a value"))
b=float(input("enter the b value"))
print(a+b)'''

'''fname=input("first name")
lname=input("last name")
print((fname+" "+lname).title())'''

'''city=input("city name")
print("city is",city)'''

'''a=complex(input("data1"))
b=complex(input("data2"))
print(a+b)'''

'''a=bool(input("data1"))
b=bool(input("data2"))
c=bool(input("data3"))
print(a+b+c)'''

'''a=int(input("a value"))
b=int(input("b value"))
option=int(input("choose the option 1.add 2.sub 3.mul"))
print(a-b)
print(a*b)'''

'''a=int(input("a value"))
b=int(input("b value"))
option=int(input(choose the option
                 1.add
                 2.sub
                 3.mul))
print(a+b)
print(a-b)
print(a*b)'''

#if-condition by using comparision operators
#<,>,<=,>=,!=,==
'''a=10
if a<1:
    print("true")'''

'''a=10
if a>1:
    print("true")'''

'''a=10
b=30
if a<=b:
    print("true")'''

'''a=15
b=7
if a>=b:
    print("true")'''

'''a=3
b=6
if a!=b:
    print("true")'''

'''a=5
b=5
if a==b:
    print("true")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a>b:
    print("true")'''

'''a=int(input("a value"))
if a!=20:
    print("true")'''

'''a="python"
if a=="python":
    print("true")'''

'''a=input("data")
if a=="python":
    print("true")'''

#if-condition by using logical operators
#and,or,not
'''a=2
b=4
if a<b and b>a:
    print("true")'''

'''a=2
b=4
if a<b and b<a:
    print("true")'''

'''a=5
b=7
if a<=b and b>=a:
    print("true")'''

'''a=9
b=11
if a!=b and b==a:
    print("true")'''

'''a=1
b=3
if a<b or b>a:
    print("true")'''

'''a=8
b=12
if a!=b or b==a:
    print("true")'''

'''a=2
b=4
if a!=b or b==a:
    print("true")'''

'''a=5
b=10
if  not a<b and b>a:
    print("true")'''

'''a=5
b=10
if  not a<b :
    print("true")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b and b>a:
    print("true")'''

'''a=4
b=9
if not a<b or a!=b:
    print("true")'''

#if condition by using identify operators
#is,is not
'''a=2
if type(a) is int:
    print("it is int")'''

'''a=2
if type(a) is not int:
    print("it is int")'''

'''a=int(input("enter the value"))
if type(a) is int:
    print("true")'''

'''a="pyhton"
if type(a) is str:
    print("it is str")'''

'''a="pyhton"
if type(a) is not str:
    print("it is str")'''

'''a=str(input("data"))
if type(a) is str:
    print("it is str")'''


'''a=9.9
if type(a) is float:
    print("it is float")'''


'''a=9.9
if type(a) is not float:
    print("it is float")'''

'''a=float(input("enter the value"))
if type(a) is float:
    print("it is float")'''

#if condition by using membership operators
#in, not in

'''a=[10,20,30,40,50]
if 40 in a:
    print("true")'''

'''a=[10,20,30,40,50]
if 40 not in a:
    print("true")'''

'''a=[10,20,30,40,50]
if 60 not in a:
    print("true")'''

'''a=int(input("a value'))
if 40 in a:
    print("true")''' #error

'''a=[4,5,6,7,8,9]
b=int(input("value"))
if b in a:
    print("true")'''

#if-else conditions by using comparision
'''a=2
b=4
if a<b:
    print("true")
else:
    print("false")'''

'''a=2
b=4
if a>b:
    print("true")
else:
    print("false")'''

'''a=7
b=11
if a!=b:
    print("true")
else:
    print("false")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")
else:
    print("true")'''

#if-else condition by using logical operators
#and,or,not

'''a=2
b=3
if a<b and b>a:
    print("true")
else:
    print("false")'''

'''a=5
b=2
if a<=b and b>=a:
    print("true")
else:
    print("false")'''

'''a=2
b=3
if a!=b and b==a:
    print("true")
else:
    print("false")'''

'''a=8
b=5
if a<b or b>a:
    print("true")
else:
    print("false")'''

'''a=8
b=7
if a!=b or b==a:
    print("true")
else:
    print("false")'''

'''a=2
b=3
if a<=b or b>=a:
    print("true")
else:
    print("false")'''

'''a=2
b=3
if  not a<b and b>a:
    print("true")
else:
    print("false")'''

'''a=5
b=8
if not a<b or b>a:
    print("true")
else:
    print("false")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b and b>a:
    print("true")
else:
    print("false")'''

#if-else condition by using identity operators
#is,is not
'''a=5
if type(a) is int:
    print("true")
else:
    print("true")'''

'''a=5
if type(a) is not int:
    print("true")
else:
    print("false")'''

'''a=9.9
if type(a) is float:
    print("true")
else:
    print("false")'''

'''a=9.9
if type(a) is not float:
    print("true")
else:
    print("true")'''

'''a="madhu"
if type(a) is str:
    print("true")
else:
    print("name")'''

'''a="madhu"
if type(a) is not str:
    print("false")
else:
    print("name")'''

'''a=int(input("enter a value"))
if type(a) is int:
    print("true")
else:
    print("true")'''

'''a=float(input("enter a value"))
if type(a) is float:
    print("true")
else:
    print("true")'''

'''a=str(input("madhu"))
if type(a) is str:
    print("true")
else:
    print("false")'''
#if-else by using membership operators
#in,not in
'''a=[5,6,7,8,9]
if 8 in a:
    print("true")
else:
    print("true")'''

'''a=[5,6,7,8,9]
if 10 not in a:
    print("true")
else:
    print("true")'''

'''a=[4,5,6,7,8,9]
b=int(input("value"))
if 9 in a:
    print("true")
else:
    print("true")'''

#if-elif-else by using comparision operators
'''a=10
b=20
if a<b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''

'''a=10
b=20
if a==b:
    print("less")
elif b<a:
    print("greater")
else:
    print("true")'''

'''a=12
b=15
if a<=b:
    print("true")
elif a>=b:
    print("greater")
elif a!=b:
    print("not equal")
else:
    print("true")'''

#if-elif-else by using logical operators
'''a=10
b=20
if b<a and b>a:
    print("true")
elif a<=b and b>=a:
    print("true")
elif a!=b and b==a:
    print("false")
else:
    print("true")'''

'''a=10
b=20
if b<a or b>a:
    print("true")
elif a<=b or b>=a:
    print("true")
elif a!=b or b==a:
    print("false")'''

'''a=30
b=25
if not b<a and b>a:
    print("true")
elif not a<=b or b>=a:
    print("true")
elif not a!=b or b==a:
    print("false")'''

#if-elif-else by using identity operators
'''a=10
if type(a) is int:
    print("true")
elif type(a) is not int:
    print("false")
else:
    print("true")'''

'''a=15
if type(a) is not int:
    print("true")
elif type(a) is  int:
    print("false")
else:
    print("true")'''

#if-elif-else by using membership operators
'''a=[5,6,7,8,9,10]
if 8  in a:
    print("true")
elif 11 not in a:
    print("true")
else:
    print("true")'''

'''a=[5,6,7,8,9,10]
if 11 in a:
    print("false")
elif 9 not in a:
    print("false")
else:
    print("true")'''

#multiple-if by using comparision operators
'''a=3
b=5
if a<b:
    print("less")
if b>a:
    print("greater")'''

'''a=7
b=10
if a==b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("true")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")
if b<a:
    print("greater")'''

#multiple-if by using logical operators

'''a=7
b=10
if a<b and b>a:
    print("less")
if b<=a or b>=a:
    print("greater")
if not a!=b and b==a:
    print("true")'''
#multiple-if by using identity operators
'''a=10
b=9.9
c="madhu"
if type(a) is int:
    print("true")
if type(b) is float:
    print("true")
if type(c) is str:
    print("true")'''

'''a=10
b=9.9
c="madhu"
if type(a) is not int:
    print("false")
if type(b) is not float:
    print("false")
if type(c) is not str:
    print("false")'''

#multiple-if by using membership opeators
'''a=[5,6,7,8,9]
b=[1,2,3,4,5]
if 8 in a:
    print("true")
if 10 not in a:
    print("true")
if 11 not in b:
    print("true")
if 3 in a:
    print("true")'''

#nested-if by using comparision operators
'''a=6
b=8
if a<b:
    print("less")
    if a!=b:
          print("not equal")'''

'''a=6
b=8
if a==b:
    print("less")
    if a!=b:
        print("not equal")'''

'''a=12
b=20
if a<b:
    print("less")
    if a==b:
        print("not equal")'''

'''a=6
b=8
if a<b:
    print("less")
    if a==b:
        print("not equal")
    else:
        print("true")'''

'''a=10
b=20
if a<b:
    print("less")
    if a==b:
        print("not equal")
    elif b<a:
        print("greater")
    else:
        print("true")'''

'''a=6
b=8
if a>b:
    print("less")
    if a!=b:
        print("not equal")
else:
    print("false")'''

#tasks
'''a=int(input("enter age"))
if a>=18:
    print("eligible for vote")
else:
    print("not eligible for vote")'''

'''a=int(input("enter a number"))
if a%2==0:
    print("f(a) is even number")

else:
    print("f(a) is odd number")'''

'''year=int(input("enter year"))
if year%4==0:
    print("it is leap year")
else:
    print("it is not leap year")'''

'''name=input("enter the name")
if name=="madhu":
    print("welcome",name)
else:
    print("welcome guest")'''

'''a=str(input())
if a in ["a","e","i","o","u"]:
    print("it is vowel")
else:
    print("it is not vowel")'''

'''name=input("madhubabu","tirupathi","madhu tirupathi","mb","mbt")
a=input("enter the name").lower()
if names:
    print("welcome",names)'''

'''a=input("enter the username")
b=int(input("enter the password"))
if a=="madhu":
      if b==456:
           print("login succeed")
else:
    print("invalid credentials")'''

'''username=input("enter the  username")
password=input("enter the password")
if username=="madhu" and password=="12345":
    print("login succeed")
else:
    print("invalid credentials")'''

'''cake=input()
if cake=="redulvetcate":
    print("1200")
elif cake=="choco almond":
    print("1000")
elif cake=="butterscotch":
    print("800")
elif cake=="chocolate":
    print("600")
else:
    print("cake is not available")'''

'''pizza=int(input())if pizza==400:
    print("panner pizza")
elif pizza==200:
    print("corn pizza")
elif pizza==100:
    print("coke")
else:
    print("pizza is not available")'''

'''age=int(input("enter the age"))
marks=int(input("enter the marks"))
attendence=int(input("enter the attendence"))
if age>=18:
    print("eligible for vote")
if marks>=80:
    print("eligible for write exams")
if attendence>=90:
    print("eligible for scholarship")'''
              
#loops()
#for,while,range,break,continue,pass
#for loop()
'''a=[10,20,30,40,50]
for i in a:
    print(i)'''

'''a=[10,20,30,40,50]
for i in a:
    print(i,end=",")'''

'''a=[10,20,30,40,50]
for i in a:
    print(a)'''

'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))'''

'''a=[10,20,30,40,50]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[4,5,6,7,8]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[2,3,4,5,6]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a={"name":"pooja","year":2026,"month":6}
for i in a:
    print(i)
    print(type(a))
    print(type(i))
for i in a.keys():
    print(i)
for i in a.values():
    print(i)
    print(type(a))
    print(type(i))
for i in a.items():
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[4,6.7,"python",6+9j,True,False]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a="codegnan"
for i in a:
    print(i,end=" ")
    print(type(a))
    print(type(i))'''

'''fruits=["apple","banana","grapes"]
for i in fruits:
    print(i,end=" ")'''

#tasks
'''a=["codegnan","pyhton","course"]
for i in a:
    print(i.upper(),end=" ")'''

'''a=["codegnan","pyhton","course"]
b=[]
for i in a:
    b.appened(i.upper())
print(b)'''

#while loop()
'''a=10
while a>1:
    print(a)'''

'''a=10
while a>1:
    print(a)
    a=a-1'''

'''a=10
while a>1:
    a=a-1
    print(a)'''

''''a=20
while a>6:
    print(a)
    a+=1'''

'''a=20
while a>6:
    print(a)
    a-=1'''

'''a=6
while a<20:
    print(a)
    a+=1'''

'''a=20
while a>6:
    print(a)
    a-=1'''

'''while True:
    a=int(input("enter age"))
    if a>=18:
        print("eligible for vote")
    else:
        print("not eligible for vote")'''

'''while True:
    name=input("enter the name")
    if name=="madhu":
        print("welcome",name)
    else:
        print("welcome guest")'''

#range()
#start-stop-step
'''for i in range(10):
    print(i)'''

'''for i in range(1,101):
    print(i)'''

'''for i in range(0,28,3):
    print(i)'''

'''for i in range(2,19,2):
    print(i)'''

'''for i in range(5,46,5):
    print(i)'''

while True:
    a=int(input("enter marks"))
    if a in range(91,101):
        print("Grade-A")
    elif a in range(81,91):
        print("Grade-B")
    elif a in range(71,81):
        print("Grade-C")
    elif a in range(50,71):
        print("Grade-D")
    else:
        print("Fail")
