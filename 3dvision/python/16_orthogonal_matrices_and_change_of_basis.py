import numpy as np

# Change only this parameter and predict the output.
p = 45.0  # Angle (degrees)

t=np.deg2rad(p)
c,s=np.cos(t),np.sin(t)
Q=np.array([[c,-s],[s,c]])
result=Q.T@Q@np.array([2.,1.])

print(result)

# Regression check for the default parameter (change p back first).
if p == 45.0:
    np.testing.assert_allclose(result, [2.0, 1.0], atol=1e-8)
