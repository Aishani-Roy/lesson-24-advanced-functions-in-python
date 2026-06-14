list1=[4,9,10]
list2=['a','b','c']
list3=list(zip(list1,list2))
print(list3)
reverselist=list(zip(list1,list2[::-1]))
print(reverselist)
