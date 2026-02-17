import sys
import functools
import pickle
from asyncio import get_running_loop
    
class Processor_Service:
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
            return True
        else:
            return False
        
    def get(self, *args):
        output = self.processor.get(*args)
        return self.dumper(output)

    def put(self):
        self.processor.reset()
        return True
    
