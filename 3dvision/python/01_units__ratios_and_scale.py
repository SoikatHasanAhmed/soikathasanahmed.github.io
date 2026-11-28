import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Depth Z (m)

X=2
result=X/p

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, 0.5, atol=1e-8)
