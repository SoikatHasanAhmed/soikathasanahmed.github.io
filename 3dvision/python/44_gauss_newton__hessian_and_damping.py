import numpy as np

# Change only this parameter and predict the output.
p = 0.0  # Damping λ

x=3.
r=x*x-4
J=2*x
result=x-J*r/(J*J+p)

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.0:
    np.testing.assert_allclose(result, 2.1666666666666665, atol=1e-8)
