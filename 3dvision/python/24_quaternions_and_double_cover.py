import numpy as np

# Change only this parameter and predict the output.
p = 90.0  # Angle (degrees)

from scipy.spatial.transform import Rotation
q=Rotation.from_rotvec(np.array([0.,0,np.deg2rad(p)])).as_quat()
result=q

print(result)

# Regression check for the default parameter (change p back first).
if p == 90.0:
    np.testing.assert_allclose(result, [0.0, 0.0, 0.7071067811865476, 0.7071067811865476], atol=1e-8)
