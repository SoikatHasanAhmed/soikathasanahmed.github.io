"""A complete synthetic camera -> stereo -> DLT pipeline. NumPy only."""
import numpy as np
rng = np.random.default_rng(7)
K = np.array([[800.,0,320],[0,800,240],[0,0,1]])
B = .2
P1 = K @ np.eye(3,4)
P2 = K @ np.column_stack([np.eye(3),[-B,0,0]])
X = rng.uniform([-1,-.5,2],[1,.5,10],size=(30,3))

def project(P, points):
    homogeneous = np.column_stack([points,np.ones(len(points))])
    h = (P @ homogeneous.T).T
    assert np.all(h[:,2]>0)
    return h[:,:2]/h[:,2:]

def triangulate(a,b):
    A = np.stack([a[0]*P1[2]-P1[0], a[1]*P1[2]-P1[1],
                  b[0]*P2[2]-P2[0], b[1]*P2[2]-P2[1]])
    _,_,Vt = np.linalg.svd(A)
    return Vt[-1,:3]/Vt[-1,3]

u1,u2=project(P1,X),project(P2,X)
recovered=np.array([triangulate(a,b) for a,b in zip(u1,u2)])
np.testing.assert_allclose(recovered,X,atol=1e-9)
np.testing.assert_allclose(K[0,0]*B/(u1[:,0]-u2[:,0]),X[:,2])
for sigma in [0,.1,.5,1.]:
    noisy1=u1+rng.normal(0,sigma,u1.shape)
    noisy2=u2+rng.normal(0,sigma,u2.shape)
    estimated=np.array([triangulate(a,b) for a,b in zip(noisy1,noisy2)])
    print(f'Noise={sigma:.1f} px, depth RMSE={np.sqrt(np.mean((estimated[:,2]-X[:,2])**2)):.4f} m')
