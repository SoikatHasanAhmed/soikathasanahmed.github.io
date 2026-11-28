import numpy as np

# Change only this parameter and predict the output.
p = 0.2  # Perspective coefficient

H=np.array([[1.,0,0],[0,1,0],[p,0,1]])
h=H@np.array([2.,1,1])
result=h[:2]/h[2]

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.2:
    np.testing.assert_allclose(result, [1.4285714285714286, 0.7142857142857143], atol=1e-8)
