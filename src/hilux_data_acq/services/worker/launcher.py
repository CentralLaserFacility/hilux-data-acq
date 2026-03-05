import os
import signal

import zmq
from google.protobuf.message import DecodeError


from ...processors import RStat_Processor
from ...protocols import Processor_Request, Processor_Response
from . import Worker_Service

from . import logger

processor_cls = RStat_Processor
processor_args = "mean", "rms", "n"
processor_kwargs = {"n": 12}

bad_response = Processor_Response(status = Processor_Response.Status.BAD_REQUEST_400)
bad_response_s = bad_response.SerializeToString()

# urllib.urlunsplit ("ipc", None, path, None, None) returns an invalid url
def make_socket_url(path): 
    return f"ipc://{path}"

def launch_service(socket_path, nrstats, worker_name):
    url = make_socket_url(socket_path)
    
    socket_bound_log = f"ZMQ REP socket bound to {url} for service {worker_name}"
    msg_recd_log = \
        lambda request : f"message received by {worker_name}. method: {request.method} " +\
    	f"{len(request.payload)} bytes"
    msg_invalid_log = f"Service {worker_name} received invalid msg"
    sigint_recd_log = f"Service {worker_name} received SIGINT"


    def validator(service, block):
        rstats = service.processor.rstat_array_summariser.rstats
        n_rstats = len(rstats)

        return block.shape == (n_rstats,)

    service = Worker_Service(processor_cls, *processor_args,
                             validator=validator,
                             n=nrstats)

    print(os.getpid())

    with zmq.Context() as ctx:
        with ctx.socket(zmq.REP) as sock:
            sock.bind(url)
            logger.info(socket_bound_log)
            try:
                while True:
                    try:
                        message = sock.recv()
                        request = Processor_Request()
                        request.ParseFromString(message)
                        logger.info(msg_recd_log(request))
                        response = service.handle_request(request)
                        sock.send(response.SerializeToString())
                        
                    except DecodeError:
                        sock.send(bad_response_s)
                        logger.info(msg_invalid_log)
                        
            except KeyboardInterrupt:
                logger.info(sigint_recd_log)
            finally:
                sock.close()
                ctx.term()
                    
        logger.info("server shutdown")
            

        
      

        

        
        
