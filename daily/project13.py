x=int(input("enter a number:"))
l=len(str(x))
a=10**l
i=x
s=x**2
if len(str(x))==l:
    if s%a==i:
       print("the number is automorphic")
    else:
        print("the number is not automorphic")
  
