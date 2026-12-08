import asyncio

product = {"phone": [500, 3]}
balance = 1000

async def check_product():
    if product["phone"][1] > 0:
        print("Product isavailable")
        return True
    return False

async def process_payment():
    balance = 1000
    if balance >= product["phone"][0]:
        balance -= product["phone"][0]
        print("Payment done")
        return True
    return False

async def prepare_delivery():
    await asyncio.sleep(1)
    product["phone"][1] -= 1
    print("Delivery is ready")

async def main():
    if await check_product():
        if await process_payment():
            await prepare_delivery()
        else:
            print("insufficient money")


asyncio.run(main())