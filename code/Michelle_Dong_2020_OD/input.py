import numpy as np
import math
import astropy.io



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

# def file(file_name):
#     with open(file_name, "r") as data:
#         lines = data.read().splitlines()
#         array = np.array(lines)
#         for i in range(len(lines)):
#             fields = lines.split(' ')






        #     data[i] = float(data[i])
        # if i % 6 == 1:
        #     data[i] = string_RA_convert_to_decimal_degrees(data[i])
        # if i % 6 == 2:
        #     data[i] = string_dec_convert_to_decimal_degrees(data[i])
        # if (i % 6 == 3) or (i % 6 == 4) or (i % 6 == 5):
        #     data[i] = float(data[i])



def file(file_name):
    with open(file_name, "r") as data:
        arr = []
        for line in data:
            fields = line.split(" ")
            arr.append(fields)
    array = np.array(arr)
    for i in range(len(array)):
        array[i, 0] = float(array[i, 0])
        array[i, 1] = string_RA_convert_to_decimal_degrees(array[i, 1])
        array[i, 2] = string_dec_convert_to_decimal_degrees(array[i, 2])
        array[i, 3] = float(array[i, 3])
        array[i, 4] = float(array[i, 4])
        array[i, 5] = float(array[i, 5])
    return array






print(file("2020test.txt"))

# def file(file_name):
#     with open(file_name, "r") as data:
#         lines = data.read().splitlines()
#     return lines

