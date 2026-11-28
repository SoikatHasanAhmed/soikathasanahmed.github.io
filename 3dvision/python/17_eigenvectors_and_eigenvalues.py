import numpy as np

# Change only this parameter and predict the output.
p = 3.0  # X stretch

A=np.diag([p,1.])
result=np.linalg.eigvalsh(A)

print(result)

# Regression check for the default parameter (change p back first).
if p == 3.0:
    np.testing.assert_allclose(result, [1.0, 3.0], atol=1e-8)
