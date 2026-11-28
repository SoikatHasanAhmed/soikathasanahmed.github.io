import numpy as np

# Change only this parameter and predict the output.
p = 5.0  # Depth (m)

result=p*np.array([.1,0,1])

print(result)

# Regression check for the default parameter (change p back first).
if p == 5.0:
    np.testing.assert_allclose(result, [0.5, 0.0, 5.0], atol=1e-8)
