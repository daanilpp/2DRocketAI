from objects.engine import Engine
from objects.rocket import Rocket
from physics.physics import velocity, consumption, DT, calcDrag

motorNuevo = Engine(15000, 20)

coheteNuevo = Rocket("Prueba", 4, 1, 600, 400, motorNuevo, 0.5)

totalTime = 0
actualVelocity = 0

while totalTime < 100:
    drag = calcDrag(coheteNuevo, actualVelocity)
    actualVelocity = velocity(coheteNuevo, actualVelocity)
    coheteNuevo.massFuel = consumption(coheteNuevo)
    totalTime = totalTime + DT
    print("Drag: ", drag)
    print("Time: ", totalTime)
    print("Velocity: ", actualVelocity)
    print("Fuel: ", coheteNuevo.massFuel)
