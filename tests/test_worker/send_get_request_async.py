import asyncio
from requests_async import get

path = "/tmp/alice.unix"

if __name__ == "__main__":
    async def main():
        response, body = await get(path)
        print(f"status: {response.status}")

        print(f"n: {body['n']}")
        print(f"mean: {body['mean']}")
        print(f"rms: {body['rms']}")

    asyncio.run(main())
