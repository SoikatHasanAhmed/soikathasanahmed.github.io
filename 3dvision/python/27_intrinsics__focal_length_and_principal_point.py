import numpy as np

# Change only this parameter and predict the output.
p = 800.0  # Focal length fx (px)

K=np.array([[p,0,320],[0,600,240],[0,0,1]])
result=(K@np.array([.25,.1,1]))[:2]

print(result)

# Regression check for the default parameter (change p back first).
if p == 800.0:
    np.testing.assert_allclose(result, [520.0, 300.0], atol=1e-8)
