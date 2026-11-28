import numpy as np

# Change only this parameter and predict the output.
p = 0.5  # Inlier fraction

result=np.ceil(np.log(.01)/np.log1p(-p**4))

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.5:
    np.testing.assert_allclose(result, 72, atol=1e-8)
