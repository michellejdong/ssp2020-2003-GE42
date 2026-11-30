#SSP 2020 Orbit Visualizations
#Anshul Guha


#Importing Required Packages
from vpython import vector, sphere, curve, rate, color, label
from math import radians, sin, cos, sqrt, pi
from numpy import *
from time import sleep


sqrtmu = 0.01720209895
mu = sqrtmu**2

a_Mars = 1.52366231
e_Mars = 0.09341233
meanLongitude_Mars = 355.45332
Oprime_Mars = radians(49.57854)
iprime_Mars = radians(1.85061)
wprime_Mars = radians(336.04084)
M_Mars = radians(meanLongitude_Mars - Oprime_Mars - wprime_Mars)
period_Mars = sqrt(4*pi**2*a_Mars**3/mu)
color_Mars = color.red
size_Mars = 20
label_Mars = "Mars"
orbitalElements_Mars = [a_Mars, e_Mars, Oprime_Mars, iprime_Mars, wprime_Mars, M_Mars, period_Mars, color_Mars, size_Mars, label_Mars]

a_Earth = 1.00000011
e_Earth = 0.01671022	
meanLongitude_Earth = 100.46435
Oprime_Earth = radians(-11.26064)
iprime_Earth = radians(0.00005)
wprime_Earth = radians(102.94719)
M_Earth = radians(meanLongitude_Earth - Oprime_Earth - wprime_Earth)
period_Earth = sqrt(4*pi**2*a_Earth**3/mu)
color_Earth = color.blue
size_Earth = 15
label_Earth = "Earth"
orbitalElements_Earth = [a_Earth, e_Earth, Oprime_Earth, iprime_Earth, wprime_Earth, M_Earth, period_Earth, color_Earth, size_Earth, label_Earth]


#2003 GE42 DONE
a_Ast1 = 2.614 #Semimajor Axis
e_Ast1 = 0.3719 #Eccentricity
Oprime_Ast1 = radians(165.65) #Longitude of Ascending Node
iprime_Ast1 = radians(27.74) #Inclination
wprime_Ast1 = radians(101.7) #Argument of Perihelion
M_Ast1 = radians(11.37) #Mean Anomaly
period_Ast1 = sqrt(4*pi**2*a_Ast1**3/mu) 
color_Ast1 = color.orange
size_Ast1 = 25
label_GE42 = "2003 GE42"
orbitalElements_Ast1 = [a_Ast1, e_Ast1, Oprime_Ast1, iprime_Ast1, wprime_Ast1, M_Ast1, period_Ast1, color_Ast1, size_Ast1, label_GE42]

#1994 LY DONE
a_Ast2 = 1.9110415436767274 #Semimajor Axis
e_Ast2 = 0.44822610440308464 #Eccentricity
Oprime_Ast2 = radians(141.01598121982192) #Longitude of Ascending Node
iprime_Ast2 = radians(17.881875967463664) #Inclination
wprime_Ast2 = radians(202.9219361100299) #Argument of Perihelion
M_Ast2 = radians(334.6407403496707) #Mean Anomaly
period_Ast2 = sqrt(4*pi**2*a_Ast2**3/mu) 
color_Ast2 = color.purple
size_Ast2 = 25
label_LY = "1994 LY"
orbitalElements_Ast2 = [a_Ast2, e_Ast2, Oprime_Ast2, iprime_Ast2, wprime_Ast2, M_Ast2, period_Ast2, color_Ast2, size_Ast2, label_LY]

#1988 DZ4
a_Ast3 = 1.906418 #Semimajor Axis
e_Ast3 = 0.130449 #Eccentricity
Oprime_Ast3 = radians(176.196447) #Longitude of Ascending Node
iprime_Ast3 = radians(19.193936) #Inclination
wprime_Ast3 = radians(104.466679) #Argument of Perihelion
M_Ast3 = radians(5.366423292627468E+00) #Mean Anomaly
period_Ast3 = sqrt(4*pi**2*a_Ast3**3/mu) 
color_Ast3 = color.cyan
size_Ast3 = 25
label_DZ = "1998 DZ"
orbitalElements_Ast3 = [a_Ast3, e_Ast3, Oprime_Ast3, iprime_Ast3, wprime_Ast3, M_Ast3, period_Ast3, color_Ast3, size_Ast3, label_DZ]

#2011 JT9 DONE
a_Ast4 = 2.7210 #Semimajor Axis
e_Ast4 = 0.52486 #Eccentricity
Oprime_Ast4 = radians(118.910) #Longitude of Ascending Node
iprime_Ast4 = radians(19.116) #Inclination
wprime_Ast4 = radians(185.3736) #Argument of Perihelion
M_Ast4 = radians(352.53352) #Mean Anomaly
period_Ast4 = sqrt(4*pi**2*a_Ast4**3/mu) 
color_Ast4 = color.white
size_Ast4 = 25
label_JT9 = "2011 JT9"
orbitalElements_Ast4 = [a_Ast4, e_Ast4, Oprime_Ast4, iprime_Ast4, wprime_Ast4, M_Ast4, period_Ast4, color_Ast4, size_Ast4, label_JT9]

#2011 XZ1 DONE
a_Ast5 = 2.843005666245164 #Semimajor Axis
e_Ast5 = 0.5861790021068112 #Eccentricity
Oprime_Ast5 = radians(274.80408799409264) #Longitude of Ascending Node
iprime_Ast5 = radians(7.8197139572357015) #Inclination
wprime_Ast5 = radians(359.4784187686132) #Argument of Perihelion
M_Ast5 = radians(11.37) #Mean Anomaly
period_Ast5 = sqrt(4*pi**2*a_Ast5**3/mu) 
color_Ast5 = color.yellow
size_Ast5 = 25
label_XZ1 = "2011 XZ1"
orbitalElements_Ast5 = [a_Ast5, e_Ast5, Oprime_Ast5, iprime_Ast5, wprime_Ast5, M_Ast5, period_Ast5, color_Ast5, size_Ast5, label_XZ1]

#1985 DO2 DONE
a_Ast6 = 1.96147 #Semimajor Axis
e_Ast6 = 0.36237 #Eccentricity
Oprime_Ast6 = radians(165.79242) #Longitude of Ascending Node
iprime_Ast6 = radians(24.71169) #Inclination
wprime_Ast6 = radians(159.29594) #Argument of Perihelion
M_Ast6 = radians(11.32263) #Mean Anomaly
period_Ast6 = sqrt(4*pi**2*a_Ast6**3/mu) 
color_Ast6 = color.green
size_Ast6 = 25
label_DO2 = "1985 DO2"
orbitalElements_Ast6 = [a_Ast6, e_Ast6, Oprime_Ast6, iprime_Ast6, wprime_Ast6, M_Ast6, period_Ast6, color_Ast6, size_Ast6, label_DO2]



# Asteroid Rotation Matrices
def RotationMatrix(Oprime, iprime, wprime):
    oPrimeMatrix = array([[cos(Oprime), -sin(Oprime), 0],
                        [sin(Oprime), cos(Oprime), 0],
                        [0,0,1]])
    iPrimeMatrix = array([[1, 0, 0],
                        [0, cos(iprime), -sin(iprime)],
                        [0, sin(iprime), cos(iprime)]])
    wPrimeMatrix = array([[cos(wprime), -sin(wprime), 0],
                        [sin(wprime), cos(wprime), 0],
                        [0,0,1]])
    return oPrimeMatrix, iPrimeMatrix, wPrimeMatrix


# Returns E given a value of M that changes over time
def solvekep(vM, e):
    Eguess = vM
    Mguess = Eguess - e*sin(Eguess)
    Mtrue = vM

    # While Mguess and Mtrue are sufficiently far apart, run this code
    while abs(Mguess - Mtrue) > 1e-004:

        # Generating the new guess for E
        Eguess = Eguess - (Mtrue - (Eguess - e*sin(Eguess))) / (e*cos(Eguess) - 1)
        # Updating the value of Mguess
        Mguess = Eguess - e*sin(Eguess)

    return Eguess


# r vector in ecliptic coordniates
def NewPosition(position, oPrimeMatrix, iPrimeMatrix, wPrimeMatrix):
    return dot(dot(dot(oPrimeMatrix, iPrimeMatrix), wPrimeMatrix), position)

def renderObjects(allOrbitalElements):
    time = 0
    # Cartesian Coordinates of Initial Position Vector of Asteroid
    Etrue = []
    initPosition = []
    celestialObjects = []
    oPrimeMatrixList = []
    iPrimeMatrixList = []
    wPrimeMatrixList = []
    L = []

    for orbitalElement in allOrbitalElements:
        currentEtrue = solvekep(orbitalElement[5], orbitalElement[1])
        Etrue.append(currentEtrue)
        currentInitPosition = array([[orbitalElement[0]*cos(currentEtrue)-orbitalElement[0]*orbitalElement[1]], [orbitalElement[0]*sqrt(1-orbitalElement[1]**2)*sin(currentEtrue)], [0]]) 
        initPosition.append(currentInitPosition)
        
        # Rendering initial position of asteroid
        oPrimeMatrix, iPrimeMatrix, wPrimeMatrix = RotationMatrix(orbitalElement[2], orbitalElement[3], orbitalElement[4])
        oPrimeMatrixList.append(oPrimeMatrix)
        iPrimeMatrixList.append(iPrimeMatrix)
        wPrimeMatrixList.append(wPrimeMatrix)

        celestialObject = sphere(pos=vector(NewPosition(currentInitPosition, oPrimeMatrix, iPrimeMatrix, wPrimeMatrix)[0], 
                                                NewPosition(currentInitPosition, oPrimeMatrix, iPrimeMatrix, wPrimeMatrix)[1], 
                                                NewPosition(currentInitPosition, oPrimeMatrix, iPrimeMatrix, wPrimeMatrix)[2])*150, 
                                                radius=(orbitalElement[8]), color=orbitalElement[7],  make_trail=True, trail_type='points',
                                                interval=10)
        
        
                
        celestialObjects.append(celestialObject)
        

    while True:
        sleep(0.00001)
        for index in range(0, len(allOrbitalElements)):
            orbitalElementArray = allOrbitalElements[index]
            a = orbitalElementArray[0]
            e = orbitalElementArray[1]
            M = orbitalElementArray[5]
            period = orbitalElementArray[6]

            nextPosition = array([[a*cos(Etrue[index])-a*e], [a*sqrt(1-e**2)*sin(Etrue[index])], [0]])
            
            Mtrue = 0
            Mtrue = 2*pi/period*(time) + M
            Etrue[index] = solvekep(Mtrue, e)
            celestialObjects[index].pos = vector(NewPosition(nextPosition, oPrimeMatrixList[index], iPrimeMatrixList[index], wPrimeMatrixList[index])[0], 
                                                 NewPosition(nextPosition, oPrimeMatrixList[index], iPrimeMatrixList[index], wPrimeMatrixList[index] )[1], 
                                                 NewPosition(nextPosition, oPrimeMatrixList[index], iPrimeMatrixList[index], wPrimeMatrixList[index])[2])*150
        time = time + 1



# Rendering Sun
sun = sphere(pos=vector(0,0,0), radius=(35), color=color.yellow)

sun_sp = sphere(pos=vector(1000,600,0), radius=(10), color=color.yellow)
L = label(pos=sun_sp.pos,
                    text="Sun", xoffset=-20,
                    yoffset=0, space=10,
                    height=10,
                    font='sans')
sleep(5)

allOrbitalElements = []
allOrbitalElements.append(orbitalElements_Mars)
allOrbitalElements.append(orbitalElements_Earth)
allOrbitalElements.append(orbitalElements_Ast1)
allOrbitalElements.append(orbitalElements_Ast2)
allOrbitalElements.append(orbitalElements_Ast3)
allOrbitalElements.append(orbitalElements_Ast4)
allOrbitalElements.append(orbitalElements_Ast5)
allOrbitalElements.append(orbitalElements_Ast6)

#Render Labels
y = 500
for i in allOrbitalElements:
    label_sp = sphere(pos=vector(1000,y,0), radius=(10), color=i[7])
    L = label(pos=label_sp.pos,
                    text=i[9], xoffset=-20,
                    yoffset=0, space=10,
                    height=10,
                    font='sans')
    y = y - 100

#Render Celestial Objects

renderObjects(allOrbitalElements)

