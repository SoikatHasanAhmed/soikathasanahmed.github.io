import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # Camera center x (m)

R=np.eye(3)
C=np.array([p,0,0])
T=np.eye(4)
T[:3,:3]=R
T[:3,3]=-R@C
result=(T@np.array([4.,1,5,1]))[:3]

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, [2.0, 1.0, 5.0], atol=1e-8)
