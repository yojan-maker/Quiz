import pybullet as p
import pybullet_data
import time
import math

RENDER = True  # True = muestra ventana gráfica

def main():
    physicsClient = p.connect(p.GUI if RENDER else p.DIRECT)
    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.8)

    p.loadURDF("plane.urdf")

    track_length = 0.5
    track_width = 1.0
    track_thickness = 0.1
    color = [0.1, 0.1, 0.1, 1]

    track_shape = p.createCollisionShape(p.GEOM_BOX,
                                         halfExtents=[track_length/2, track_width/2, track_thickness/2])
    track_visual = p.createVisualShape(p.GEOM_BOX,
                                       halfExtents=[track_length/2, track_width/2, track_thickness/2],
                                       rgbaColor=color)

    radius = 6
    segments = 120

    for i in range(segments):
        angle = (2 * math.pi / segments) * i
        x = math.cos(angle) * radius
        y = math.sin(angle) * radius
        orientation = p.getQuaternionFromEuler([0, 0, angle])
        p.createMultiBody(baseMass=0,
                          baseCollisionShapeIndex=track_shape,
                          baseVisualShapeIndex=track_visual,
                          basePosition=[x, y, 0],
                          baseOrientation=orientation)

    car = p.loadURDF("r2d2.urdf", [radius, 0, 0.2])

    for _ in range(240):
        p.stepSimulation()
        time.sleep(1/240)

    print("Mostrando pista circular...")
    time.sleep(15)

    p.disconnect()

if __name__ == "__main__":
    main()
