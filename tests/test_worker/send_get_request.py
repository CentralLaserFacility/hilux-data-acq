from requests import get

path = "/tmp/alice.unix"

if __name__ == "__main__":
    response, body = get(path)
    print(f"status: {response.status}")

    print(f"n: {body['n']}")
    print(f"mean: {body['mean']}")
    print(f"rms: {body['rms']}")
