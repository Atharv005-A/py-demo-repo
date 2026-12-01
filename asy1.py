import asyncio

async def dis():
    for i in range (1,5):
        print("hi")
        await asyncio.sleep(2)

async def dis1():
    for i in range(1,5):
        print("bye")
        await asyncio.sleep(2)

async def main():
    await asyncio.gather(dis(),dis1())

asyncio.run(main())