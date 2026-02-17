def parse_request(request, encoding="utf-8"):
    headers = {}
    method_line, *fields = request.split(b"\r\n")

    def decode_and_strip_whitespace(b, lstrip = True):
        return b.decode(encoding=encoding).rstrip().lstrip() \
            if lstrip else b.decode(encoding=encoding).rstrip()
    
    
    method = decode_and_strip_whitespace(method_line, False)
    
    while True:
        field = fields.pop(0)
        if field == b"":
            break
        else:
            key, _, value = field.partition(b":")
            headers[decode_and_strip_whitespace(key)] = decode_and_strip_whitespace(value)
                

    try:
        body = fields[0]
    except IndexError:
        body = b""

    return dict(method = method,
                headers = headers,
                body = body)

def validate_method(parsed_request):
    is_valid = parsed_request["method"] in ["GET", "POST", "PUT"]
    return is_valid

def validate_content_length(parsed_request):
    content_length = parsed_request["headers"].get("Content-Length", None)

    if content_length:
        try:
            content_length = int(content_length)
            return content_length == len(parsed_request["body"])
        except ValueError:
            return False

    else:
        return len(parsed_request["body"]) == 0

validators = [validate_method, validate_content_length]

def validate_parsed_request(parsed_request):
    return all(v(parsed_request) for v in validators)
            
        

    

    
        
    
    
