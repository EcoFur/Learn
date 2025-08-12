from manim import *
G=6.674e-11
class SelestialBody:
    Vector3: np.array
    def __init__(
            self,
            name: str = "Undefine",
            center: np.array =[0.0,0.0,0.0],
            weight: float = 10**30,
            radius: float = 7*10**8,
            speed: np.array = [0.0,0.0,0.0]):
        self.name=name
        self.position=center
        self.weight=weight
        self.radius=radius
        self.speed=speed
def updateStatu(seleSum,frameTime):
    t=frameTime
    for i in seleSum:
        F=np.array([0.0,0.0,0.0])
        for j in seleSum:
            if(i is j):
                continue
            diff=j.position-i.position
            norm = np.linalg.norm(diff)
            F_SUM=G*i.weight*j.weight/norm**2
            F1=diff*(F_SUM/norm)
            F+=F1
        #     print(f"{j.name} to {i.name} forced {F_SUM} N ({F1})")
        # print(f"and {i.name} be forced {F} N in sum.")
        i.speed+=F/i.weight*t
        i.position+=i.speed*t

earth=SelestialBody(name="Earth",weight=5.9722e+24, center=np.array([1.516e11,0,0]),speed=np.array([0.0,10000.0,27530.06]))
sun=SelestialBody(name="Sun",weight=1.9885e30)
unk=SelestialBody(name="x Planet",weight=1*10**25,center=np.array([-1.471e10,0,5e11]))

seleSum=[earth,sun,unk]
# for i in range(40000):
#     updateStatu(seleSum,24*6*6)
#     if i%36500==0:
#         print("day",i," pos",earth.position," speed",np.linalg.norm(earth.speed),earth.speed)

class Try(ThreeDScene):
    def construct(self):
        sphereE=Sphere(radius=0.2)
        sphereS=Sphere(radius=0.7)
        sphereX=Sphere(radius=0.1)
        self.add(sphereE,sphereS,sphereX)
        for i in range(300):
            for i in range(200):
                updateStatu(seleSum,24*6*6)
            sphereE.move_to(earth.position*3e-11)
            sphereS.move_to(sun.position*3e-11)
            sphereX.move_to(unk.position*3e-11)
            self.wait(1/60)