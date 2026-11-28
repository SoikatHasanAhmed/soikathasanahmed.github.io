import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # X scale

A=np.array([[p,.5],[0.,2.]])
result=np.linalg.det(A)

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, 4, atol=1e-8)
