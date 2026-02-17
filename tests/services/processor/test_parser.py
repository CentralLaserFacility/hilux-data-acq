import pytest

from hilux_data_acq.services.processor.request_parser import parse_request, validate_parsed_request

valid_post = b"POST \r\nContent-Length: 12\r\nAnother-Field:   Rabbits123!&     \r\nPhone-number: 020 1234 5678\r\n\r\nABC DEF GHIj"
valid_put = b"PUT \r\nContent-Length: 0\r\n\r\n"
valid_get = b"GET \r\n\r\n"
another_valid_get = b"GET \r\n"

no_method = b"\r\nContent-Length: 12\r\nAnother-Field:   Rabbits123!&     \r\nPhone-number: 020 1234 5678\r\n\r\nABC DEF GHIj"
bad_method1 = b" PUT \r\nContent-Length: 0\r\n\r\n"
bad_method2 = b"HEAD \r\nContent-Length: 0\r\n\r\n"

body_no_content_length = b"POST \r\n\r\nAnother-Field:   Rabbits123!&     \r\nPhone-number: 020 1234 5678\r\n\r\nABC DEF GHIj"

no_body_positive_content_length = b"POST \r\nContent-Length: 12\r\nAnother-Field:   Rabbits123!&     \r\nPhone-number: 020 1234 5678\r\n"

no_body_positive_content_length_trailing_CRLF = b"POST \r\nContent-Length: 12\r\nAnother-Field:   Rabbits123!&     \r\nPhone-number: 020 1234 5678\r\n\r\n"

bad_content_length1 =  b"PUT \r\nContent-Length: a\r\n\r\n"

def test_parse_post():
    
    parsed_request = parse_request(valid_post)

    assert parsed_request["method"] == "POST"
    
    headers = parsed_request["headers"]
    assert {"Content-Length", "Another-Field", "Phone-number"} == set(headers.keys())
    assert headers["Content-Length"] == "12"
    assert headers["Another-Field"] == "Rabbits123!&"
    assert headers["Phone-number"] == "020 1234 5678"

    body = parsed_request["body"]
    assert isinstance(body, bytes)
    assert body == b"ABC DEF GHIj"
    

def test_parse_put():
    
    
    parsed_request = parse_request(valid_put)

    assert parsed_request["method"] == "PUT"

    headers = parsed_request["headers"]
    assert {"Content-Length"} == set(headers.keys())
    assert headers["Content-Length"] == "0"

    body = parsed_request["body"]
    assert isinstance(body, bytes)
    assert body == b""
    

def test_parse_get():
    parsed_request = parse_request(valid_get)

    assert parsed_request["method"] == "GET"

    headers = parsed_request["headers"]
    assert len(headers.keys()) == 0

    body = parsed_request["body"]
    assert isinstance(body, bytes)
    assert body == b""

def test_parse_no_body_no_trailing_CRLF():
    parsed_request = parse_request(another_valid_get)

    assert parsed_request["method"] == "GET"

    headers = parsed_request["headers"]
    assert len(headers.keys()) == 0

    body = parsed_request["body"]
    assert isinstance(body, bytes)
    assert body == b""

@pytest.mark.parametrize("req,is_valid",
                         [(valid_put, True),
                          (valid_post, True),
                          (valid_get, True),
                          (no_method, False),
                          (bad_method1, False),
                          (bad_method2, False)
                         ])
def test_validate_method(req, is_valid):
    from hilux_data_acq.services.processor.request_parser import validate_method

    assert validate_method(parse_request(req)) is is_valid
    


@pytest.mark.parametrize("req,is_valid",
                         [(bad_content_length1, False),
                          (body_no_content_length, False),
                          (no_body_positive_content_length, False), 
                          (no_body_positive_content_length_trailing_CRLF, False),
                          (valid_put, True),
                          (valid_post, True),
                          (valid_get, True)
                          ])
def test_validate_content_length(req, is_valid):
    from hilux_data_acq.services.processor.request_parser import validate_content_length

    assert validate_content_length(parse_request(req)) is is_valid




@pytest.mark.parametrize("req,is_valid",
                          [(valid_put, True),
                           (valid_post, True),
                           (valid_get, True),
                           (no_method, False),
                           (bad_method1, False),
                           (bad_method2, False),
                           (body_no_content_length, False),
                           (no_body_positive_content_length, False),
                           (no_body_positive_content_length_trailing_CRLF, False),
                           (bad_content_length1, False)
                           ])    
def test_validate_parsed_request(req, is_valid):
    assert validate_parsed_request(parse_request(req)) is is_valid




    
