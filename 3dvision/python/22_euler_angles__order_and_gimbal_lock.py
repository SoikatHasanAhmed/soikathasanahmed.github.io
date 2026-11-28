import numpy as np

# Change only this parameter and predict the output.
p = 30.0  # Pitch (degrees)

from scipy.spatial.transform import Rotation
R=Rotation.from_euler('xyz',[30,p,45],degrees=True).as_matrix()
result=R@np.array([1.,0,0])

print(result)

# Regression check for the default parameter (change p back first).
if p == 30.0:
    np.testing.assert_allclose(result, [0.6123724356957946, 0.6123724356957946, -0.5], atol=1e-8)
