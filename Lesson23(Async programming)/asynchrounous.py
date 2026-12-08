import asyncio # library for asynchronous input output

async def download():
    print("Downloading!")

    await asyncio.sleep(2) # await(waits for completeion), sleep(delay)

    print("Download completed!")

# say_hello() # impossible to be ran

asyncio.run(download())