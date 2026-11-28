import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # Second displacement (m)

T1=np.eye(4)
T1[0,3]=1
T2=np.eye(4)
T2[0,3]=p
result=(T1@T2)[:3,3]

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, [2.0, 0.0, 0.0], atol=1e-8)
