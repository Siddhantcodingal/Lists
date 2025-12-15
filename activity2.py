num=[8,12,5,4,2,3,6]
sum=0
for i in num:
    sum=sum+i
print(f"The sum of the numbers is {sum}")
length=len(num)
average=sum/length
print(f"The average of the numbers is {average}")
num.sort()
print(num)
print(f"Least number is {num[0]}")
print(f"Largest number is {num[-1]}")