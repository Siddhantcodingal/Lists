n=int(input("Enter the number of items:"))
list1=[]
for i in range(n):
    item=int(input("Enter the item:"))
    list1.append(item)
print(f"The original list is {list1}")
evenlist=[]
for i in list1:
    if i%2==0:
        evenlist.append(i)
print(f"The even list is {evenlist}")