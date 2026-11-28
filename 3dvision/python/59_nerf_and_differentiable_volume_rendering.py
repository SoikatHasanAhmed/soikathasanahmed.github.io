import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # First density

a=1-np.exp(-p)
b=.5
result=np.array([a,(1-a)*b,(1-a)*(1-b)])

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, [0.6321205588285577, 0.18393972058572117, 0.18393972058572117], atol=1e-8)
