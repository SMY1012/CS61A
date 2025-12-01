import asyncio
async def print_even_number():
    for i in range(1,11):
        if i % 2 == 0 :
            print(f'Even number :{i}')
            await asyncio.sleep(1)
async def print_odd_number():
    for i in range(1,11):
        if i % 2 == 1:
            print(f'Odd number :{i}')
            await asyncio.sleep(1)
async def main():
    task1 = asyncio.create_task(print_odd_number())
    task2 = asyncio.create_task(print_even_number())
    await asyncio.gather(task1,task2)
if __name__ == '__main__':
    asyncio.run(main())
    