import numpy as np
import math
import ephem
from Michelle_Dong_2020_OD.odlib import *
from Michelle_Dong_2020_OD.ephemeris_generation import *

k = 0.01720209895
mu = 1.000000
c = 173.1446  # in AU per day

delta = 1e-4

'Convert Right Ascension and Declination in hh:mm:ss string to decimal degrees float'


# convert hh:mm:ss in string to decimal degrees for RA
def string_RA_convert_to_decimal_degrees(RA_in_String):
    RA = RA_in_String.split(':')
    hours = float(RA[0])
    minutes = float(RA[1])
    seconds = float(RA[2])

    # Negative angle
    real_minutes = math.copysign(minutes, hours)
    real_seconds = math.copysign(seconds, hours)

    RA_in_decimal_degrees = 15 * hours + real_minutes / 4 + real_seconds / 240

    return RA_in_decimal_degrees


# convert hh:mm:ss in string to decimal degrees for declination
def string_dec_convert_to_decimal_degrees(dec_in_String):
    dec = dec_in_String.split(':')
    degrees = float(dec[0])
    minutes = float(dec[1])
    seconds = float(dec[2])

    # Negative angle
    real_minutes = math.copysign(minutes, degrees)
    real_seconds = math.copysign(seconds, degrees)

    dec_in_decimal_degrees = degrees + real_minutes / 60 + real_seconds / 3600

    return dec_in_decimal_degrees


'eq.(1) on OD packet, convert RA and dec to vector rhohat'


def RA_dec_to_rhohat(RA_rad, dec_rad):
    rhohat_x = np.cos(RA_rad) * np.cos(dec_rad)
    rhohat_y = np.sin(RA_rad) * np.cos(dec_rad)
    rhohat_z = np.sin(dec_rad)
    rhohat = np.array([rhohat_x, rhohat_y, rhohat_z])
    return rhohat


'''
Scalar Equation of Lagrange
'''


def SEL(taus, Sun2, rhohat2, Ds):
    mu = 1
    Sun2_norm = np.linalg.norm(Sun2)

    tau1 = taus[0]
    tau3 = taus[1]
    tau = taus[2]

    D0 = Ds[0]
    D21 = Ds[1]
    D22 = Ds[2]
    D23 = Ds[3]

    A1 = tau3 / tau
    B1 = A1 / 6 * (tau ** 2 - tau3 ** 2)
    A3 = -tau1 / tau
    B3 = A3 / 6 * (tau ** 2 - tau1 ** 2)

    A = (A1 * D21 - D22 + A3 * D23) / (-D0)
    B = (B1 * D21 + B3 * D23) / (-D0)

    E = -2 * (np.dot(rhohat2, Sun2))
    F = Sun2_norm ** 2

    a = -(A ** 2 + A * E + F)
    b = - mu * (2 * A * B + B * E)
    c = -mu ** 2 * B ** 2

    root = np.polynomial.polynomial.polyroots([c, 0, 0, b, 0, 0, a, 0, 1])

    # eliminate the imaginary solutions / real negative solutions of root of magnitude of r2
    root_list = []
    for i in range(len(root)):
        if root[i] > 0:
            if root[i].real:
                root_list.append(float(root[i]))

    rhos_result = []
    for i in range(len(root_list)):
        rhos = A + mu * B / root_list[i] ** 3
        rhos_result.append(float(rhos))

    return root_list, rhos_result



def f_g_series(tau, r2_vector, r2dot_vector):
    r2_norm = np.linalg.norm(r2_vector)
    u = mu / (r2_norm ** 3)
    z = np.dot(r2_vector, r2dot_vector) / (r2_norm ** 2)
    q = np.dot(r2dot_vector, r2dot_vector) / (r2_norm ** 2) - u

    f = 1 \
        - u * tau ** 2 / 2 \
        + (u * z * tau ** 3) / 2 \
        + (3 * u * q - 15 * u * z ** 2 + u ** 2) * (tau ** 4) / 24

    g = tau \
        - (u * tau ** 3) / 6 \
        + (u * z * tau ** 4) / 4

    return f, g


def f_g_series_iteration(tau1, tau3, t1, t2, t3,
                         r2_vector, r2dot_vector,
                         rho1_norm, rho2_norm, rho3_norm,
                         rho2_norm_initial):
    n = 1
    while abs(rho2_norm - rho2_norm_initial) > 1e-12:
        print("")
        print("iteration number: ", n)
        n = n + 1

        f1, g1 = f_g_series(tau1, r2_vector, r2dot_vector)
        f3, g3 = f_g_series(tau3, r2_vector, r2dot_vector)
        print("f1 = ", f1, "  g1 = ", g1, "  f3 = ", f3, "  g3 = ", g3)

        c1 = g3 / (f1 * g3 - g1 * f3)
        c2 = -1
        c3 = -g1 / (f1 * g3 - g1 * f3)
        print("c1 = ", c1, "  c3 = ", c3)

        d1 = -f3 / (f1 * g3 - f3 * g1)
        d3 = f1 / (f1 * g3 - f3 * g1)
        print("d1 = ", d1, "  d3 = ", d3)

        new_rho1_norm = (c1 * D11 + c2 * D12 + c3 * D13) / (c1 * D0)
        new_rho2_norm = (c1 * D21 + c2 * D22 + c3 * D23) / (c2 * D0)
        new_rho3_norm = (c1 * D31 + c2 * D32 + c3 * D33) / (c3 * D0)
        print("rho1_norm", new_rho1_norm, "  rho2_norm", new_rho2_norm, "  rho3_norm", new_rho3_norm)
        print("change in rho2", new_rho2_norm - rho2_norm)

        new_r1_vector = rhohat1 * new_rho1_norm - sun_earth_1
        new_r2_vector = rhohat2 * new_rho2_norm - sun_earth_2
        new_r3_vector = rhohat3 * new_rho3_norm - sun_earth_3

        print("r2_vector", new_r2_vector)

        new_r2dot_vector = d1 * new_r1_vector + d3 * new_r3_vector

        print("r2dot_vector", new_r2dot_vector)

        t1 = original_t1 - rho1_norm / c
        t2 = original_t2 - rho2_norm / c
        t3 = original_t3 - rho3_norm / c
        light_travel_time = rho2_norm / c * 86400
        tau1 = (t1 - t2) * k
        tau3 = (t3 - t2) * k
        print("light_travel_time", light_travel_time)

        rho2_norm_initial = rho2_norm
        rho2_norm = new_rho2_norm
        rho1_norm = new_rho1_norm
        rho3_norm = new_rho3_norm

        r2_vector = new_r2_vector
        r2dot_vector = new_r2dot_vector

    return r2_vector, r2dot_vector, rho2_norm

# def partial_derivatives_RA_dec(r2_vector, r2dot_vector, t, t2):



def file(file_name):
    # read the txt file and append to an array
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

    # choose three observations out of multiple observations
    # because the indices start at zero for the first observation, the number should be -1
    # a = int(input("Input the number of the first observation data:")) - 1
    # b = int(input("Input the number of the second observation data:")) - 1
    # c = int(input("Input the number of the third observation data:")) - 1

    # test value
    # similar to content above, use it to test when writing the file for convenience

    a = 1 - 1
    b = 2 - 1
    c = 4 - 1

    print("")
    print("initial Right Ascension and Declination")

    global original_t1, original_t2, original_t3
    original_t1 = float(array[a, 0])
    original_t2 = float(array[b, 0])
    original_t3 = float(array[c, 0])
    RA1_deg = float(array[a, 1])
    RA2_deg = float(array[b, 1])
    RA3_deg = float(array[c, 1])
    dec1_deg = float(array[a, 2])
    dec2_deg = float(array[b, 2])
    dec3_deg = float(array[c, 2])
    print("initial Right Ascension and Declination in Decimal Degrees")
    print("RA1_deg", RA1_deg, "RA2_deg", RA2_deg, "RA3_deg", RA3_deg)
    print("dec1_deg", dec1_deg, "dec2_deg", dec2_deg, "dec3_deg", dec3_deg)

    global sun_earth_1, sun_earth_2, sun_earth_3, sun_earth_vector
    sun_earth_1 = np.array([float(array[a, 3]), float(array[a, 4]), float(array[a, 5])])
    sun_earth_2 = np.array([float(array[b, 3]), float(array[b, 4]), float(array[b, 5])])
    sun_earth_3 = np.array([float(array[c, 3]), float(array[c, 4]), float(array[c, 5])])
    sun_earth_vector = np.array([sun_earth_1, sun_earth_2, sun_earth_3])

    RA1_rad = np.radians(RA1_deg)
    RA2_rad = np.radians(RA2_deg)
    RA3_rad = np.radians(RA3_deg)
    dec1_rad = np.radians(dec1_deg)
    dec2_rad = np.radians(dec2_deg)
    dec3_rad = np.radians(dec3_deg)
    print("initial Right Ascension and Declination in Radians")
    print("RA1_rad", RA1_rad, "RA2_rad", RA2_rad, "RA3_rad", RA3_rad)
    print("dec1_rad", dec1_rad, "dec2_rad", dec2_rad, "dec3_rad", dec3_rad)

    '''
    Preparation for Scalar Equation of Lagrange
    '''
    print('')
    print("Preparation for Scalar Equation of Lagrange")

    tau1 = (original_t1 - original_t2) * k
    tau3 = (original_t3 - original_t2) * k
    tau = tau3 - tau1
    taus = [tau1, tau3, tau]
    print("")
    print("taus = [tau1, tau3, tau2] = ", taus)

    'rhohat is UNCHANGED!!!!!'
    global rhohat2, rhohat1, rhohat3
    rhohat2 = RA_dec_to_rhohat(RA2_rad, dec2_rad)
    rhohat1 = RA_dec_to_rhohat(RA1_rad, dec1_rad)
    rhohat3 = RA_dec_to_rhohat(RA3_rad, dec3_rad)
    print("")
    print("rhohat1", rhohat1, "\n",
          "rhohat2", rhohat2, "\n",
          "rhohat3", rhohat3)

    'D is UNCHANGED!!!!'
    global D0, D21, D22, D23, Ds, D11, D12, D13, D31, D32, D33
    # Ds = [D0, D21, D22, D23]
    D0 = np.dot(rhohat1, np.cross(rhohat2, rhohat3))
    D21 = np.dot(np.cross(rhohat1, sun_earth_1), rhohat3)
    D22 = np.dot(np.cross(rhohat1, sun_earth_2), rhohat3)
    D23 = np.dot(np.cross(rhohat1, sun_earth_3), rhohat3)

    D11 = np.dot(np.cross(sun_earth_1, rhohat2), rhohat3)
    D12 = np.dot(np.cross(sun_earth_2, rhohat2), rhohat3)
    D13 = np.dot(np.cross(sun_earth_3, rhohat2), rhohat3)

    D31 = np.dot(rhohat1, np.cross(rhohat2, sun_earth_1))
    D32 = np.dot(rhohat1, np.cross(rhohat2, sun_earth_2))
    D33 = np.dot(rhohat1, np.cross(rhohat2, sun_earth_3))
    print(" D0: ", D0, "\n",
          "D11: ", D11, " D12: ", D12, "D13: ", D13, "\n",
          "D21: ", D21, " D22: ", D22, "D23: ", D23, "\n",
          "D31: ", D31, " D32: ", D32, "D33: ", D33, "\n")



    Ds = np.array([D0, D21, D22, D23])
    print("")
    print("Ds = [D0, D21, D22, D23] = ", Ds)

    root_r2_magnitude, rhos_magnitude = SEL(taus, sun_earth_2, rhohat2, Ds)
    print("")
    print("root_r2_magnitude: ", root_r2_magnitude, "\n",
          "rhos_magnitude: ", rhos_magnitude, "\n")

    new_root_r2_magnitude = []
    new_rhos_magnitude = []
    for i in range(0, len(rhos_magnitude)):
        if rhos_magnitude[i] >= 0:
            new_root_r2_magnitude.append(root_r2_magnitude[i])
            new_rhos_magnitude.append(rhos_magnitude[i])

    print("root_r2_magnitude: ", new_root_r2_magnitude, "\n",
          "rhos_magnitude: ", new_rhos_magnitude, "\n")

    '''
    Scalar Equation of Lagrange End
    output: r2_magnitude, rhos_magnitude
    '''

    '''
    The for-loop is not really important. It is for the situation that we have two r2_magnitude that are reasonable.
    '''
    for i in range(len(new_root_r2_magnitude)):
        '''
        This part servers to get the r2_magntiude in the round.
        '''
        r2_norm = new_root_r2_magnitude[i]
        print("r2_norm_initial", r2_norm)
        rho2_norm_initial = new_rhos_magnitude[i]
        print("rho_norm_initial", rho2_norm_initial)

        "Now officially we have first r2_norm and rho_norm, we can call them r2_norm_initial, rho_norm_initial"

        f1 = 1 - mu / (2 * r2_norm ** 3) * tau1 ** 2
        g1 = tau1 - mu / (6 * r2_norm ** 3) * tau1 ** 3

        f3 = 1 - mu / (2 * r2_norm ** 3) * tau3 ** 2
        g3 = tau3 - mu / (6 * r2_norm ** 3) * tau3 ** 3

        print("f1 = ", f1, "\n",
              "g1 = ", g1)
        print("f3 = ", f3, "\n",
              "g3 = ", g3)

        c1 = g3 / (f1 * g3 - g1 * f3)
        c2 = -1
        c3 = -g1 / (f1 * g3 - g1 * f3)
        print("c1 = ", c1, "  c3 = ", c3)

        d1 = -f3 / (f1 * g3 - f3 * g1)
        d3 = f1 / (f1 * g3 - f3 * g1)
        print("d1 = ", d1, "  d3 = ", d3)

        rho1_norm = (c1 * D11 + c2 * D12 + c3 * D13) / (c1 * D0)
        rho2_norm = (c1 * D21 + c2 * D22 + c3 * D23) / (c2 * D0)
        rho3_norm = (c1 * D31 + c2 * D32 + c3 * D33) / (c3 * D0)
        print("rho1_norm", rho1_norm, "  rho2_norm", rho2_norm, "  rho3_norm", rho3_norm)
        print("change in rho2", rho2_norm - rho2_norm_initial)


        r1_vector = rhohat1 * rho1_norm - sun_earth_1
        r2_vector = rhohat2 * rho2_norm - sun_earth_2
        r3_vector = rhohat3 * rho3_norm - sun_earth_3
        print("r1_vector_initial", r1_vector, "\n",
              "r2_vector_initial", r2_vector, "\n",
              "r3_vector_initial", r3_vector, "\n")

        r2dot_vector = d1 * r1_vector + d3 * r3_vector
        print("r2_dot_initial", r2dot_vector)

        t1 = original_t1 - rho1_norm / c
        t2 = original_t2 - rho2_norm / c
        t3 = original_t3 - rho3_norm / c
        light_travel_time = rho2_norm / c * 86400
        print(light_travel_time)
        tau1 = (t1 - t2) * k
        tau3 = (t3 - t2) * k

        print("enter the iteration")

        r2_vector, r2dot_vector, rho2_norm = f_g_series_iteration(tau1, tau3, t1, t2, t3,
                                                                  r2_vector, r2dot_vector,
                                                                  rho1_norm, rho2_norm, rho3_norm,
                                                                  rho2_norm_initial)
        print(r2_vector, r2dot_vector)

        obliquity = 23.4366  # in degrees
        obliquity = np.radians(obliquity)
        matrix_elliptic_to_equatorial = np.array([[1, 0, 0],
                                                  [0, np.cos(obliquity), np.sin(obliquity)],
                                                  [0, -np.sin(obliquity), np.cos(obliquity)]])
        r2_vector_equatorial = np.dot(matrix_elliptic_to_equatorial, r2_vector)
        r2dot_vector_equatorial = np.dot(matrix_elliptic_to_equatorial, r2dot_vector)

        r2_vector = r2_vector_equatorial
        r2dot_vector = r2dot_vector_equatorial
        semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
        eccentricity_e = eccentricity(r2_vector, r2dot_vector)
        inclination_angle_i = inclination_angle(r2_vector, r2dot_vector)
        longitude_of_ascending_node_omega = longitude_of_ascending_node(r2_vector, r2dot_vector)
        argument_of_perihelion_w = argument_of_perihelion(r2_vector, r2dot_vector)
        mean_anomaly_M = mean_anomaly(r2_vector, r2dot_vector)
        mean_motion_n = mean_motion(r2_vector, r2dot_vector)
        perihelion_julian_date_t = perihelion_julian_date(r2_vector, r2dot_vector, 2457933.82647)
        new_mean_anomaly_M_new = new_mean_anomaly(r2_vector, r2dot_vector, 2457933.82647, 2459056.16667)

        print("")
        print("****************************************")
        print("Six Orbital Elements:", "\n"
              " Semi-major Axis a (au): ", semi_major_axis_a, "\n",
              "Eccentricity e: ", eccentricity_e, "\n",
              "Inclination Angle i (DEG): ", inclination_angle_i, "\n",
              "Longitude of Ascending Node omega (DEG): ", longitude_of_ascending_node_omega, "\n",
              "Argument of Perihelion w (DEG): ", argument_of_perihelion_w, "\n",
              "Mean Anomaly M: (DEG)", mean_anomaly_M, "\n",
              "Mean Motion n: ", mean_motion_n, "\n",
              "Perihelion Julian Date t: ", perihelion_julian_date_t, "\n",
              "New Mean Anomaly M_new: ", new_mean_anomaly_M_new, "\n")
        return

print(file("2020test.txt"))




# u2 = mu / r2_norm**3
# c1 = tau3 / tau * (1 + u2 * (tau ** 2 - tau3 ** 2) / 6)
# c2 = -1
# c3 = -tau1 / tau * (1 + u2 * (tau ** 2 - tau1 ** 2) / 6)
#
# print("c1 = ", c1, "\n",
#       "c3 = ", c3)

