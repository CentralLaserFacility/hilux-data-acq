import re
import numpy as np
import pytest
from gsl_rstat import RStat
from hilux_data_acq.processors import RStat_Array_Summariser, RStat_Processor

def test_rstat_summariser(random_array):
    summ = RStat_Array_Summariser(12)
    
    assert len(summ.rstats) == 12
    assert all( isinstance(thing, RStat) for thing in summ.rstats )
    
    ra = random_array()

    block = ra(3, 4)

    summ.add(np.nditer(block))
    assert summ.n == [1]*12

    for i in range(1000):
        summ.add(np.nditer(ra(3, 4)))

    assert all( [x == y.n    	 for x, y in zip(summ.n,	summ.rstats)] )
    assert all( [x == y.min  	 for x, y in zip(summ.min,	summ.rstats)] )
    assert all( [x == y.max  	 for x, y in zip(summ.max,	summ.rstats)] )
    assert all( [x == y.mean 	 for x, y in zip(summ.mean,	summ.rstats)] )
    assert all( [x == y.variance for x, y in zip(summ.variance, summ.rstats)] )
    assert all( [x == y.sd   	 for x, y in zip(summ.sd,	summ.rstats)] )
    assert all( [x == y.sd_mean  for x, y in zip(summ.sd_mean,	summ.rstats)] )
    assert all( [x == y.rms  	 for x, y in zip(summ.rms,	summ.rstats)] )
    assert all( [x == y.skew  	 for x, y in zip(summ.skew,	summ.rstats)] )
    assert all( [x == y.kurtosis for x, y in zip(summ.kurtosis,	summ.rstats)] )
    assert all( [x == y.median	 for x, y in zip(summ.median,	summ.rstats)] )
    assert all( [x == y.norm	 for x, y in zip(summ.norm,	summ.rstats)] )


    regex = re.escape("RStat_Array_Summariser: len(rstats) and len(data) must match")
    with pytest.raises(ValueError, match = regex):
        block = ra(2, 4)
        summ.add(np.nditer(block))

    with pytest.raises(ValueError, match = regex):
        block = ra(4, 4)
        summ.add(np.nditer(block))

    assert summ.n == [1001]*12

    summ.reset()

    assert summ.n == [0]*12
    

def test_rstat_processor(random_array):
    ra = random_array()
    
    proc = RStat_Processor("mean", "variance", n = 12)

    for i in range(100):
        proc.put(np.nditer(ra(3, 4)))

    stats = proc.get()
    assert stats["mean"] == [rstat.mean for rstat in proc.rstat_array_summariser.rstats]
    assert stats["variance"] == [rstat.variance for rstat in proc.rstat_array_summariser.rstats]


    assert [ rstat.n for rstat in proc.rstat_array_summariser.rstats ] == [100]*12
    
    proc.reset()

    assert [ rstat.n for rstat in proc.rstat_array_summariser.rstats ] == [0]*12
    
        

    

    
        
        



    
    



    
