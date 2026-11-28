import numpy as np

# Change only this parameter and predict the output.
p = 60.0  # Angle (degrees)

a=np.array([2.,0])
t=np.deg2rad(p)
b=3*np.array([np.cos(t),np.sin(t)])
result=a@b

print(result)

# Regression check for the default parameter (change p back first).
if p == 60.0:
    np.testing.assert_allclose(result, 3, atol=1e-8)
