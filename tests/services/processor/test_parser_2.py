import secrets
import pytest
from hilux_data_acq.services.processor import (Base_Parser, Request_Parser,
                                               Response_Parser,
                                               parse_request_header,
                                               parse_response_header,
                                               Parse_Error)

def test_receive_bytes_test_for_header(fake_socket):
    header = b"POST\r\nContent-Length:535\r\n\r\n"
    header_length = len(header)
    body = secrets.token_bytes(535)
    request = header + body

    socket = fake_socket(request)
    parser = Base_Parser(socket)

    assert len(header) == 28
    parser.receive_bytes(27)
    parser.test_for_header()

    n = parser.bytes_received
    assert parser.msg_buffer == request[:n]
    assert not parser.header

    parser.receive_bytes(1)
    parser.test_for_header()

    assert parser.header


    
def test_receive_bytes_and_test_for_header_recd(fake_socket):
    header = b"POST\r\nContent-Length:299\r\n\r\n"
    header_length = len(header)
    body = secrets.token_bytes(299)
    request = header + body

    socket = fake_socket(request)
    parser = Base_Parser(socket)

    parser.receive_bytes(36)
    parser.test_for_header()
    n = parser.bytes_received

    assert parser.msg_buffer == request[:n]
    assert parser.header == b"POST\r\nContent-Length:299"
    assert parser.body_start_pos == header_length

@pytest.mark.parametrize("header,method,header_fields", [
    (b"POST\r\nContent-Length:535", "POST", {"Content-Length": "535"}),
    (b"PUT\r\nContent-Length:299\r\nColour:blue", "PUT", {"Content-Length": "299",
                                                          "Colour":"blue"}),
    (b"GET", "GET", {})
])
def test_parse_valid_request_header(header, method, header_fields):
    parsed_header = parse_request_header(header)

    assert method == parsed_header["method"]
    assert header_fields == parsed_header["header_fields"]

@pytest.mark.parametrize("header,status,header_fields", [
    (b"100 OK\r\nContent-Length:300\r\nColour:green", "100 OK", {"Content-Length":"300",
                                                                  "Colour":"green"}),
    (b"400 BAD REQUEST\r\nContent-Length:0", "400 BAD REQUEST", {"Content-Length":"0"}),
    (b"400 BAD REQUEST", "400 BAD REQUEST", {})
])    
def test_parse_valid_response_header(header, status, header_fields):
    parsed_header = parse_response_header(header)

    assert status == parsed_header["status"]
    assert header_fields == parsed_header["header_fields"]


@pytest.mark.parametrize("header", [
    b"PST\r\nContent-Length:535",
    b"PUT \r\nContent-Length:299\r\nColour:blue",
    b"HEAD\r\n"
])
def test_parse_invalid_method_request_header(header):
    with pytest.raises(Parse_Error, match=r"Invalid request header: method"):
        parse_request_header(header)

@pytest.mark.parametrize("header", [
    b"101 OK\r\nContent-Length:535",
    b"400 Bad Request \r\nContent-Length:299\r\nColour:blue"
])
def test_parse_invalid_method_response_header(header):
    with pytest.raises(Parse_Error, match=r"Invalid response header: status"):
        parse_response_header(header)        


@pytest.mark.parametrize("header,method,header_fields", [
    (b"POST\r\nContent-Length:535", "POST", {"Content-Length": "535"}),
    (b"PUT\r\nContent-Length:299\r\nColour blue\r\nHeight:5f9in", "PUT", {"Content-Length": "299",
                                                                          "Height": "5f9in"}),
    (b"GET\r\n", "GET", {})
])
def test_parse_invalid_field_request_header(header, method, header_fields):
    parsed_header = parse_request_header(header)

    assert method == parsed_header["method"]
    assert header_fields == parsed_header["header_fields"]
 

def test_receive_request(fake_socket):
    body = secrets.token_bytes(3000)
    request = b"POST\r\nContent-Length:3000\r\n\r\n" + body

    socket = fake_socket(request)
    request_parser = Request_Parser(socket)
    request_parser.max_bytes_to_read = 16
    
    req = request_parser.receive_and_parse_msg()
    assert req["method"] == "POST"
    assert req["header_fields"] == {"Content-Length": "3000"}
    assert req["body"] == body



def test_receive_response(fake_socket):
    body = secrets.token_bytes(3000)
    request = b"100 OK\r\nContent-Length:3000\r\n\r\n" + body

    socket = fake_socket(request)
    response_parser = Response_Parser(socket)

    resp = response_parser.receive_and_parse_msg()
    assert resp["status"] == "100 OK"
    assert resp["header_fields"] == {"Content-Length": "3000"}
    assert resp["body"] == body
    

