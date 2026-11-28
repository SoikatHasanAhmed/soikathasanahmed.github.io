import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # Origin x (m)

P=np.array([3.,2.,1.])
C=np.array([p,0,0])
result=P-C

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, [2.0, 2.0, 1.0], atol=1e-8)
