from functools import reduce
val=[2,4,6,8,9]
cube=list(map(lambda x :x*x*x,val))
print("cubes: ",cube)

val1=list(range(1,50))
odd=list(filter(lambda a: a%2!=0,val1))
print("odd :",odd)


even=list(filter(lambda b:b%2==0,val1))
print("even :",even)


val2=[1,2,3,4,5]
sum=reduce(lambda a,b:a+b,val2)
print("sum: ",sum)