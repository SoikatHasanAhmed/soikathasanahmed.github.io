import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # Timing offset (ms)

flow=500.
result=flow*p/1000

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, 1, atol=1e-8)
