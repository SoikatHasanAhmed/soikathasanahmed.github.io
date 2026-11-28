import numpy as np

# Change only this parameter and predict the output.
p = 800.0  # Focal length (px)

K=np.array([[p,0,320],[0,p,240],[0,0,1]])
E=np.array([[0.,0,0],[0,0,1],[0,-1,0]])
Ki=np.linalg.inv(K)
l=Ki.T@E@Ki@np.array([500.,300,1])
result=l/np.linalg.norm(l[:2])

print(result)

# Regression check for the default parameter (change p back first).
if p == 800.0:
    np.testing.assert_allclose(result, [0.0, 1.0, -300.0], atol=1e-8)
