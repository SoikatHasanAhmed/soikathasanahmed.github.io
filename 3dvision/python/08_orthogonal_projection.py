import numpy as np

# Change only this parameter and predict the output.
p = 45.0  # Direction angle (degrees)

a=np.array([3.,4.])
t=np.deg2rad(p)
b=np.array([np.cos(t),np.sin(t)])
q=b*(a@b)/(b@b)
result=q

print(result)

# Regression check for the default parameter (change p back first).
if p == 45.0:
    np.testing.assert_allclose(result, [3.5, 3.5], atol=1e-8)
