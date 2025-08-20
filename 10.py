a=int(input("Enter : "))
c=a
x=0
b=0
while a>0:
    x=a%10
    b=b*10+x
    a=a//10
if b==c:
    print("PALLINDROME")
else:
    print("NOT A PALLINDROME")