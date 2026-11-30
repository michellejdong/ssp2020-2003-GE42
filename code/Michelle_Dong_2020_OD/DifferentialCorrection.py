import ephem
import numpy as np
from math import *
from Michelle_Dong_2020_OD.ephemeris_generation import *

#
# obs = ephem.Observer()
# obs.lon = "-81:24:52.9" #longitude of obs.
# obs.lat = "36:15:09.7" #lat of obs.
# obs.elev = 922.  #elevation of obs, in meters (not a string!) obs.date = “2020/07/05 07:08:00” (UTC date/time of observation)
# obs.date = "2020/07/05 07:08:00" #UTC date/time of observation
#
# # Field1 = name
# # Field2 = e #for Elliptical body
# # Field3 = inclination #degrees
# # Field4 = ascending node #degrees
# # Field5 = argument of perihelion #degrees
# # Field6 = semi-major axis #au
# # Field7 = blank #mean motion, n, optional; note the extra comma
# # Field8 = eccentricity
# # Field9 = mean anomaly #degrees
# # Field10 = epoch_for_mean_anomaly #MM/DD.ddd/YYYY - turn UTC time into a decimal day
# # Field11 = 2000.0 #the equinox
#
# line = "2003GE42," \
#        "e," \
#        "27.8543085," \
#        "165.6469288," \
#        "101.353156," \
#        "2.63408," \
#        "," \
#        "0.375418379," \
#        "8.4377868," \
#        "07/05.29722/2020," \
#        "2000," \
#        ","
#
# asteroid = ephem.readdb(line)
#
# asteroid.compute(obs)
#
# print(asteroid.a_ra,asteroid.a_dec)

delta = 1e-4


def partial_derivatives_x_RA_dec(r2_vector, r2dot_vector, sun_earth_vector, t, t2, delta):
    r2_vector_plus = r2_vector[0] + delta
    r2_vector_minus = r2_vector[0] + delta
    RA_plus, dec_plus = ephemeris_generation(r2_vector_plus, r2dot_vector, sun_earth_vector, t, t2)
    RA_minus, dec_minus = ephemeris_generation(r2_vector_minus, r2dot_vector, sun_earth_vector, t, t2)
    return (RA_plus - RA_minus) / (2 * delta), (dec_plus - dec_minus) / (2 * delta)


def partial_derivatives_y_RA_dec(r2_vector, r2dot_vector, sun_earth_vector, t, t2, delta):
    r2_vector_plus = r2_vector[1] + delta
    r2_vector_minus = r2_vector[1] + delta
    RA_plus, dec_plus = ephemeris_generation(r2_vector_plus, r2dot_vector, sun_earth_vector, t, t2)
    RA_minus, dec_minus = ephemeris_generation(r2_vector_minus, r2dot_vector, sun_earth_vector, t, t2)
    return (RA_plus - RA_minus) / (2 * delta), (dec_plus - dec_minus) / (2 * delta)


def partial_derivatives_z_RA_dec(r2_vector, r2dot_vector, sun_earth_vector, t, t2, delta):
    r2_vector_plus = r2_vector[2] + delta
    r2_vector_minus = r2_vector[2] + delta
    RA_plus, dec_plus = ephemeris_generation(r2_vector_plus, r2dot_vector, sun_earth_vector, t, t2)
    RA_minus, dec_minus = ephemeris_generation(r2_vector_minus, r2dot_vector, sun_earth_vector, t, t2)
    return (RA_plus - RA_minus) / (2 * delta), (dec_plus - dec_minus) / (2 * delta)


def partial_derivatives_xdot_RA_dec(r2_vector, r2dot_vector, sun_earth_vector, t, t2, delta):
    r2dot_vector_plus = r2dot_vector[0] + delta
    r2dot_vector_minus = r2dot_vector[0] + delta
    RA_plus, dec_plus = ephemeris_generation(r2_vector, r2dot_vector_plus, sun_earth_vector, t, t2)
    RA_minus, dec_minus = ephemeris_generation(r2_vector, r2dot_vector_minus, sun_earth_vector, t, t2)
    return (RA_plus - RA_minus) / (2 * delta), (dec_plus - dec_minus) / (2 * delta)


def partial_derivatives_ydot_RA_dec(r2_vector, r2dot_vector, sun_earth_vector, t, t2, delta):
    r2dot_vector_plus = r2dot_vector[1] + delta
    r2dot_vector_minus = r2dot_vector[1] + delta
    RA_plus, dec_plus = ephemeris_generation(r2_vector, r2dot_vector_plus, sun_earth_vector, t, t2)
    RA_minus, dec_minus = ephemeris_generation(r2_vector, r2dot_vector_minus, sun_earth_vector, t, t2)
    return (RA_plus - RA_minus) / (2 * delta), (dec_plus - dec_minus) / (2 * delta)


def partial_derivatives_zdot_RA_dec(r2_vector, r2dot_vector, sun_earth_vector, t, t2, delta):
    r2dot_vector_plus = r2dot_vector[2] + delta
    r2dot_vector_minus = r2dot_vector[2] + delta
    RA_plus, dec_plus = ephemeris_generation(r2_vector, r2dot_vector_plus, sun_earth_vector, t, t2)
    RA_minus, dec_minus = ephemeris_generation(r2_vector, r2dot_vector_minus, sun_earth_vector, t, t2)
    return (RA_plus - RA_minus) / (2 * delta), (dec_plus - dec_minus) / (2 * delta)

def least_squares(r2_vector, r2dot_vector, sun_earth_vector, t, t2, delta):
    RA , dec = ephemeris_generation(r2_vector, r2dot_vector, sun_earth_vector, t, t2, delta)




