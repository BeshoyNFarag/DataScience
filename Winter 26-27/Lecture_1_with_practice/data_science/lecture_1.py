import numpy as np

a = np.arange(10)
rng = np.random.default_rng(42)
d = rng.uniform(0,10, size = 4)
print (d)