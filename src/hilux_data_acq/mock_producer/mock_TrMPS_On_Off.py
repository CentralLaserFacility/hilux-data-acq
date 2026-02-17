import numpy as np
import scipy

def _2peak_mean_line(loc1, scale1, loc2, scale2, n_pixels):
    x = np.linspace(0, n_pixels, n_pixels)
    peak1 = scipy.stats.cauchy.pdf(x, loc=loc1, scale=scale1)
    peak2 = scipy.stats.cauchy.pdf(x, loc=loc2, scale=scale2)
    
    return peak1 + peak2


def add_noise(mean_line, epsilon, rng=None):
    rng = rng or np.random.default_rng()

    data = mean_line + scipy.stats.norm.rvs(loc = mean_line, scale = epsilon, random_state = rng)

    return data

def _integerify(line, clip_low, clip_high, low, high):
    line = np.minimum( clip_high, np.maximum(clip_low, line) )

    fac = (high - low)/(clip_high - clip_low)

    return np.floor( low + np.multiply( np.subtract(line, clip_low), fac ) ).astype(np.int32)

    
def get_data(n_lines, n_pixels, rng=None) -> np.typing.NDArray[np.int32]:
    rng = rng or np.random.default_rng()

    y = np.zeros( ( n_lines, n_pixels) )
    
    mu_on = _2peak_mean_line(80, 4.0, 130, 3.0, n_pixels)
    mu_off = _2peak_mean_line(70, 4.0, 140, 3.0, n_pixels)
    
    y[0::2, ::] = scipy.stats.norm.rvs(loc=mu_on[np.newaxis, ::], scale=.01, size=(n_lines//2, n_pixels))
    y[1::2, ::] = scipy.stats.norm.rvs(loc=mu_off[np.newaxis, ::], scale=.01, size=(n_lines//2, n_pixels))

    return _integerify(y, 0, 0.3, 0, 1 << 4)



class TrMPS_On_Off_Producer:
    def __init__(self, n_pixels, noise_epsilon, rng=None):
        self.n_pixels = n_pixels
        self.eps = noise_epsilon
        self.rng = rng or np.random.default_rng()
        self.mu_on = _2peak_mean_line(80, 4.0, 130, 3.0, n_pixels)
        self.mu_off = _2peak_mean_line(70, 4.0, 140, 3.0, n_pixels)


    def produce(self, n_lines) -> np.typing.ArrayLike:
        n_p = self.n_pixels
        eps = self.eps
        mu_on = self.mu_on
        mu_off = self.mu_off

        y = np.zeros( ( n_lines, n_p) )
        
        y[0::2, ::] = scipy.stats.norm.rvs(loc=mu_on[np.newaxis, ::],
                                           scale=eps,
                                           size=(n_lines//2, n_p))
        
        y[1::2, ::] = scipy.stats.norm.rvs(loc=mu_off[np.newaxis, ::],
                                           scale=eps,
                                           size=(n_lines//2, n_p))

        return _integerify(y, 0, 0.3, 0, 1 << 4)
