import sys
import functools
import pickle
from asyncio import get_running_loop

from ...protocols import Processor_Request, Processor_Response

POST = Processor_Request.Method.POST
PUT = Processor_Request.Method.PUT
GET = Processor_Request.Method.GET

OK_200 = Processor_Response.Status.OK_200
CREATED_201 = Processor_Response.Status.CREATED_201
BAD_REQUEST_400 = Processor_Response.Status.BAD_REQUEST_400
    
class Service:
    loader = pickle.loads
    dumper = pickle.dumps
    validator = lambda block, **kwargs : True

    def __init__(self, processor_cls, *processor_args,
                 loader = None,
                 dumper = None,
                 validator = None,
                 **processor_kwargs
                 ):
        if loader:
            self.loader = loader
        if dumper:
            self.dumper = dumper
        if validator:
            self.validator = validator

        self.processor = processor_cls(*processor_args, **processor_kwargs)

    def load(self, data):
        return self.loader(data)

    def validate(self, block):
        return self.validator(block)

    def dump(self, output):
        return self.dumper(output)

    def post(self, data):
        block = self.load(data)
        if self.validator(self, block):
            self.processor.put(block)
            return (True, None)
        else:
            return (False, None)
        
    def get(self, *args):
        output = self.processor.get(*args)
        return (True, self.dumper(output))

    def put(self):
        self.processor.reset()
        return (True, None)

    def handle_request(self, request: Processor_Request) -> Processor_Response:
        response = Processor_Response()
        if request.method == POST:

            success, _ = self.post(request.payload)
            if success:
                response.status = CREATED_201
            else:
                response.status = BAD_REQUEST_400
            
        elif request.method == PUT:
            success, _ = self.put()
            if success:
                response.status = OK_200
            else:
                response.status = BAD_REQUEST_400
                
        elif request.method == GET:
            success, response_payload = self.get()
            if success:
                 response.status = OK_200
                 response.payload = response_payload
            else:
                response.status = BAD_REQUEST_400

        else:
            response.status = BAD_REQUEST_400
        
        return response

