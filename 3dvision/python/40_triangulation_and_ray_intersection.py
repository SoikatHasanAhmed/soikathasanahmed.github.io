import numpy as np

# Change only this parameter and predict the output.
p = 0.2  # Second normalized x

P1=np.eye(3,4)
P2=P1.copy()
P2[0,3]=-.2
A=np.vstack([.25*P1[2]-P1[0],.1*P1[2]-P1[1],p*P2[2]-P2[0],.1*P2[2]-P2[1]])
_,_,Vt=np.linalg.svd(A)
h=Vt[-1]
result=h[:3]/h[3]

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.2:
    np.testing.assert_allclose(result, [1.0, 0.4, 4.0], atol=1e-8)
