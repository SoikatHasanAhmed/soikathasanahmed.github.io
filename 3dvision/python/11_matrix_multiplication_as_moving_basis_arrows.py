import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # Shear

A=np.array([[2.,p],[0.,1.]])
result=A@np.array([1.,2.])

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, [4.0, 2.0], atol=1e-8)
