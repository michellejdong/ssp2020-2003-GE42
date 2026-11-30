The running of the main OD file which called DongOD takes the function from odlib also. I am trying to do the differential correction
but not able to complete now. The ephemeris_generation in this package is for the differential correction. The separate SEL file
in this package is no longer useful, as I have incorporated to the DongOD.py. LSPR is for my reference of conversion of
the RA and dec in hour to decimal degrees which is also no longer useful now.

The input value is classcial 2020 textinput. I check my value in 124 now. But I have lines that screened out now which
takes any particular value the user input.

My light travel time is 190.85 instead of 190.3 but I have checked several times and could not find the problem.
Most of the orbital elements are close but not exact, which I think the problems lie in the iterations or the first pass instead
of in the odlib. The semi-major axis and the new mean anomaly has the largest problems. The problems with the
other orbital elements seem to be smaller. However, I think it is due to the different tolerance for different elements.
I hope someone can help me look at what problems do I have, because I cannot really figure out and my teammates and people in the
same work play block has not been able to spot a large issue. I really really really want to have the correct OD code.
In addition, I have not finish my differential correction. I wonder how can get r1dot_vector and r3dot_vector (we need
to get them in the diferential correction part, right?). Also, I still find the Least square section of the differential correction
a bit obscure to me. Also, could we have intermediate value for the differential correction, as most people got really
different values in it.

In addition, in my odlib, my argument of perihelion has a quandrant error I think. The argument of perihelion should be exact
one pi larger. I was not getting such errors in my odlib code before, but I somehow get it now. If the problem is not directly in the
argument of perihelion function, it might be in the angle_U and true_anomaly part. I wish someone can help me figure the
problem.

I really want to get help in debugging them! I hope to get an very accurate OD code! Sorry to bring any troubles!

Thank you so much!
