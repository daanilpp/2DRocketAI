import objects.rocket

#variables constantes
GRAVITY: float = 9.81
G_CONSTANT: float = 6.674e-11
DT: float = 1/60
AIRDENSITY: float = 1.225

#Physic methods

def totalMass(obj):
    return obj.massEmpty + obj.massFuel

def calcDrag(obj, actualVelocity):
    return (0.5 * AIRDENSITY * (actualVelocity * abs(actualVelocity)) * obj.cd * obj.width)

def calcForce(obj, totalBurn):
    mass = totalMass(obj)
    thrust = obj.engine.thrust * totalBurn
    return ((mass * GRAVITY) - thrust) # N

def velocity(obj, oldVelocity):
    consumptionPerFrame = obj.engine.fuelConsumption * DT

    if consumptionPerFrame == 0:
        totalBurn = 0.0
    elif obj.massFuel >= consumptionPerFrame:
        totalBurn = 1.0
    else:
        totalBurn = obj.massFuel / consumptionPerFrame

    dragForce = calcDrag(obj, oldVelocity)
    acceleration = ((calcForce(obj, totalBurn) - dragForce)/totalMass(obj))
    return (oldVelocity + acceleration * DT) # m/s

def consumption(obj):
    #Per frame
    consumptionPerFrame = obj.engine.fuelConsumption / DT

    if obj.massFuel >= consumptionPerFrame:
        return obj.massFuel - consumptionPerFrame
    else:  
        return 0