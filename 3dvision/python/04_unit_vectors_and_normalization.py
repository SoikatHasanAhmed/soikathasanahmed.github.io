import numpy as np

# Change only this parameter and predict the output.
p = 3.0  # Horizontal component

v=np.array([p,4.])
result=v/np.linalg.norm(v)

print(result)

# Regression check for the default parameter (change p back first).
if p == 3.0:
    np.testing.assert_allclose(result, [0.6, 0.8], atol=1e-8)
