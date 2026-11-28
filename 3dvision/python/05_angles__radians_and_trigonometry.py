import numpy as np

# Change only this parameter and predict the output.
p = 30.0  # Angle (degrees)

theta=np.deg2rad(p)
result=2*np.array([np.cos(theta),np.sin(theta)])

print(result)

# Regression check for the default parameter (change p back first).
if p == 30.0:
    np.testing.assert_allclose(result, [1.7320508075688772, 1.0], atol=1e-8)
