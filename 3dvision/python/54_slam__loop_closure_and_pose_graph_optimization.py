import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # Loop closure weight

result=1/(1+p)

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, 0.3333333333333333, atol=1e-8)
