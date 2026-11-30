# from threading import Thread
# from time import sleep

# def hello():
#     for i in  range(1,5):
#         sleep(2)
#         print("hello")
        

# def add(a,b):
#     for i  in range(1,5):
#         sleep(1)
#         print(a+b)
        

# t1=Thread(target=hello,)
# t2=Thread(target=add,args=(5,10))
# t1.run()
# t2.run()
# t1.join()
# t2.join()


import threading
lock=threading.Lock()

count=0

def counter():
    global count
    for i in range(1,501):
        with lock:
            count+=1
    

t1=threading.Thread(target=counter)
t2=threading.Thread(target=counter)
t1.start()
t2.start()
print(count)
