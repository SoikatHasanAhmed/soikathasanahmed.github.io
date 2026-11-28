"""Known 3D points + 2D pixels -> six parameter camera pose via nonlinear least squares."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
rng=np.random.default_rng(12)
X=rng.uniform([-1,-1,3],[1,1,7],size=(30,3))
truth=np.array([.08,-.12,.03,.2,-.1,.3])
f=np.array([800.,800]); c=np.array([320.,240])

def project(params):
    R=Rotation.from_rotvec(params[:3]).as_matrix()
    q=(R@X.T).T+params[3:]
    return f*q[:,:2]/q[:,2:]+c

observed=project(truth)

def residual(params):
    return (project(params)-observed).ravel()

sol=least_squares(residual,np.zeros(6),method='trf')
np.testing.assert_allclose(sol.x,truth,atol=1e-8)
print('Rotation vector and translation:',sol.x)
print('Residual RMS per coordinate:',np.sqrt(np.mean(sol.fun**2)))
# Add noisy observations, inspect estimated pose error and compare robust losses.
