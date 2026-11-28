import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # Global scale

X=p*np.array([1.,0,4])
t=p*np.array([.2,0,0])
q=X+t
result=q[:2]/q[2]

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, [0.3, 0.0], atol=1e-8)
