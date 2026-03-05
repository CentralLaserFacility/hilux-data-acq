import logging
from socketserver import BaseRequestHandler

from .processor_protocol import Request_Parser, make_response

logfile = "/tmp/rstat-worker.log"
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
fh = logging.FileHandler(logfile)
fh.setLevel(logging.INFO)

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
fh.setFormatter(formatter)
logger.addHandler(fh)

class Processor_Service_Handler(BaseRequestHandler):
    def handle(self):
        parser = Request_Parser(self.request)
        req = parser.receive_and_parse_msg()
        logger.info(f'{len(req["body"])} bytes received. method={req["method"]}')
        if req["method"] == "GET":
            resp_body = self.server.service.get()
            response = make_response("100 OK", resp_body)
        elif req["method"] == "PUT":
            self.server.service.put()
            response = make_response("100 OK", body=b"")
        elif req["method"] == "POST":
            valid = self.server.service.post(req["body"])
            if valid:
                response = make_response("100 OK", body=b"")
            else:
                response = make_response("400 BAD REQUEST", body=b"")

        else:
            response = make_response("400 BAD REQUEST", body=b"")

        self.request.sendall(response)
        self.request.close()
        
