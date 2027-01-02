import numpy as np,math,cv2,json
k,x0,y0=np.load('geo.npy')          # osmM pixel = x0+k*lon , y0-k*my
my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
L0=121.4556;T0=my(25.1425);B0=my(24.9705);R0=121.6184
W=round((R0-L0)*k);H=round((T0-B0)*k)
def w(lon,lat):return ((lon-L0)*k,(T0-my(lat))*k)
OX=-(x0+k*L0);OY=T0*k-y0   # world = osmM px + (OX,OY)
