import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # Homogeneous scale

h=p*np.array([2.,3.,1.])
result=h[:2]/h[2]

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, [2.0, 3.0], atol=1e-8)
