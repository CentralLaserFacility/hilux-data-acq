import pickle
import zmq
import zmq.asyncio
import numpy as np
from hilux_data_acq.protocols import Processor_Request, Processor_Response

async def post(body, path):
    context = zmq.asyncio.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("ipc://" + path)

    request = Processor_Request()
    request.method = Processor_Request.Method.POST
    request.payload = body
    msg = request.SerializeToString()

    await socket.send(msg)
    _response = await socket.recv()
    
    response = Processor_Response()
    response.ParseFromString(_response)

    return response

async def get(path):
    context = zmq.asyncio.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("ipc://" + path)

    request = Processor_Request()
    request.method = Processor_Request.Method.GET
    msg = request.SerializeToString()

    await socket.send(msg)
    _response = await socket.recv()
    
    response = Processor_Response()
    response.ParseFromString(_response)
    body = pickle.loads(response.payload)
    
    return response, body

async def put(path):
    context = zmq.asyncio.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("ipc://" + path)

    request = Processor_Request()
    request.method = Processor_Request.Method.PUT
    msg = request.SerializeToString()

    await socket.send(msg)
    _response = await socket.recv()
    
    response = Processor_Response()
    response.ParseFromString(_response)

    return response

        
