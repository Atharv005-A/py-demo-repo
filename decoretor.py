# # def my_decoretor(func):

# #     def wrapper(*args):
# #         print("before")
# #         result=func(*args)
# #         print(result)
# #         print("after")
# #         return result
# #     return wrapper

# # @my_decoretor
# # def add(a,b):
# #     return a+b

# # add(8,10)









# def my_decoretor(func):

#     def wrapper(*args):
#         print("code started")
#         result=func(*args)
#         print(result)
#         print("code ended..")
#     return wrapper

# @my_decoretor
# def diff(a,b):
#     return a-b

# diff(10,5)




num=(x*x for x in range(1,6))
for n in num:
    print(n)




def even():
    for i in range(1,10):
        if i%2==0:
            yield i

for num in even():
    print(num)








