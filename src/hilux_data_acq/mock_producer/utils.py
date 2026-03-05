import math
import numpy as np
import scipy.stats

def gaussian(loc, height, scale):
    def _inner(x):
        return height * np.exp(-(x - loc) * (x - loc) / scale / scale)

    return _inner

def random_walk_1d(x0, scale, xmin=0, xmax=None):
    rng = np.random.default_rng()
    norm = scipy.stats.norm

    log_x = math.log(x0)

    while True:
        log_x = log_x + norm.rvs(scale=scale)
        yield math.exp(log_x)
    



if __name__ == "__main__":
    from matplotlib.figure import Figure

    fig = Figure()
    ax = fig.subplots(1)

    mu1 = gaussian(22.7, 4.2, 5.0)
    mu2 = gaussian(61.2, 2.1, 7.0)
    

    x = np.linspace(0, 128, 500)
    y = mu1(x) + mu2(x)

    ax.plot(x, y)
    fig.savefig("gaussian.png")
