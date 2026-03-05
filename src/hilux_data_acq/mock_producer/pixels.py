import asyncio
import json
from websockets.exceptions import ConnectionClosed
from websockets.asyncio.server import serve

import numpy as np
from .utils import gaussian, random_walk_1d

def run():
    url = "ws://localhost:8001"

    loc1, height1, scale1 = 22.7, 4.2, 5.0
    loc2, height2, scale2 = 61.2, 2.1, 7.0

    x = np.array(range(128))

    rw1 = random_walk_1d(height1, .2)
    rw2 = random_walk_1d(height2, .8)

    async def producer_handler(websocket):
        while True:
            try:
                height1 = next(rw1)
                height2 = next(rw2)

                mu1 = gaussian(loc1, height1, scale1)
                mu2 = gaussian(loc2, height2, scale2)

                pixel_value = mu1(x) + mu2(x)
                
                message = [dict(x=x, y=y) for x, y in enumerate(pixel_value)]
                
                await websocket.send(json.dumps(message))
                await asyncio.sleep(1)
            except ConnectionClosed:
                break

    async def main():
        async with serve(producer_handler, "localhost", 8001) as server:
            await server.serve_forever()


    asyncio.run(main())

    

    

