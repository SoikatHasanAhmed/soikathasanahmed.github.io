"""Match the live camera and stereo parameter experiments without OpenCV."""
import numpy as np

def camera(X=.5,Z=4.,C=0.,f=400.,cx=320.,k1=0.):
    p=np.array([X-C,.2,Z])  # World-to-camera translation; aligned axes.
    if Z<=0: raise ValueError('Depth must be positive')
    xy=p[:2]/Z             # Perspective division.
    xy_d=xy*(1+k1*(xy@xy)) # Simplified radial distortion.
    center=np.array([cx,240.])
    ideal=f*xy+center; distorted=f*xy_d+center
    return ideal,distorted,f*.6/Z,-f*p[0]/Z**2

def stereo(Z=4.,B=.2,f=800.,error=0.):
    if Z<=0 or B<=0 or f<=0: raise ValueError('Positive Z, B and focal length required')
    uL=320+f*.5/Z; uR=320+f*(.5-B)/Z
    true_d=uL-uR; measured_d=true_d+error
    estimate=f*B/measured_d if measured_d>0 else None
    return uL,uR,true_d,estimate,f*B/true_d**2

if __name__=='__main__':
    print('Camera: ideal pixel, distorted pixel, width, du/dZ:',camera())
    print('Stereo: uL,uR,disparity,estimated Z, sensitivity:',stereo())
    for Z in [2,4,20]:
        print('True Z',Z,'with +1px disparity error:',stereo(Z=Z,error=1))
    assert np.allclose(camera()[0],[370,260])
    assert np.isclose(stereo()[3],4)
    assert stereo(Z=40,error=-4)[3] is None
