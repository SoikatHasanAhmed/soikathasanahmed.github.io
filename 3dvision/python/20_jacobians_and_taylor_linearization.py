import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Depth Z (m)

f,X=800.,1.
result=np.array([f/p,-f*X/p**2])

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, [200.0, -50.0], atol=1e-8)
