import asyncio
from requests_async import put

path = "/tmp/alice.unix"

if __name__ == "__main__":
    async def main():
        response = await put(path)
        print(f"status: {response.status}")

    asyncio.run(main())
