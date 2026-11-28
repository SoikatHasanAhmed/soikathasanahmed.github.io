import numpy as np

# Change only this parameter and predict the output.
p = 0.1  # Time step (s)

from scipy.spatial.transform import Rotation
result=Rotation.from_rotvec([0.,0,p]).apply([1.,0,0])

print(result)

# Regression check for the default parameter (change p back first).
if p == 0.1:
    np.testing.assert_allclose(result, [0.9950041652780258, 0.09983341664682815, 0.0], atol=1e-8)
