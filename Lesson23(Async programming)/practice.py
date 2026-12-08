import asyncio
import time

# balance = 150
# store = {"Apple": [4, 0.5]}

async def verify_student():
    print("Checking student info...")
    await asyncio.sleep(2)
    print("Student info verified...")

async def check_tuition():
    print("Checking tution info...")
    await asyncio.sleep(5)
    print("Tution info verified...")

async def send_notification():
    print("Sending notification...")
    await asyncio.sleep(1)
    print("Notification sent...")
 
async def main():
    start = time.time()

    await asyncio.gather(
        verify_student(),
        check_tuition(),
        send_notification()
    )

    end = time.time()

    print("All operations completed!")
    print(f"Time spent: {end - start:.2f} seconds")

asyncio.run(main())