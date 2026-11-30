
import numpy as np
import math

k = 0.01720209895
mu = 1.000000
c = 173.1446  # in AU per day


def find_quadrant(sine, cosine):
    if (sine > 0) and (cosine > 0):  # 1
        return np.arctan(sine / cosine)

    if (sine > 0) and (cosine < 0):  # 2
        return np.arctan(sine / cosine)

    if (sine < 0) and (cosine < 0):  # 3
        return np.arctan(sine / cosine) + np.pi

    if (sine < 0) and (cosine > 0):  # 4
        return np.arctan(sine / cosine) + np.pi


'Angular Momentum'


def angular_momentum(r2_vector, r2dot_vector):
    angular_momentum_hx = r2_vector[1] * r2dot_vector[2] - r2_vector[2] * r2dot_vector[1]
    angular_momentum_hy = r2_vector[2] * r2dot_vector[0] - r2_vector[0] * r2dot_vector[2]
    angular_momentum_hz = r2_vector[0] * r2dot_vector[1] - r2_vector[1] * r2dot_vector[0]
    # print("angular_momentum_h", angular_momentum_hx, angular_momentum_hy, angular_momentum_hz)
    return angular_momentum_hx, angular_momentum_hy, angular_momentum_hz


"Semi_major Axis"


def semi_major_axis(r2_vector, r2dot_vector):
    semi_major_axis_a = 1 / (2 / np.linalg.norm(r2_vector) - np.linalg.norm(r2dot_vector) ** 2)
    # print("semi_major_axis_a", semi_major_axis_a)
    return semi_major_axis_a


"Eccentricity"


def eccentricity(r2_vector, r2dot_vector):
    angular_momentum_hx, angular_momentum_hy, angular_momentum_hz = angular_momentum(r2_vector, r2dot_vector)
    angular_momentum_norm_h = np.linalg.norm(np.array([angular_momentum_hx, angular_momentum_hy, angular_momentum_hz]))
    semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
    eccentricity_e = np.sqrt(1 - angular_momentum_norm_h ** 2 / semi_major_axis_a)
    # print("eccentricity_e", eccentricity_e)
    return eccentricity_e


'Inclination Angle'


def inclination_angle(r2_vector, r2dot_vector):
    angular_momentum_hx, angular_momentum_hy, angular_momentum_hz = angular_momentum(r2_vector, r2dot_vector)
    inclination_angle_i = np.arctan(np.sqrt(angular_momentum_hx ** 2 + angular_momentum_hy ** 2) / angular_momentum_hz)
    inclination_angle_i = np.degrees(inclination_angle_i)
    # print("inclination_angle_i (DEG)", inclination_angle_i)
    return inclination_angle_i


"Longitude of Ascending Node"


def longitude_of_ascending_node_sine_cosine(r2_vector, r2dot_vector):
    angular_momentum_hx, angular_momentum_hy, angular_momentum_hz = angular_momentum(r2_vector, r2dot_vector)
    angular_momentum_norm_h = np.linalg.norm(np.array([angular_momentum_hx, angular_momentum_hy, angular_momentum_hz]))
    inclination_angle_i = inclination_angle(r2_vector, r2dot_vector)
    cosine_longitude_of_ascending_node = -angular_momentum_hy / (angular_momentum_norm_h * np.sin(inclination_angle_i))
    sine_longitude_of_ascending_node = angular_momentum_hx / (angular_momentum_norm_h * np.sin(inclination_angle_i))
    return sine_longitude_of_ascending_node, cosine_longitude_of_ascending_node


def longitude_of_ascending_node(r2_vector, r2dot_vector):
    sine_longitude_of_ascending_node, cosine_longitude_of_ascending_node \
        = longitude_of_ascending_node_sine_cosine(r2_vector, r2dot_vector)
    longitude_of_ascending_node_omega \
        = find_quadrant(sine_longitude_of_ascending_node, cosine_longitude_of_ascending_node)
    longitude_of_ascending_node_omega = np.degrees(longitude_of_ascending_node_omega)

    while longitude_of_ascending_node_omega < 0:
        longitude_of_ascending_node_omega += 360
    # print("longitude_of_ascending_node_omega (DEG)", longitude_of_ascending_node_omega)
    return longitude_of_ascending_node_omega


'U'


def angle_U(r2_vector, r2dot_vector):
    sine_longitude_of_ascending_node, cosine_longitude_of_ascending_node \
        = longitude_of_ascending_node_sine_cosine(r2_vector, r2dot_vector)
    inclination_angle_i = inclination_angle(r2_vector, r2dot_vector)
    r2_norm = np.linalg.norm(r2_vector)
    cosine_U = (r2_vector[0] * cosine_longitude_of_ascending_node + r2_vector[
        1] * sine_longitude_of_ascending_node) / r2_norm
    sine_U = r2_vector[2] / (r2_norm * np.sin(inclination_angle_i))

    U = find_quadrant(sine_U, cosine_U)
    while U < 0:
        U = 2 * np.pi + U
    U = np.degrees(U)
    print("U (DEG)", U)
    return U


"True Anomaly"


def true_anomaly_sine_cosine(r2_vector, r2dot_vector):
    semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
    eccentricity_e = eccentricity(r2_vector, r2dot_vector)
    angular_momentum_hx, angular_momentum_hy, angular_momentum_hz = angular_momentum(r2_vector, r2dot_vector)
    angular_momentum_norm_h = np.linalg.norm(np.array([angular_momentum_hx, angular_momentum_hy, angular_momentum_hz]))
    r2_norm = np.linalg.norm(r2_vector)
    r_dot = np.dot(r2_vector, r2dot_vector) / r2_norm
    sine_true_anomaly = semi_major_axis_a * (1 - eccentricity_e ** 2) / (
            eccentricity_e * angular_momentum_norm_h) * r_dot
    cosine_true_anomaly = 1 / eccentricity_e * (semi_major_axis_a * (1 - eccentricity_e ** 2) / r2_norm - 1)
    return sine_true_anomaly, cosine_true_anomaly


def true_anomaly(r2_vector, r2dot_vector):
    sine_true_anomaly, cosine_true_anomaly = true_anomaly_sine_cosine(r2_vector, r2dot_vector)
    true_anomaly_nu = find_quadrant(sine_true_anomaly, cosine_true_anomaly)


    while true_anomaly_nu < 0:
        true_anomaly_nu = 2 * np.pi + true_anomaly_nu

    true_anomaly_nu = np.degrees(true_anomaly_nu)
    print("true_anomaly_nu (DEG)", true_anomaly_nu)
    return true_anomaly_nu


"Argument of Perihelion"


def argument_of_perihelion(r2_vector, r2dot_vector):
    U = angle_U(r2_vector, r2dot_vector)
    true_anomaly_nu = true_anomaly(r2_vector, r2dot_vector)
    argument_of_perihelion_w = U - true_anomaly_nu
    argument_of_perihelion_w = argument_of_perihelion_w % 360 +180
    # print("argument_of_perihelion_w (DEG)", argument_of_perihelion_w)
    return argument_of_perihelion_w


"Mean Anomaly"


def mean_anomaly(r2_vector, r2dot_vector):
    eccentricity_e = eccentricity(r2_vector, r2dot_vector)
    semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
    r2_norm = np.linalg.norm(r2_vector)

    cosine_eccentric_anomaly_E = 1 / eccentricity_e * (1 - r2_norm / semi_major_axis_a)

    sine_true_anomaly, cosine_true_anomaly = true_anomaly_sine_cosine(r2_vector, r2dot_vector)

    if (sine_true_anomaly > 0) and (cosine_true_anomaly > 0):  # 1
        E = np.arccos(cosine_eccentric_anomaly_E)

    if (sine_true_anomaly > 0) and (cosine_true_anomaly < 0):  # 2
        E = np.arccos(cosine_eccentric_anomaly_E)

    if (sine_true_anomaly < 0) and (cosine_true_anomaly < 0):  # 3
        E = 2 * np.pi - np.arccos(cosine_eccentric_anomaly_E)

    if (sine_true_anomaly < 0) and (cosine_true_anomaly > 0):  # 4
        E = -np.arccos(cosine_eccentric_anomaly_E)

    mean_anomaly_M = E - eccentricity_e * np.sin(E)
    mean_anomaly_M = math.degrees(mean_anomaly_M)

    # print("mean_anomaly_M (DEG)", mean_anomaly_M)
    return mean_anomaly_M


def perihelion_julian_date(r2_vector, r2dot_vector, t):
    mean_anomaly_M = mean_anomaly(r2_vector, r2dot_vector)
    semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
    perihelion_julian_date_T = t - mean_anomaly_M / np.sqrt(1 / semi_major_axis_a ** 3)
    # print("perihelion_julian_date_T", perihelion_julian_date_T)
    return perihelion_julian_date_T




"Mean Motion"


def mean_motion(r2_vector, r2dot_vector):
    semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
    mean_motion_n = np.sqrt(mu / semi_major_axis_a ** 3) * k
    # print("mean_motion_n", mean_motion_n)
    return mean_motion_n

# def new_mean_anomaly(r2_vector, r2dot_vector, t, t2):
#     mean_motion_n = mean_motion(r2_vector, r2dot_vector)
#     semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
#     perihelion_julian_date_T = perihelion_julian_date(r2_vector, r2dot_vector, t)
#     new_mean_anomaly_M = (t2 - perihelion_julian_date_T(r2_vector, r2dot_vector)) / mean_motion_n
#     # print("new_mean_anomaly_M (DEG)", new_mean_anomaly_M)
#     return new_mean_anomaly_M

def new_mean_anomaly(r2_vector, r2dot_vector, t, t2):
    mean_motion_n = mean_motion(r2_vector, r2dot_vector)
    mean_anomaly_m = mean_anomaly(r2_vector, r2dot_vector)
    semi_major_axis_a = semi_major_axis(r2_vector, r2dot_vector)
    new_mean_anomaly_M = (t2 - t) / np.sqrt((semi_major_axis_a**3)) + mean_anomaly_m
    new_mean_anomaly_M = new_mean_anomaly_M % 360
    # print("new_mean_anomaly_M (DEG)", new_mean_anomaly_M)
    return new_mean_anomaly_M