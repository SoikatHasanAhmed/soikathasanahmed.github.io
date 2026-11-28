import numpy as np

# Change only this parameter and predict the output.
p = 45.0  # Angle (degrees)

t=np.deg2rad(p)
c,s=np.cos(t),np.sin(t)
R=np.array([[c,-s,0],[s,c,0],[0,0,1]])
result=R@np.array([2.,1.,0])

print(result)

# Regression check for the default parameter (change p back first).
if p == 45.0:
    np.testing.assert_allclose(result, [0.7071067811865476, 2.121320343559643, 0.0], atol=1e-8)
