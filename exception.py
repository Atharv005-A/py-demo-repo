# a=int(input("enter value:"))
# b=int(input("enter value:"))
# try:
#     print(a/b)
# except ZeroDivisionError as e:
#     print(e)
# else:
#     print("done bhai")
# finally:
#     print("program ended")

# try:
#     mark=int(input("enter marks"))
#     if mark<0 or mark>100:
#         raise ValueError("mark should be between 0 to 100 ")
# except ValueError as e:
#     print(e)
# else:
#     print("marks: ",mark)

class AgeError(Exception):
    pass

age=int(input("enter age: "))
try:
    if age<18:
        raise AgeError("age must be greter than 18")
except AgeError as e:
    print(e)
else:
    print("eligible")