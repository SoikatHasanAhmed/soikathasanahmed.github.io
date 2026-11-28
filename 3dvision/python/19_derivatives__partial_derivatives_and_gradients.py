import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # x coordinate

x,y=p,1.
result=np.array([2*x,6*y])

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, [4.0, 6.0], atol=1e-8)
