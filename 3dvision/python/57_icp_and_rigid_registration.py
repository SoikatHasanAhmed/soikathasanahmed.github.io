import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # True translation x

P=np.array([[0.,0,0],[1,0,0],[0,1,0],[0,0,1]])
Q=P+np.array([p,0,0])
H=(P-P.mean(0)).T@(Q-Q.mean(0))
U,s,Vt=np.linalg.svd(H)
V=Vt.T
R=V@np.diag([1,1,np.linalg.det(V@U.T)])@U.T
result=Q.mean(0)-R@P.mean(0)

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, [1.0, 0.0, 0.0], atol=1e-8)
