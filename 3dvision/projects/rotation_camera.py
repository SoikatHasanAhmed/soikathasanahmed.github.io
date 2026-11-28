"""From three angles to a rigid 3D rotation and a 2D pinhole image.
Compare the outputs to the physical rotation lab. Column vectors; degrees at
input; R = Rz @ Ry @ Rx. Camera axes x right, y down, z forward.
"""
import numpy as np

def rotation(x_deg, y_deg, z_deg):
    x,y,z=np.deg2rad([x_deg,y_deg,z_deg])
    cx,cy,cz=np.cos([x,y,z]); sx,sy,sz=np.sin([x,y,z])
    # Columns are the rotated basis vectors; rightmost matrix acts first.
    Rx=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
    Ry=np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])
    Rz=np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])
    return Rz@Ry@Rx

def transform(p,R,mode='object'):
    A=R.T if mode=='camera' else R
    pivot=np.array([0.,0.,4.]) if mode=='pivot' else np.zeros(3)
    return A@(p-pivot)+pivot

def project(p):
    if p[2]<=1e-6: return None
    K=np.array([[400.,0,320.],[0,400.,240.],[0,0,1.]])
    h=K@p
    return h[:2]/h[2]

if __name__=='__main__':
    np.set_printoptions(precision=4,suppress=True)
    p=np.array([1.,0.,4.]); R=rotation(0,0,90)
    print('Rotation R:\n',R,'\nR.T @ R:\n',R.T@R,'\ndet:',np.linalg.det(R))
    for mode in ['object','camera','pivot']:
        q=transform(p,R,mode)
        print(mode, '3D before/after:',p,q,'pixel before/after:',project(p),project(q))
    assert np.allclose(R.T@R,np.eye(3)) and np.isclose(np.linalg.det(R),1)
    assert np.allclose(project(transform(p,R,'object')),[320,340])
    assert np.allclose(project(transform(p,R,'camera')),[320,140])
    # Change any angle, e.g. rotation(30,20,10), then compare matrices and pixels.
