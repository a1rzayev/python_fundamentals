import asyncio
# ~3 seconds for all

async def task1():
    print("Task1 started")
    await asyncio.sleep(3)
    print("Task1 finished")

async def task2():
    print("Task2 started")
    await asyncio.sleep(3)
    print("Task2 finished")

async def task3():
    print("Task3 started")
    await asyncio.sleep(3)
    print("Task3 finished")


async def main():
    await asyncio.gather( # call multiple function at the same
        task1(),
        task2(),
        task3()
    )
    print("All tasks completed")

asyncio.run(main())