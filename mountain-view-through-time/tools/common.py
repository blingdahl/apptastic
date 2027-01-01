import math
R=6378137
def frame_to_ll(x,y):
    lon=(x+76)/1521*.09-122.125
    m=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2))
    N,S=m(37.445),m(37.352)
    mm=N-(y+63)/1979*(N-S)
    return lon, math.degrees(2*math.atan(math.exp(mm))-math.pi/2)
def merc(x,y):
    lon,la=frame_to_ll(x,y)
    return R*math.radians(lon), R*math.log(math.tan(math.pi/4+math.radians(la)/2))
