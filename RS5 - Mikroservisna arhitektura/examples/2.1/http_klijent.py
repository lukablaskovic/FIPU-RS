import asyncio

import aiohttp

URL = "http://localhost:8080/"


async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get(URL) as odgovor:
            print(odgovor.status)


asyncio.run(main())
