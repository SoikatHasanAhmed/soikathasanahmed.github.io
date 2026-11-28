import numpy as np

# Change only this parameter and predict the output.
p = 0.0  # Candidate camera Cx (m)

f=800.
X,Z=1.,4.
u=f*(X-p)/Z
result=(u-200.)**2

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.0:
    np.testing.assert_allclose(result, 0, atol=1e-8)
