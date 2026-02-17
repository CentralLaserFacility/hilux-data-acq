import os
import asyncio

import aio_pika

#from .mock_TrMPS_On_Off import TrMPS_On_Off_Producer as Producer
from .mock_single_line import Line_Producer as Producer

URL_MESSAGE = "AMQP_URL not set, e.g.: amqp://{user}:{psswd}@host:port/v-host"
QUEUE = "data-producer"

def get_url(url=None):
    return url or os.environ.get("AMQP_URL", None)

async def setup(url, producer, queue=QUEUE):
    connection = await aio_pika.connect(url)
    async with connection:
        channel = await connection.channel()
        queue = await channel.declare_queue(queue)

        await producer_loop(channel, queue, producer)


async def producer_loop(channel, queue, producer):
    while True:
        message = producer.produce(1).dumps()
        await channel.default_exchange.publish(aio_pika.Message(message),
                                               routing_key = queue.name)

        await asyncio.sleep(3)

        
        


def run():
    url = get_url()
    if not url:
        exit(URL_MESSAGE)

    producer = Producer(12, 0.1)

    asyncio.run(setup(url, producer))
