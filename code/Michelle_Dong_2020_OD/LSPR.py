#NAME: Michelle Dong
#DATE: July 4, 2020


import astropy.io
import numpy as np
import matplotlib.pyplot as plt
import math

'''
Convert string hh:mm:ss, hh,mm,ss, decimal degrees
Right Accession, Declination
'''

'''
Right Accession Conversion
hh:mm:ss in string to decimal degrees for RA
RA in decimal degrees to hh, mm, ss
'''
#convert hh:mm:ss in string to decimal degrees for RA
def string_RA_convert_to_decimal_degrees(RA_in_String):
    RA = RA_in_String.split(':')
    hours = float(RA[0])
    minutes = float(RA[1])
    seconds = float(RA[2])

    #Negative angle
    real_minutes = math.copysign(minutes, hours)
    real_seconds = math.copysign(seconds, hours)

    RA_in_decimal_degrees = 15*hours + real_minutes/4 + real_seconds/240

    return  RA_in_decimal_degrees

#convert decimal degrees for RA to hh:mm:ss in String
def decimal_degrees_RA_convert_to_string_hms(RA_in_decimal_degrees):
    hours = RA_in_decimal_degrees // 15
    minutes = math.floor(4 * (RA_in_decimal_degrees % 15))
    seconds = 16 * (RA_in_decimal_degrees * 15 % 4)
    seconds = "{:.2f}".format(seconds)
    list = [hours, minutes, seconds]
    return str(list[0]) + ":" + str(list[1]) + ":" + str(list[2])

'''
Declinationn Conversion
hh:mm:ss in string to decimal degrees for dec
dec in decimal degrees to hh, mm, ss

'''
#convert hh:mm:ss in string to decimal degrees for declination
def string_dec_convert_to_decimal_degrees(dec_in_String):
    dec = dec_in_String.split(':')
    degrees = float(dec[0])
    minutes = float(dec[1])
    seconds = float(dec[2])

    #Negative angle
    real_minutes = math.copysign(minutes, degrees)
    real_seconds = math.copysign(seconds, degrees)

    dec_in_decimal_degrees = degrees + real_minutes/60 + real_seconds/3600

    return dec_in_decimal_degrees

#convert decimal degrees for dec to hh:mm:ss in String
def decimal_degrees_dec_convert_to_string_dms(dec_in_decimal_degrees):
    degrees = math.floor(dec_in_decimal_degrees)
    minutes = math.floor(60 * (dec_in_decimal_degrees - degrees))
    seconds = 3600 * (dec_in_decimal_degrees - degrees - minutes / 60)
    seconds = "{:.2f}".format(seconds)
    return str(degrees) + ":" + str(minutes) + ":" + str(seconds)

def LSPR(file, x, y):
    with open(file, "r") as astro_file:
        xCentroid = []
        yCentroid = []
        RA = []
        dec = []
        for line in astro_file:
            fields = line.split(' ')
            xCentroid.append(float(fields[0]))
            yCentroid.append(float(fields[1]))
            RA.append(string_RA_convert_to_decimal_degrees(fields[2]))
            dec.append(string_dec_convert_to_decimal_degrees(fields[3]))


    'Summation--for individual elements in matrix, preparing for the matrix multiplications'
    #The N stars with known (RA, dec) from an astrometric catalog via DS9 or similar
    N = len(xCentroid)

    #initial condition of summation of x, y, x**2, y**2, x*y
    sum_x = 0
    sum_y = 0
    sum_x_square = 0
    sum_y_square = 0
    sum_x_y = 0

    #initial condition of summation of RA, RA*x, RA*y
    sum_RA = 0
    sum_RA_x = 0
    sum_RA_y = 0

    #initial condition of summation of dec, dec*x, dec*y
    sum_dec = 0
    sum_dec_x = 0
    sum_dec_y = 0

    for i in range(0, N):
        #summation of x, y, x**2, y**2, x*y
        sum_x += xCentroid[i]
        sum_y += yCentroid[i]
        sum_x_square += xCentroid[i] ** 2
        sum_y_square += yCentroid[i] ** 2
        sum_x_y += xCentroid[i] * yCentroid[i]

        #summation of RA, RA*x, RA*y
        sum_RA += RA[i]
        sum_RA_x += RA[i] * xCentroid[i]
        sum_RA_y += RA[i] * yCentroid[i]

        #summation of dec, dec*x, dec*y
        sum_dec += dec[i]
        sum_dec_x += dec[i] * xCentroid[i]
        sum_dec_y += dec[i] * yCentroid[i]

    'Matrix Multiplications'
    #Plug in numbers to the three matrices
    matrix_9_9 = np.array([[N, sum_x, sum_y], [sum_x, sum_x_square, sum_x_y], [sum_y, sum_x_y, sum_y_square]])
    matrix_3_1_RA = np.array([[sum_RA], [sum_RA_x], [sum_RA_y]])
    matrix_3_1_dec = np.array([[sum_dec], [sum_dec_x], [sum_dec_y]])

    #inverse the matrices
    inverse_matrix_9_9 = np.linalg.inv(matrix_9_9)

    '''
    [[b_1], 
    [a_11], 
    [a_12]]
    '''
    matrix_result_RA = np.dot(inverse_matrix_9_9, matrix_3_1_RA)

    '''
    [[b_2], 
    [a_21], 
    [a_22]]
    '''
    matrix_result_dec = np.dot(inverse_matrix_9_9, matrix_3_1_dec)

    #get b1, b2, a11, a12, a21, a22 out of the matrices
    b_1 = matrix_result_RA[0][0]
    b_2 = matrix_result_dec[0][0]
    a_11 = matrix_result_RA[1][0]
    a_12 = matrix_result_RA[2][0]
    a_21 = matrix_result_dec[1][0]
    a_22 = matrix_result_dec[2][0]

    'final result of Right Accession and declination'
    RA_result = b_1 + a_11 * x + a_12 * y
    dec_result = b_2 + a_21 * x + a_22 * y


    'Uncertainty'

    #Calculta sigma_RA_square, Uncertainty for RA

    Chi_RA_square = 0
    for m in range(0, N):
        Chi_RA_square += (RA[m] - b_1 - a_11 * xCentroid[m] - a_12 * yCentroid[m])**2

    sigma_RA_square = (1/(N-3)) * Chi_RA_square
    sigma_RA = np.sqrt(sigma_RA_square)

    #Calculta sigma_dec_square, Uncertainty for dec
    Chi_dec_square = 0
    for n in range(0, N):
        Chi_dec_square += (dec[n] - b_2 - a_21 * xCentroid[n] - a_22 * yCentroid[n]) ** 2

    sigma_dec_square = (1 / (N - 3)) * Chi_dec_square
    sigma_dec = np.sqrt(sigma_dec_square)


    'Preparation for printing, convert RA_result and dec_result in decimal degrees to hh:mm:ss/dd:mm:ss in String'

    RA_print = decimal_degrees_RA_convert_to_string_hms(RA_result)
    dec_print = decimal_degrees_dec_convert_to_string_dms(dec_result)


    'print out the result'

    print("***************")
    print("plate constant")
    print("b1: " + str(b_1) + " deg")
    print("b2: " + str(b_2) + " deg")
    print("a11: " + str(a_11) + " deg/pix")
    print("a12: " + str(a_12) + " deg/pix")
    print("a21: " + str(a_21) + " deg/pix")
    print("a22: " + str(a_22) + " deg/pix")
    print("***************")
    print("uncertainty")
    print("******************************")
    print("RA: {:.2f}".format(3600 * sigma_RA)+ " arcsec")
    print("Dec: {:.2f}".format(3600 * sigma_dec) + " arcsec")
    print("******************************")
    print("astrometry for")
    print("(x, y) = (" + str(x) + ", " + str(y) + ")")
    print("RA = " + str(RA_print))
    print("Dec = " + str(dec_print))


LSPR("LSPRtestinput1.txt", 484.35, 382.62)
print("----------------------------------")
LSPR("LSPRtestinput2.txt", 1403.6, 1585.9)


'''
output:
***************
plate constant
b1: 287.8123489764712 deg
b2: 35.767027637863976 deg
a11: -0.00044024339546711033 deg/pix
a12: -1.3354002717846924e-05 deg/pix
a21: 1.1056625049299385e-05 deg/pix
a22: -0.0003575158360900055 deg/pix
***************
uncertainty
******************************
RA: 0.07 arcsec
Dec: 0.05 arcsec
******************************
astrometry for
(x, y) = (484.35, 382.62)
RA = 19.0:10:30.56
Dec = 35:38:8.12
----------------------------------
***************
plate constant
b1: 151.8340964171914 deg
b2: 54.31192684345001 deg
a11: 0.00029220126230233845 deg/pix
a12: -1.2633394974592704e-05 deg/pix
a21: 6.80765764871083e-06 deg/pix
a22: 0.0001687380957353657 deg/pix
***************
uncertainty
******************************
RA: 2.05 arcsec
Dec: 0.10 arcsec
******************************
astrometry for
(x, y) = (1403.6, 1585.9)
RA = 10.0:8:53.81
Dec = 54:35:20.70
'''
