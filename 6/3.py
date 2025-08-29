import asyncio

async def read_file(file_id: int):
    print(f"Читаю файл {file_id}...")
    await asyncio.sleep(2)
    print(f"Файл {file_id} прочитан")

async def main():
    for i in range(1, 6):  
        await read_file(i)

asyncio.run(main())
