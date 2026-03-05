import numpy as np
from requests import post

path = "/tmp/alice.unix"

rng = np.random.default_rng()

arr = np.array(rng.standard_normal(12))
body = arr.dumps()


if __name__ == "__main__":
    response = post(body, path)
    print(f"status: {response.status}")
    
