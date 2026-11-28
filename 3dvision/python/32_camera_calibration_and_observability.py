import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Board distance (m)

f,spacing=800.,.1
result=f*spacing/p

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, 20, atol=1e-8)
