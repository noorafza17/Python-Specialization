#list comprehension method: can make a list or dictionary in one code. 
#is only for numbers
list1=[a for a in range(1,31)]
print(list1)

list2=[a for a in range(1,31) if a%2!=0]
print(list2)

list3=[a for a in range(1,31) if a%2==0]
print(list3)


