import asyncio

async def display():
    for i in range(1,6):
        print("hello")
        await asyncio.sleep(2)
        print("bye")

async def display1():
    for i in range(1,6):
        print("kaka")
        await asyncio.sleep(2)
        print("kaki")

async def main():
    await asyncio.gather(display(),display1())


asyncio.run(main())