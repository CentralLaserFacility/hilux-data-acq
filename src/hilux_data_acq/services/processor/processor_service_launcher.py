import os
import logging
from socketserver import BaseRequestHandler
from ..processors import RStat_Processor
from .handler import Processor_Service_Handler
from .processor_service import Processor_Service

name = "rstat-worker"
logfile = "/tmp/rstat-worker.log"
loglevel = logging.DEBUG
path = "/tmp/rstat-worker.sock"
host = None
port = None
processor_cls = RStat_Processor
processor_args = "mean", "rms"
processor_kwargs = {"n": 12}


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
fh = logging.FileHandler(logfile)
fh.setLevel(logging.INFO)

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
fh.setFormatter(formatter)
logger.addHandler(fh)


if path is not None:
    from socketserver import UnixStreamServer as Base_Server
    server_address = path
elif host is not None and port is not None:
    from socketserver import TCPServer as Base_Server
    server_address = None

def launch_service():
    
    

    def validator(service, block):
        rstats = service.processor.rstat_array_summariser.rstats
        n_rstats = len(rstats)

        return block.shape == (n_rstats,)

    service = Processor_Service(processor_cls, *processor_args,
                                validator=validator,
                                n = 12)

    
    class Server(Base_Server):
        def __init__(self, processor_service, server_address):
            self.service = processor_service
            super().__init__(server_address,                        
                             Processor_Service_Handler)


    with Server(service, server_address) as server:
        try:
            logger.info("Server launched")
            server.serve_forever()
        finally:
            logger.info("Server shutdown")
            if path is not None:
                os.remove(path)
            
        



