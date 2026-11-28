import numpy as np

# Change only this parameter and predict the output.
p = 4.0  # Residual magnitude

r=p
result=np.array([.5*r*r,.5*r*r if r<=1 else r-.5])

print(result)

# Regression check for the default parameter (change p back first).
if p == 4.0:
    np.testing.assert_allclose(result, [8.0, 3.5], atol=1e-8)
