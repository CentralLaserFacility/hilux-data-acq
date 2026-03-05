import pickle
import zmq
import numpy as np
from hilux_data_acq.protocols import Processor_Request, Processor_Response

def post(body, path):
    context = zmq.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("ipc://" + path)

    request = Processor_Request()
    request.method = Processor_Request.Method.POST
    request.payload = body
    msg = request.SerializeToString()

    socket.send(msg)
    _response = socket.recv()
    
    response = Processor_Response()
    response.ParseFromString(_response)

    return response

def get(path):
    context = zmq.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("ipc://" + path)

    request = Processor_Request()
    request.method = Processor_Request.Method.GET
    msg = request.SerializeToString()

    socket.send(msg)
    _response = socket.recv()
    
    response = Processor_Response()
    response.ParseFromString(_response)
    body = pickle.loads(response.payload)
    
    return response, body

def put(path):
    context = zmq.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("ipc://" + path)

    request = Processor_Request()
    request.method = Processor_Request.Method.PUT
    msg = request.SerializeToString()

    socket.send(msg)
    _response = socket.recv()
    
    response = Processor_Response()
    response.ParseFromString(_response)

    return response

        
