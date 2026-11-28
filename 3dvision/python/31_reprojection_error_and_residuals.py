import numpy as np

# Change only this parameter and predict the output.
p = 104.0  # Predicted u (px)

r=np.array([p-100.,203.-200])
result=r@r

print(result)

# Regression check for the default parameter (change p back first).
if p == 104.0:
    np.testing.assert_allclose(result, 25, atol=1e-8)
