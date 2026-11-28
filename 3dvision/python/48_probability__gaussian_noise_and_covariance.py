import numpy as np

# Change only this parameter and predict the output.
p = 0.01  # Position standard deviation (m)

J=200.
result=J*p

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.01:
    np.testing.assert_allclose(result, 2, atol=1e-8)
