list1=[1,7,9,3,7]
def square(x):
    return x**2
sqlist=map(square,list1)
list2=list(sqlist)
print(list2)