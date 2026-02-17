ACQ Worker
==========

Workers, running processes in event loop
Processes:
	consume data from sources: async iterable,
	                           async interator,
				   asyncio.Queue

	process data
	put contents of maintained data structures into PVs, websockets, ...

::
   
   Client* <-------> Worker <------->* Data Stream <*------->* Data Processor

Data Streams are asynchronous wrt each other.

Two async streams, S_X and S_Y, of object instances x and y of types X and Y, sharing an attribute, x.k, y.k of type K.  Logically related, pairwise. These can both go into a processor that stores a hash table keyed on such an attribute holding a data structure of x and y instances.

Client requests summary of data stream via API
if data stream has worker, 
     service connects client to worker
else:
     service creates worker, then connects

use rabbitmq to express connection

Worker has async_iterator -> express expectations of when raises StopAsyncIteration, exceptions and anything else

Data validation should happen at boundary along with deserialisation - e.g., marshmallow

::

   # consumer task
   async for block in async_iterator:
   	processor.put(block)

   # 

     


