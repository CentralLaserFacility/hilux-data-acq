from requests import put

path = "/tmp/alice.unix"

if __name__ == "__main__":
    response = put(path)
    print(f"status: {response.status}")
