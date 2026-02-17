import typing as t

from gsl_rstat import RStat

from . import Processor

class RStat_Array_Summariser:
    def __init__(self, n: int):
        self._rstats = [RStat() for i in range(n)]

    @property
    def rstats(self):        
        return self._rstats

    def add(self, data: Iterable[float]) -> None:
        try:
            data_rstat = [ (d, r) for d, r in zip(data, self.rstats, strict = True) ]
            for d, r in data_rstat:
                r.add(d)
        except ValueError as e:
            raise ValueError("RStat_Array_Summariser: len(rstats) and len(data) must match") from e

    def reset(self):
        for rstat in self._rstats:
            rstat.reset()
                                
    @property
    def n(self):
        return [ r.n for r in self._rstats ]

    @property
    def min(self):
        return [ r.min for r in self._rstats ]

    @property
    def max(self):
        return [ r.max for r in self._rstats ]
    
    @property
    def mean(self):
        return [ r.mean for r in self._rstats ]

    @property
    def variance(self):
        return [ r.variance for r in self._rstats ]

    @property
    def sd(self):
        return [ r.sd for r in self._rstats ]

    @property
    def sd_mean(self):
        return [ r.sd_mean for r in self._rstats ]

    @property
    def rms(self):
        return [ r.rms for r in self._rstats ]

    @property
    def skew(self):
        return [ r.skew for r in self._rstats ]

    @property
    def kurtosis(self):
        return [ r.kurtosis for r in self._rstats ]

    @property
    def median(self):
        return [ r.median for r in self._rstats ]

    @property
    def norm(self):
        return [ r.norm for r in self._rstats ]
   

class RStat_Processor(Processor[t.Iterable[float], t.Iterable[float]]):
    def __init__(self, *statistics, n = 128):
        self._rstat_array_summariser = RStat_Array_Summariser(n)

        for stat in statistics:
            if not hasattr(self._rstat_array_summariser, stat):
                raise RuntimeError(f"RStat_Processor. Invalid statistic: {stat}")
        
        self.statistics = list(statistics)

    def put(self, data: t.Iterable[float]):
        self._rstat_array_summariser.add(data)

    @property
    def rstat_array_summariser(self):
        return self._rstat_array_summariser

    def get(self):
        return {statistic: getattr(self._rstat_array_summariser, statistic) \
                for statistic in self.statistics}

    def reset(self):
        self._rstat_array_summariser.reset()
        


