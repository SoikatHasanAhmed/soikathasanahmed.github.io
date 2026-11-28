import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # Camera x (m)

X=np.array([4.,1,5])
C=np.array([p,0,0])
Xc=X-C
K=np.array([[800,0,320],[0,800,240],[0,0,1]])
h=K@Xc
result=h[:2]/h[2]

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, [640.0, 400.0], atol=1e-8)
