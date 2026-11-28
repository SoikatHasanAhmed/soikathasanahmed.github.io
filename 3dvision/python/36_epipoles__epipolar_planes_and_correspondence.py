import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Depth Z (m)

B=.2
X,Y=1.,.5
result=np.array([X/p,Y/p,(X-B)/p,Y/p])

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, [0.25, 0.125, 0.2, 0.125], atol=1e-8)
