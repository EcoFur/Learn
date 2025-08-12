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
unk=SelestialBody(name="x Planet",weight=1e25,center=np.array([-1.471e10,0,5e11]))

sc = 0.55

sun1=SelestialBody(name="Sun1", center=np.array([0.0,8.0e11,0.0]),speed=np.array([6.2e5,0.0,0.0])*sc,weight=2e33)
sun2=SelestialBody(name="Sun2", center=np.array([-4e11*(3**0.5),-4.0e11,0.0]),speed=np.array([(-6.2e5)*0.5,6.2e5*(3**0.5)*0.5,0.0])*sc,weight=2e33)
sun3=SelestialBody(name="Sun3", center=np.array([4e11*(3**0.5),-4.0e11,0.0]),speed=np.array([(-6.2e5)*0.5,-6.2e5*(3**0.5)*0.5,0.0])*sc,weight=2e33)

seleSum=[sun1,sun2,sun3]

# for i in range(30):
#                 updateStatu(seleSum,24*60*60)
class Try(ThreeDScene):
    def construct(self):
        m="m"
        sphereE=Sphere(radius=0.2)
        sphereS=Sphere(radius=0.2)
        sphereX=Sphere(radius=0.2)
        self.add(sphereE,sphereS,sphereX)
        for i in range(60):
            for i in range(10):
                updateStatu(seleSum,24*60*60)
            sphereE.move_to(sun1.position*2e-12)
            sphereS.move_to(sun2.position*2e-12)
            sphereX.move_to(sun3.position*2e-12)
            self.wait(1/15)
            m+=str(sun1.position)
            m+="\n"
        print(m)