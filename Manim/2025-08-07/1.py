from manim import *

class ThreeDLightSourcePosition(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        sphere1=Sphere().shift((1,1,1))
        sphere1.fill_color="#00ff00"
        sphere1.stroke_color="#00ff00"
        sphere1.stroke_width=0
        cube=Cube()
        sphere = Surface(
            lambda u, v: np.array([
                1.5 * np.cos(u) * np.cos(v),
                1.5 * np.cos(u) * np.sin(v),
                1.5 * np.sin(u)
            ]), v_range=[0, TAU], u_range=[-PI / 2, PI / 2],
            checkerboard_colors=[RED_D, RED_E], resolution=(15, 32)
        )
        self.renderer.camera.light_source.move_to(3*IN) # changes the source of the light
        self.set_camera_orientation(phi=75 * DEGREES, theta=30 * DEGREES)
        self.add(axes, sphere, sphere1)
        self.begin_3dillusion_camera_rotation(rate=2)
        self.wait(PI)
        self.stop_3dillusion_camera_rotation()