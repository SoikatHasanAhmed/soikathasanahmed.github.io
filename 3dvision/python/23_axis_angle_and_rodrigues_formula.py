import numpy as np

# Change only this parameter and predict the output.
p = 60.0  # Angle (degrees)

k=np.array([0.,0,1])
v=np.array([1.,0,1])
t=np.deg2rad(p)
result=v*np.cos(t)+np.cross(k,v)*np.sin(t)+k*(k@v)*(1-np.cos(t))

print(result)

# Regression check for the default parameter (change p back first).
if p == 60.0:
    np.testing.assert_allclose(result, [0.5, 0.8660254037844386, 1.0], atol=1e-8)
