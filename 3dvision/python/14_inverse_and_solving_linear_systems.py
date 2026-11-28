import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # Small scale

A=np.diag([p,1.])
result=np.linalg.solve(A,np.array([1.,1.]))

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, [1.0, 1.0], atol=1e-8)
