import pickle

import numpy as np

from hilux_data_acq.services.worker import Worker_Service
from hilux_data_acq.processors import RStat_Processor

def test_rstat_processor_service(random_array):
    n = 12

    def validator(service, block):
        rstats = service.processor.rstat_array_summariser.rstats
        n_rstats = len(rstats)

        return block.shape == (n_rstats,)

    service = Worker_Service(RStat_Processor, "mean", "rms", "n",
                             validator=validator,
                             n = 12)

    input_data = random_array()(20, n)

    for block in input_data:
        serialised_data = pickle.dumps( block )
        assert service.post(serialised_data)


    success, output = service.get()
    deserialised_output = pickle.loads(output)
    
    assert "mean" in deserialised_output
    assert "rms" in  deserialised_output
    assert "n" in deserialised_output

    service.put()
        
        

    
        
        
        
   


        
    
    
    
        
