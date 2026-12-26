list1=[1,2,3,4,5]
list2=[6,7,8,9,10]
new=list1+list2
fresh=[]
for i in new:
    if i not in fresh:
        fresh.append(i)
fresh.sort()
print(fresh)