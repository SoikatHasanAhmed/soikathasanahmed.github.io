import numpy as np

# Change only this parameter and predict the output.
p = 90.0  # Angle (degrees)

a=np.array([2.,0,0])
t=np.deg2rad(p)
b=3*np.array([np.cos(t),np.sin(t),0])
result=np.cross(a,b)

print(result)

# Regression check for the default parameter (change p back first).
if p == 90.0:
    np.testing.assert_allclose(result, [0.0, 0.0, 6.0], atol=1e-8)
