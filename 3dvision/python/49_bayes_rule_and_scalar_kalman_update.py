import numpy as np

# Change only this parameter and predict the output.
p = 1.0  # Measurement variance

P,x,z=4.,10.,12.
K=P/(P+p)
result=np.array([K,x+K*(z-x),(1-K)*P])

print(result)

# Regression check for the default parameter (change p back first).
if p == 1.0:
    np.testing.assert_allclose(result, [0.8, 11.6, 0.8], atol=1e-8)
