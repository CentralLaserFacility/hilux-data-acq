import re

class Parse_Error(RuntimeError):
    pass

header_re = re.compile(b"(.*)\r\n\r\n", re.DOTALL)# .should match all characters, including \n
status_re = re.compile(b"(100 OK|400 BAD REQUEST)(?:[\r\n]|$)")
method_re = re.compile(br"(POST|PUT|GET)(?:[\r\n]|$)")
field_re = re.compile(br"([\w-]+):([\w-]+)")

def parse_request_header(header):
    method = None
    header_fields = dict()

    pos = 0

    method_match = re.match(method_re, header)

    if method_match:
        method = method_match.group(1).decode("utf-8")
        pos = method_match.end()
    else:
        raise Parse_Error(f"Invalid request header: method = {method}")
    
    while True:
        field_m = re.search(field_re, header[pos:])
        if field_m:
            k = field_m.group(1).decode("utf-8")
            v = field_m.group(2).decode("utf-8")
            header_fields[k] = v
            pos += field_m.end()
        else:
            break

    return dict(method = method, header_fields = header_fields)

def parse_response_header(header):
    status = None
    header_fields = dict()

    pos = 0

    status_match = re.match(status_re, header)

    if status_match:
        status = status_match.group(1).decode("utf-8")
        pos = status_match.end()
    else:
        raise Parse_Error(f"Invalid response header: status = {status}")

    while True:
        field_m = re.search(field_re, header[pos:])
        if field_m:
            k = field_m.group(1).decode("utf-8")
            v = field_m.group(2).decode("utf-8")
            header_fields[k] = v
            pos += field_m.end()
        else:
            break

    return dict(status = status, header_fields = header_fields)

class Base_Parser:
    max_bytes_to_read = 1024
    max_header_size = 256

    def __init__(self, socket):
        self._socket = socket
        self._n = self.max_bytes_to_read
        self._buffer = b""
        self._header = None

    def receive_bytes(self, n = None):
        n = n or self._n
        data = self._socket.recv(n)
        self._buffer += data
        return len(data)

    def test_for_header(self):
        header_match_obj = re.match(header_re, self._buffer)
        if header_match_obj:
            self._header = header_match_obj

    @property
    def bytes_received(self):
        return len(self._buffer)

    @property
    def msg_buffer(self):
        return self._buffer
        
    @property
    def header(self):
        return self._header.group(1) if self._header else False

    @property
    def body_start_pos(self):
        return self._header.end() if self._header else None

    def _receive_and_parse_msg(self, header_parser):
        while True:
            self.receive_bytes()
            self.test_for_header()
            if self.header:
                break
            elif self.bytes_received > self.max_header_size:
                raise Parse_Error("Max header size exceeded")

        
        parsed_header = header_parser(self.header)

        if "header_fields" in parsed_header:
            content_length = int(parsed_header["header_fields"].get("Content-Length", 0))
        else:
            content_length = 0
        
        bytes_to_get = content_length - (self.bytes_received - self.body_start_pos)

        while bytes_to_get > 0:
            n = self.receive_bytes()
            bytes_to_get -= n
            print(self.bytes_received, content_length, bytes_to_get)

        return dict(**parsed_header, body=self._buffer[self.body_start_pos:])


class Request_Parser(Base_Parser):
    def receive_and_parse_msg(self):
        return super()._receive_and_parse_msg(parse_request_header)

class Response_Parser(Base_Parser):
    def receive_and_parse_msg(self):
        return super()._receive_and_parse_msg(parse_response_header)


def make_response(status, body):
    content_length = len(body)
    header = status + f"\r\nContent-Length:{content_length}" + "\r\n\r\n"

    response = header.encode("utf-8") + body
    return response
    
    
    
