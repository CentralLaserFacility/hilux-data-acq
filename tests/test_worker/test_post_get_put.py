import subprocess
import os
import pytest
import numpy as np
from requests_async import post, get, put

@pytest.mark.asyncio
async def test_post_put_get(random_array):
    path = "/tmp/alice.unix"
    name = "alice"
    nrstats = 12
    nrand_post_reqs = 3
    
    p = subprocess.Popen(["launch-worker",
                          "--socket-path", path,
                          "--worker-name", name,
                          "--nrstats", str(nrstats)])
    
    ra = random_array()



    data = np.zeros( (nrand_post_reqs, nrstats) )

    for i in range(nrand_post_reqs):
        arr = ra(nrstats) # random standard normal
        data[i,::] =  arr 

        body = arr.dumps()

        response = await post(body, path)
        assert response.status == 201

    response, body = await get(path)
    assert response.status == 200

    assert np.allclose(body["mean"], np.mean(data, axis=0) )
    assert body["n"] == [nrand_post_reqs] * nrstats

    response = await put(path)
    assert response.status == 200

    response, body = await get(path)
    assert response.status == 200

    assert np.array_equal(body["mean"], np.zeros( (nrstats,) ))
    assert body["n"] == [0] * nrstats

    p.kill()
    os.remove(path)
    


    

    
    
    
    
