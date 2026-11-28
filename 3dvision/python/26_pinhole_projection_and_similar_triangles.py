import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Depth (m)

X,f,cx=1.,800.,320.
result=f*X/p+cx

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, 520, atol=1e-8)
