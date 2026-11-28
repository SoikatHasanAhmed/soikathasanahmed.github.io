import numpy as np

# Change only this parameter and predict the output.
p = 2.0  # X scale

S=np.array([[1.,1],[0,1]])
D=np.diag([p,1])
v=np.ones(2)
result=np.array([(D@S@v)[0],(S@D@v)[0]])

print(result)

# Regression check for the default parameter (change p back first).
if p == 2.0:
    np.testing.assert_allclose(result, [4.0, 3.0], atol=1e-8)
