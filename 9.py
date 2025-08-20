a=int(input("Enter : "))
add=0
b=0
while a>0:
    b=a%10
    add=add+b
    a=a//10
print(add)
