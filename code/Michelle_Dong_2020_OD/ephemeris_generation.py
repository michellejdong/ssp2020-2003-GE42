import numpy as np
import math
from Michelle_Dong_2020_OD.odlib import *

'''
Get orbital elements:
semi_major_axis_a, \
eccentricity_e, \
inclination_angle_i, \
longitude_of_ascending_node_omega, \
true_anomaly_nu, \
argument_of_perihelion_w, \
mean_anomaly_M, \
perihelion_julian_date
'''


# use Newton's method to estimate the eccentric anomaly from the mean anomaly
# define f(x) = M - (x - e*sin(x))
def findE(mean_anomaly_M, eccentricity_e):
    Eccentric_anomaly_guess = mean_anomaly_M
    mean_anomaly_M_guess = Eccentric_anomaly_guess - eccentricity_e * np.sin(eccentricity_e)
    # iterate until mean anomaly estimate is very close to the actual mean anomaly
    while abs(mean_anomaly_M - mean_anomaly_M_guess) > 1e-4:
        # E_n+1 = E_n - f(E_n)/f'(E_n)
        Eccentric_anomaly_guess = \
            Eccentric_anomaly_guess - \
            (mean_anomaly_M - (Eccentric_anomaly_guess - eccentricity_e * np.sin(Eccentric_anomaly_guess))) \
            / (eccentricity_e * np.cos(Eccentric_anomaly_guess) - 1)
        mean_anomaly_M_guess = Eccentric_anomaly_guess - eccentricity_e * np.sin(Eccentric_anomaly_guess)
    return Eccentric_anomaly_guess


def ephemeris_generation(r2_vector, r2dot_vector, sun_earth_vector, t, t2):
    semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
    eccentricity_e = eccentricity(r2_vector, r2dot_vector)
    inclination_angle_i = inclination_angle(r2_vector, r2dot_vector)
    longitude_of_ascending_node_omega = longitude_of_ascending_node(r2_vector, r2dot_vector)
    true_anomaly_nu = true_anomaly(r2_vector, r2dot_vector)
    argument_of_perihelion_w = argument_of_perihelion(r2_vector, r2dot_vector)
    mean_anomaly_M = mean_anomaly(r2_vector, r2dot_vector)
    perihelion_julian_date_T = perihelion_julian_date(r2_vector, r2dot_vector, t)
    new_mean_anomaly_M_new = new_mean_anomaly(r2_vector, r2dot_vector, t, t2)
    mean_motion_n = mean_motion(r2_vector, r2dot_vector)

    argument_of_perihelion_w = np.radians(argument_of_perihelion_w)
    inclination_angle_i = np.radians(inclination_angle_i)
    true_anomaly_nu = np.radians(true_anomaly_nu)
    longitude_of_ascending_node_omega = np.radians(longitude_of_ascending_node_omega)
    mean_anomaly_M = np.radians(mean_anomaly_M)
    new_mean_anomaly_M_new = np.radians(new_mean_anomaly_M_new)

    Eccentric_anomaly = findE(mean_anomaly_M, eccentricity_e)
    print(Eccentric_anomaly)

    x = semi_major_axis_a * np.cos(Eccentric_anomaly) - semi_major_axis_a * eccentricity_e
    y = semi_major_axis_a * np.sqrt(1 - eccentricity_e ** 2) * np.sin(Eccentric_anomaly)
    z = 0

    print(x, y, z)

    matrix_1_neg_omega_z = np.array(
        [[np.cos(longitude_of_ascending_node_omega), -np.sin(longitude_of_ascending_node_omega), 0],
         [np.sin(longitude_of_ascending_node_omega), np.cos(longitude_of_ascending_node_omega), 0],
         [0, 0, 1]])

    matrix_2_neg_i_x = np.array(
        [[1, 0, 0],
         [0, np.cos(inclination_angle_i), -np.sin(inclination_angle_i)],
         [0, np.sin(inclination_angle_i), np.cos(inclination_angle_i)]])

    matrix_3_neg_w_z = np.array(
        [[np.cos(argument_of_perihelion_w), -np.sin(argument_of_perihelion_w), 0],
         [np.sin(argument_of_perihelion_w), np.cos(argument_of_perihelion_w), 0],
         [0, 0, 1]])

    matrix_4_unit_vector = np.array(
        [[x],
         [y],
         [z]])

    obliquity = 23.4366  # in degrees
    obliquity = np.radians(obliquity)
    matrix_xyz1_elliptic_coordinates = \
        np.dot(np.dot(np.dot(matrix_1_neg_omega_z, matrix_2_neg_i_x), matrix_3_neg_w_z), matrix_4_unit_vector)

    matrix_elliptic_to_equatorial = np.array(
        [[1, 0, 0],
         [0, np.cos(obliquity), -np.sin(obliquity)],
         [0, np.sin(obliquity), np.cos(obliquity)]])

    r_sun_asteroid_matrix_xyz2_equatorial_coordinates = np.dot(matrix_elliptic_to_equatorial,
                                                               matrix_xyz1_elliptic_coordinates)

    rho_earth_asteroid = r_sun_asteroid_matrix_xyz2_equatorial_coordinates + sun_earth_vector
    print("rho_earth_asteroid: ", "\n", rho_earth_asteroid)
    print("-----")
    print("From JPL: ", "\n",
          "X =-4.279442245158036E-02", "\n",
          "Y =-5.552611080730877E-01", "\n",
          "Z = 3.463407665762245E-01", "\n")

    print("I get: ")
    rho_earth_asteroid = np.array([rho_earth_asteroid[0][0], rho_earth_asteroid[1][1], rho_earth_asteroid[2][2]])
    print("rho_earth_asteroid", rho_earth_asteroid)
    print("------")

    rho_norm_earth_asteroid = np.linalg.norm(rho_earth_asteroid)
    print("rho_norm_earth_asteroid", rho_norm_earth_asteroid)
    print("------")

    rho_hat_earth_asteroid = rho_earth_asteroid / rho_norm_earth_asteroid
    print("rho_hat_earth_asteroid: ", rho_hat_earth_asteroid)
    print("------")

    rho_hat_earth_asteroid_x = rho_hat_earth_asteroid[0]
    rho_hat_earth_asteroid_y = rho_hat_earth_asteroid[1]
    rho_hat_earth_asteroid_z = rho_hat_earth_asteroid[2]

    dec = np.arcsin(rho_hat_earth_asteroid_z)

    sine_RA = rho_hat_earth_asteroid_y / np.cos(dec)
    cosine_RA = rho_hat_earth_asteroid_x / np.cos(dec)

    RA = find_quadrant(sine_RA, cosine_RA)

    print(RA, dec)

    return RA, dec

# # convert decimal degrees for RA to hh:mm:ss in String
# def decimal_degrees_RA_convert_to_string_hms(RA_in_decimal_degrees):
#     hours = math.floor(RA_in_decimal_degrees/15)
#     minutes = math.floor(4 * (RA_in_decimal_degrees % 15))
#     seconds = 16 * (RA_in_decimal_degrees * 15 % 4)
#     list = [hours, minutes, seconds]
#     return str(list[0]) + ":" + str(list[1]) + ":" + str(list[2])
#
#
# # convert decimal degrees for dec to hh:mm:ss in String
# def decimal_degrees_dec_convert_to_string_dms(dec_in_decimal_degrees):
#     degrees = math.floor(dec_in_decimal_degrees)
#     minutes = math.floor(60 * (dec_in_decimal_degrees - degrees))
#     seconds = 3600 * (dec_in_decimal_degrees - degrees - minutes / 60)
#     seconds = "{:.2f}".format(seconds)
#     return str(degrees) + ":" + str(minutes) + ":" + str(seconds)


# RA = np.degrees(RA)
# dec = np.degrees(dec)

# print(RA, dec)
#
#
# RA_print = decimal_degrees_RA_convert_to_string_hms(RA)
# dec_print = decimal_degrees_dec_convert_to_string_dms(dec)
# print("My answer: ", "RA: ", RA_print," Dec: ", dec_print)
# print("From JPL: ", "RA: ", "17:42:21.11", "Dec: ", "+31:52:24.2")

# 17 42 21.11 +31 52 24.2
