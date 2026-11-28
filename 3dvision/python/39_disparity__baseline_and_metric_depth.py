import numpy as np

# Change only this parameter and predict the output.
p = 40.0  # Disparity (px)

f,B=800.,.2
result=f*B/p

print(result)

# Regression check for the default parameter (change p back first).
if p == 40.0:
    np.testing.assert_allclose(result, 4, atol=1e-8)
