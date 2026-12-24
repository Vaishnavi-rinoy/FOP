x=int(input("enter a number:"))
i=x
s=x**2
if len(str(x))==1:
    if s%10==i:
       print("the number is automorphic")
    else:
        print("the number is not automorphic")
if len(str(x))==2:
        if s%100==i:
            print("the number is automorphic")
        else: 
            print("the number is not automorphic")   
