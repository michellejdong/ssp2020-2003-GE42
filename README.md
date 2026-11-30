# Orbit Determination of Asteroid 2003 GE42

**The Black Rhinos!**  
Summer Science Program in Astrophysics 2020, University of Colorado Boulder  
July 25, 2020

**Team members** Cole Bixby, Michelle Dong, and Anshul Guha  
**Academic Director** Dr. Agnes Kim  
**Associate Academic Director** Dr. Cassandra Fallscheer

Our final report is below. I added a [file guide](#file-guide) with a link to each file and a quick note about what it’s for. You can also open the [original report PDF](reports/SSP_The_Black_Rhinos_Final_Report.pdf) or see [how to run the code](START-HERE.md#run-the-recovered-python-submission).

## Abstract

As part of the SSP program, we collected observational data for 2003 GE42, a Mars-crossing asteroid, and attempted to improve the accuracy of future predictions by submitting our data to the Minor Planet Center. We performed astrometry on images from three separate remote observations to determine the asteroid’s right ascension and declination. In addition, we computed the asteroid’s approximate magnitude using three separate aperture photometry methods. Finally, we used the Method of Gauss to determine the position and velocity vectors of our asteroid, which then allowed us to compute 2003 GE42’s six orbital elements (semimajor axis ($a$), eccentricity ($e$), inclination ($i$), longitude of ascending node ($\Omega$) , argument of perihelion ($\omega$), and mean anomaly ($M$)). Overall, our team’s data agrees with the values provided by Jet Propulsion Laboratory (JPL) Horizons, indicating the precision of the current data from JPL Horizons. We also created a visualization of 2003 GE42’s orbit, as well as an implementation of the Method of Laplace.

## Introduction

### Overview

In 1994, the world watched in awe as the asteroid Shoemaker-Levy broke up and impacted Jupiter’s surface at a speed greater than 200,000 km/h. Upon initial impact, telescopes detected a giant fireball - one that burned at almost 24,000$C^{\circ}$, and rose nearly 3,000 km into the air. It was the first direct observation of a collision between an asteroid and a major planet. Had Shoemaker-Levy 9 - an asteroid with a diameter of only 1.1 km - hit the Earth instead, it would almost certainly have wiped out all known civilization.

Earth is constantly bombarded by small fragments of space debris. In fact, a shooting star, or meteor, is caused by the heating and burning of small space rocks which enter Earth’s atmosphere. However, special attention is often given to the largest forms of debris - asteroids and comets. While comets are mostly composed of ice and dust, asteroids are primarily made up of metals and rocky material. Generally, asteroids are also much larger and much more numerous than comets.

Near-Earth asteroids (NEAs) are asteroids with a perihelion less than that of Earth (approx. 1.3 AU). Similarly, a Mars-crossing asteroid is defined to be an asteroid whose orbit intersects that of Mars. So far, scientists have collected data on over 25,000 near-Earth asteroids with diameters of over 140 m, as well as over 100 near-Earth comets, all of which are classified as “potentially hazardous” by NASA due to the chance of a catastrophic collision with Earth in the future.

More optimistically, however, research into asteroids created near the beginning of the universe can give us useful insight into the history of not only the planets, but also of the Sun. In fact, the Rosetta Space Probe, launched by the European Space Agency, became the first human device to land on a comet. In a similar vein, NASA’s OSIRIS-REx mission is scheduled to bring back samples from the NEA Bennu by 2023 (SOLAR SYSTEM EXPLORATION 2019). NEAs even have potential industrial applications, as evidenced by the company Planetary Resources, which announced a plan in 2012 to mine rare metals from NEAs (PLANETARY RESOURCES n.d.).

Search campaigns are a fantastic way for NASA and other organizations to gather more information on asteroids. The campaigns give astronomers around the world the ability to use their skills by finding new asteroids. These new detected asteroids are then added to the official minor planet catalog and are named after the person who discovered them. In the Astronomers Without Borders Asteroid Search Campaign, thousands of people participate each year and more than 1,500 new asteroids have been detected since it was first started in 2006 (scistarter 2020).

The asteroid which we observed during the Summer Science Program (SSP) in Astrophysics 2020, formally designated as 2003 GE42 (149537), is a Mars-crosser. Its aphelion is at about 3.6236 AU and its perihelion is at about 1.6481 AU. A Mars-crosser is defined to have an aphelion of more than 1.523 AU and a perihelion of less than 1.665 AU or an aphelion of more than 1.523 AU and a perihelion of less than 1.381 AU. This makes it unlikely that 2003 GE42 will pose a direct threat to Earth, but it may one day collide with Mars or change its passage significantly under the influence of Mars instead.

In this project, we determined the six orbital elements of 2003 GE42: semimajor axis $a$, eccentricity $e$, inclination $i$, longitude of ascending node $\omega$, argument of perihelion $\Omega$, and mean anomaly $M$, which are described in more details in the next section.

### The Six Orbital Elements

The six orbital elements that we use to determine the orbit of an asteroid are as the following:

1.  **Semimajor Axis $a$** - It is well-known that celestial objects have elliptical orbits around the Sun, with the sun at one foci of the ellipse. The semimajor axis $a$ is the average of the asteroid’s distance from the sun at its perigee and apogee.

2.  **Eccentricity $e$** - The eccentricity of the orbital ellipse is a numerical measure of how "squished" the elliptical orbit is. A perfectly circular orbit has $e=0$, an ellipse has $0 < e < 1$, a parabola has $e = 1$, and a hyperbola has $e > 1$. A larger eccentricity implies a larger ratio between the distance to the aphelion and the distance to the perihelion of the asteroid. For the Orbital Determination, we will be working with an elliptical orbit. In this case, $e=\frac{c}{a}$, where $c$ is the distance from the center of the orbital ellipse of the asteroid to the Sun, and $a$ is the semimajor axis.

3.  **Inclination $i$** - The orbital ellipse of the asteroid and the orbital ellipse of the Earth’s revolution lie on two planes, with the latter being known as the ecliptic plane. The inclination $i$ is the angle between these two planes. The value of $i$ ranges from $0^\circ$ to $180^\circ$, where angles from $0^\circ$ to $90^\circ$ indicate West-to-East motion, while angles from $90^\circ$ to $180^\circ$ indicate retrograde motion (i.e. East-to-West).

4.  **Longitude of Ascending Node $\Omega$** - If $i \neq 0$, then there are two points where the orbit of the ellipse intersects the ecliptic plane. At the ascending node, the asteroid changes from being below the ecliptic to being above the ecliptic (where the "top" section of the plane is the one which contains Polaris). The longitude of ascending node is the right ascension of this point. (Another way of thinking about the Longitude of Ascending Node is the angle between the vernal equinox and the line of nodes.)

5.  **Argument of Perihelion $\omega$** - The angle of the argument of perihelion is measured from the ascending node to the position of the asteroid when it is at perihelion, with the center of the angle between these two points being the location of the sun. This angle ranges between $0^\circ$ and $180^\circ$.

6.  **Mean Anomaly $M$** - This is the only orbital element which changes over time. True Anomaly at a specific time $t$ (or $\tau$) is the angle $v$ between the current position of the asteroid and the position of the asteroid at perihelion. Since this angle only ever goes counterclockwise, it ranges from $0^\circ$ to $360^\circ$.

## Observations and Image Processing

### Data Acquisition

Because we were unable to attend SSP in person, we had to submit observing requests to obtain data. Some observations were performed live in Central Washington University, and other data was collected remotely by the iTelescope or Skynet Networks. For our live observing sessions at CWU, we used their .6 meter telescope accompanied with a FLI 4240 Proline charge-coupled device (CCD) camera. The telescope has a focal ratio of 6.0 and a field of view of 26 arcminutes.

<div id="table1">

|     |  Date   | Transit t | Observing t | Observatory | Telescope |  Network   |     |
|:----|:-------:|:---------:|:-----------:|:-----------:|:---------:|:----------:|:---:|
| 1   | June28  |   09:06   |  Cancelled  |     U69     |    T24    | iTelescope |     |
| 2   |  July2  |   06:20   |  02:35:20   |     W38     |  DSO-14   |   Skynet   |     |
| 3   | July3\* |   08:49   |  06:52:01   |     XXX     |    CWU    |   FoSSP    |     |
| 4   |  July6  |   07:36   |   Cloudy    |     H06     |    T21    | iTelescope |     |
| 5   | July10  |   07:17   |  06:33:02   |     463     |    SBO    |   FoSSP    |     |
| 6   | July14  |   08:01   |  07:02:14   |     XXX     |    CWU    |   FoSSP    |     |
| 7   | July18  |   06:43   |  04:18:28   |     H06     |    T21    | iTelescope |     |
| 8   | July22  |   07:26   |  08:44:58   |     XXX     |    CWU    |   FoSSP    |     |

Observation Date, Time, and Site

</div>

The Observing t is the time of the middle observation. Network FoSSP stands for Friends of SSP. The July 3 data comes from the images designated to CUB Team 6.

### Image Reduction - Bias, Dark, and Flat

Due to the effects of the Earth’s atmosphere and the general limitations of the telescopes and CCDs that are used to observe asteroids, most raw CCD images have noise. There are three main sources of noise: dark current, reading noise, and defects within the CCDs themselves (such as hot pixels and vignetting patterns). To counteract these effects, three frames, known as bias, dark and flat frames, are taken before and during an observing session. After observation, the counts from the three frames are subtracted off of the raw data, from which we got the reduced images.

The bias frames, also known as offset frames, serves to correct the errors within the pixels of the CCD itself. Due to manufacturing defects, most CCDs and cameras contain patterns, or bands, which often leave imprints on raw images as well. To counteract this phenomenon, bias frames are taken with zero exposure time (or the shortest exposure time the camera can take, such as $\frac{1}{8000}$ seconds or $\frac{1}{4000}$ seconds) and with the camera shutter closed. The short exposure time limits the effects of other noise sources, such as read noise or dark current. Additionally, keeping the shutter closed allows the camera to take an image that only displays the imperfections that are inherent within each pixel.

Next, due to defects within the grid structure of CCD pixels, a small amount of electric current flows through the CCD even when no photons are being detected by it. This noise is known as “dark” current. Dark current is approximately proportional to time when the CCD is at a constant temperature, and is generally positively correlated with increasing temperature. To remove dark current from raw images, we use dark frames. Dark frames are created with longer exposure times - which, in our observation, typically range from 1 to 3 minutes. As the dark current varies depending on the temperature of the CCD, dark frames are usually taken when the CCD temperature matches the observing temperature (typically around $-20 C^{\circ}$).

Finally, CCDs have a tendency towards vignetting, meaning the pixels near the edges of the device are darker than center pixels. Additional external problems include uneven illumination caused by dust particles and atmospheric variations. Flat frames fix these issues by boosting the values of pixels which are naturally dimmer in raw data. They are generally taken right before the observation, just before nautical twilight. Unlike dark frames, they are not temperature-dependent.

During observing sessions, three pictures for each of the three types of frames are taken. For each type of frame, the AstroImageJ software allows us to import the multiple images of the frame and build a master frame. (Skynet and iTelescope provide the built master frames.)When we build the flat frame, we need to choose the dark frame with most similar exposure time, which is often the one with the shortest exposure time. When we subtracted the dark frame and the flat frame from the images of the asteroid, we chose the dark frames which had the most similar exposure time to the images of the asteroid. The counts in each pixel of the master frames typically reflect the median count among the three raw frames. This process removes the possibility of unwanted coincidences impacting each frame. Ultimately, we are left with three frames: a master bias, master dark, and master flat.

### Alignment and Finding the Asteroid

After obtaining our raw data and master frames, we created reduced images and searched for our asteroid. We used AstroImageJ to create a master bias, dark, and flat frames. Using these frames, we reduced the images, which are then ready to be aligned.

AstroImageJ allows us to align the images with "Align stack using World Coordinate System (WCS) or apertures" or "Align stack using image stabilizer," which effectively fixes the locations of the stars in place. This technique works because the right ascension and declination of stars move very slowly compared to those of the asteroid. All stars are at least several light years away from the Earth, as the star closet to us, Proxima Centauri, is about 4.22 light years from us. Therefore, in a short amount of time, the angle through which a star rotates compared to Earth is effectively negligible, and thus we can treat the stars as a static coordinate system. However, the asteroid itself will move several arcseconds over a 90-minute observation, which is noticeable on a CCD image taken from a 24-inch telescope. Blinking through the aligned images, therefore, allows us to find a moving dot within the image, which is most likely a fast-moving object, such as an asteroid.

However, to confirm that a moving point on our aligned images is in fact our asteroid and not a comet or a satellite, we have to perform several more checks. Since 2003 GE42 is an asteroid with magnitude around 16, the point representing it should be relatively dim (on the order of 8000 counts at the peak after reduction). If it was bright, it could have been either a comet, a solar flare, or cosmic rays.

Furthermore, on at at least one occasion, there appears to be several moving spots on our reduced images. This phenomenon occurs because the spots were errors fixed on the CCD screen itself. Hence, while the screen moved to keep the stars static, the errors appear to move in a straight line. Other complications during the aforementioned observation include a large number of hot pixels, a high moon-illumination ratio, and a partial overlapping between the asteroid and a nearby star. (Generally, spotting more than one asteroid in a single image sequence is extremely unlikely, as the distance between most asteroids is large. Even in the asteroid belt, asteroids are very far apart from each other. The total mass of the asteroid belt is estimated to be at only 3$\%$ of the mass of the Moon, in which Ceres accounted for 30$\%$ of the total mass, and, as a result, the average distance between two asteroids is about 966,000 kilometers, which is about 2.5 times the distance between the earth and the moon. Thus, missions sending telescopes or detectors beyond the asteroid belt are practical, as the probability of colliding with one is quite low.

### Right Ascension, Declination, and Magnitude

Once we locate the asteroid, its right ascension, declination, and magnitude can be determined from the images collected during our observations. The time at which each picture was taken can be found in its ".fits" file header. However, the exact time we report to the Minor Planet Center is the DATE-OBS value (given as part of the .fits header) plus half of the exposure time of our middle observation.

To find the right ascension and declination of the asteroid, we continue to employ AstroImageJ. Using the plate solving feature, we get the right ascension and declination beyond the physical positon of the image from nova.astrometry.net. To ensure the asteroid, stars, and the dark sky background can fit into the aperture, inner annulus, and outer annulus, we adjust the aperture setting. Then we select the centroid of the asteroid, as well as about 10 stars within $3$ arcminutes of the asteroid to use as references, since not all selected reference star have radius magnitude in USNO UCAC4 or UCAC5 catalogue. To improve the accuracy of our magnitude calculations, we avoided selecting fully saturated stars, as well as stars with close companions.

For each of these stars, we found and recorded the corresponding source-sky counts of the asteroids and stars in the measurement table of AstroImageJ. The magnitude of the asteroid $m_1$ could then be determined with the equation 

$$
m_1 = m_2 -2.5\log_{10} \frac{F_1}{F_2}
\tag{1}
$$

 where $m_2$ is the reported magnitude of the star from UCAC4 or UCAC5, $F_1$ is the count value of the asteroid, and $F_2$ is the count value of the star. After repeating this calculation using each of the reference stars separately, we took the average of all of the $m_1$ outputs to determine a more accurate value for the magnitude of the asteroid.

#### Data from the Image Reductions for the Observations

<div id="table2">

|     |  Date  | Image Number |  Detection   |            Other            |
|:----|:------:|:------------:|:------------:|:---------------------------:|
| 1   | Jun28  |      0       | $\backslash$ |          Cancelled          |
| 2   |  Jul2  |      6       |   Detected   |                             |
| 3   | Jul3\* |      9       |   Detected   | Asteroid overlaps with star |
| 4   |  Jul6  |      0       | $\backslash$ |           Cloudy            |
| 5   | Jul10  |      9       |   Detected   |                             |
| 6   | Jul14  |      9       |   Detected   | Asteroid overlaps with star |
| 7   | Jul18  |      6       |   Detected   |         Poor focus          |
| 8   | Jul22  |      9       |   Detected   |                             |

Observation Date, Time, and Site

</div>

<div id="table3">

|     |  Date   | Observation Time |     RA      |     DEC     | rmag  |
|:----|:-------:|:----------------:|:-----------:|:-----------:|:-----:|
| 1   | June28  |       N.A.       |    N.A.     |    N.A.     | N.A.  |
| 2   |  July2  |     02:35:20     | 19:33:21.55 | +30:58:19.3 | 16.22 |
| 3   | July3\* |     06:52:01     | 19:32:48.11 | +30:45:51.8 | 16.91 |
| 4   |  July6  |       N.A.       |    N.A.     |    N.A.     | N.A.  |
| 5   | July10  |     06:33:02     | 19:29:49.11 | +29:18:20.5 | 16.65 |
| 6   | July14  |     07:02:14     | 19:27:55.46 | +28:08:52.8 | N.A.  |
| 7   | July18  |     04:18:28     | 19:26:13.13 | +26:53:03.3 | 16.10 |
| 8   | July22  |     08:44:58     | 19:24:28.89 | +25:16:04.6 | 16.03 |

Observation Time, Right Ascension, Declination, and Magnitude

</div>

### Least Squares Plate Reduction

The Least Squres Plate Reduction (LSPR) code is useful for finding the right ascension $\alpha$ and declination $\delta$ coordinates for an object given its centroid, along with the centroid, right ascension and declination of other reference bodies. Using matrix multiplication, we can determine the six plate constants through least-squares operations in order to calculate the best linear model for our data. The uncertainty in the positioning of our unknown object can be determined from the right ascension, declination, plate constants and x and y coordinates. Since we want the most accurate approximation, we can perform a first derivative test for every plate constant and set each equal to zero. This ends up giving us 6 equations, and 6 unknowns. Using these relationships, we can combine them to create 2 new matrix equations which will return the plate constants needed to determine either the right ascension or the declination for our unknown object.

$$
\begin{bmatrix}
b_{1} \\
a_{11} \\
a_{12} \\
\end{bmatrix} = 
\begin{bmatrix}
N & \Sigma x_{i} & \Sigma y_{i} \\
\Sigma x_{i} & \Sigma x_{i}^2 & \Sigma x_{i} y_{i} \\
\Sigma y_{i}  & \Sigma x_{i} y_{i}  & \Sigma y_{i}^2  \\
\end{bmatrix}^{-1}
\begin{bmatrix}
\Sigma \alpha_{i} \\
\Sigma \alpha_{i} x_{i} \\
\Sigma \alpha_{i} y_{i} \\
\end{bmatrix}
\tag{2}
$$

$$
\begin{bmatrix}
b_{2} \\
a_{21} \\
a_{22} \\
\end{bmatrix} = 
\begin{bmatrix}
N & \Sigma x_{i} & \Sigma y_{i} \\
\Sigma x_{i} & \Sigma x_{i}^2 & \Sigma x_{i} y_{i} \\
\Sigma y_{i}  & \Sigma x_{i} y_{i}  & \Sigma y_{i}^2  \\
\end{bmatrix}^{-1}
\begin{bmatrix}
\Sigma \delta_{i} \\
\Sigma \delta_{i} x_{i} \\
\Sigma \delta_{i} y_{i} \\
\end{bmatrix}
\tag{3}
$$

With the plate constants from the two above equations, we can determine the right ascension and declination using the equations below:

$$
\alpha = b_1 + a_{11} x + a_{12} y
\tag{4}
$$

$$
\delta = b_2 + a_{21} x + a_{22} y
\tag{5}
$$

## Orbit Determination

### Method of Gauss

The Method of Gauss is an iterative process that uses the right ascension and declination of an asteroid at three separate observations, and outputs its six orbital elements. For each observation, the Method of Gauss requires the exact time of observation, the right ascension, the declination, and the Earth-Sun vector $\vec{R}$.

Using this information, we can then determine a value for the second-order $f$ and $g$ series, where $f$ and $g$ are "weights" that allow $\vec{r_2}$ to be expressed as a linear combination of the vectors $\vec{r_1}$ and $\vec{r_3}$.

Afterwards, the $f$ and $g$ values, along with the Scalar Equations of Range, are used to derive approximations for $\rho$ at the three times of observation. These are then plugged into the formula $\rho\hat{\rho}-\vec{R} = \vec{r}$ to return $\vec{r}$. The improved approximations are used as inputs into the $f$ and $g$ functions to return better approximations for $f$ and $g$. After sufficient iterations, the values of $r_2$ and $\dot{r_2}$ stabilize; combined with the vectors $\vec{r_2}$ and $\dot\vec{r_2}$, we can obtain $\vec{r_2}$ and $\dot{\vec{r_2}}$. After obtaining three observations of our asteroid, we created a working Method of Gauss code in Python to return the $\vec{r_2}$ and $\dot{\vec{r_2}}$ vectors.

Once we obtained $r_2$ and $\dot{r_2}$, we determined the orbital elements using the formulas in section 8.3.

The appendix provides a much more thorough derivation all the elements necessary to perform the Method of Gauss.

### Error estimation - Monte Carlo Simulations

Instead of running error propagation through the Method of Gauss, we ran Monte-Carlo simulations to determine the approximate uncertainties in our orbital elements. To do this, we repeatedly tweaked the RA and DEC values that we used to run the Orbital Determination code, and tracked the deviations that those tweaks caused in the final determinations of semimajor axis $a$, eccentricity $e$, inclination $i$, longitude of ascending node $\Omega$, argument of perihelion $\omega$, and mean anomaly $M$. The standard deviations of the tweaked orbital elements were calculated, giving us an estimate for the uncertainty of our orbital elements.

The Monte Carlo simulations were especially difficult for us, as our test results showed that the outputs of the Method of Gauss varied drastically, even for small tweaks to the RA and DEC of each observation. On certain occasions, minor tweaks to the initial RA and DEC values would even cause the Method of Gauss program to fail. This may be due to the fact that 2003 GE42 had a high velocity at the time of observation, which could have decreased the accuracy of the observations themselves.

The values obtained for our data sets are given in a table in section 4.2.

## Results

### Final Result of Six Orbital Elements

After obtaining data from three separate observations, we obtained approximate values for the six orbital elements using the Method of Gauss and the results in Section [8.2](#appendix-method-of-gauss). Our final results are displayed in the table below:

<div>

|  | Cole B. | Michelle D. | Anshul G. |
|:---|:---|:---|:---|
| Semimajor Axis (AU) | 2.609 $\pm$ 0.0443 | 2.609 $\pm$ 0.0443 | 2.614 $\pm$ 0.0443 |
| Eccentricity | 0.3714 $\pm$ 0.0047 | 0.3715 $\pm$ 0.0047 | 0.3718 $\pm$ 0.0047 |
| Inclination (DEG) | 27.70 $\pm$ 0.444 | 27.70 $\pm$ 0.444 | 27.74 $\pm$ 0.444 |
| Longitude of Ascending Node (DEG) | 165.65 $\pm$ 0.609 | 165.65 $\pm$ 0.609 | 165.65 $\pm$ 0.609 |
| Argument of Perihelion (DEG) | 101.5 $\pm$ 2.183 | 101.5 $\pm$ 2.183 | 101.7 $\pm$ 2.183 |
| Mean Anomaly (DEG) | 11.46 $\pm$ 0.981 | 11.45 $\pm$ 0.981 | 11.37 $\pm$ 0.981 |

2003GE42 Orbital Elements

</div>

The orbital elements above were calculated using the following three data points. Due to repeated cancellations of our observing sessions, we were only able to get three usable data sets. Additionally, our uncertainty comes from the error calculated in our Monte Carlo simulation (section [4.2](#monte-carlo-simulations)).

<div>

|  \# | Julian Date                | Right Ascension       | Declination           |
|----:|:---------------------------|:----------------------|:----------------------|
|   1 | 2459040.75978              | 19:29:49.52           | +29:18:31.2           |
|   2 | 2459048.67984              | 19:26:13.13           | +26:53:03.3           |
|   3 | 2459052.86491              | 19:24:28.89           | +25:16:04.6           |
|  \# | Earth-Sun Vector (x, y, z) |                       |                       |
|   1 | -3.170827862797996E-01     | 8.862697465599763E-01 | 3.841523410173576E-01 |
|   2 | -4.411498629605823E-01     | 8.400818479941701E-01 | 3.641367605292770E-01 |
|   3 | -5.037500434401407E-01     | 8.095802897885519E-01 | 3.509142496533396E-01 |

2003GE42 Orbital Elements Input 1

</div>

<div>

|  \# | Julian Date                | Right Ascension       | Declination           |
|----:|:---------------------------|:----------------------|:----------------------|
|   1 | 2459040.75978              | 19:29:49.52           | +29:18:31.2           |
|   2 | 2459048.67984              | 19:26:13.13           | +26:53:03.3           |
|   3 | 2459052.86456              | 19:24:28.87           | +25:15:47.7           |
|  \# | Earth-Sun Vector (x, y, z) |                       |                       |
|   1 | -3.170827862797996E-01     | 8.862697465599763E-01 | 3.841523410173576E-01 |
|   2 | -4.411498629605823E-01     | 8.400818479941701E-01 | 3.641367605292770E-01 |
|   3 | -5.036060567526686E-01     | 8.096569639595027E-01 | 3.509470161124316E-01 |

2003GE42 Orbital Elements Input 2

</div>

<div>

|  \# | Julian Date                | Right Ascension       | Declination           |
|----:|:---------------------------|:----------------------|:----------------------|
|   1 | 2459040.75978              | 19:29:49.52           | +29:18:31.2           |
|   2 | 2459048.67984              | 19:26:13.13           | +26:53:03.3           |
|   3 | 2459052.86456              | 19:24:28.40           | +25:17:31.9           |
|  \# | Earth-Sun Vector (x, y, z) |                       |                       |
|   1 | -3.170827862797996E-01     | 8.862697465599763E-01 | 3.841523410173576E-01 |
|   2 | -4.411498629605823E-01     | 8.400818479941701E-01 | 3.641367605292770E-01 |
|   3 | -5.036060567526686E-01     | 8.096569639595027E-01 | 3.509470161124316E-01 |

2003GE42 Orbital Elements Input 3

</div>

Additionally, the VPython visualizations of our asteroid (Section [5.1](#orbital-visualization)) display a plot of our asteroid’s orbit.

### Monte Carlo Simulations

<div>

|                                       |        |
|:--------------------------------------|-------:|
| Semimajor Axis (AU)                   | 0.0443 |
| Eccentricity                          | 0.0047 |
| Inclination (DEG)                     |  0.444 |
| Longitude of the Ascending Node (DEG) |  0.609 |
| Argument of Perihelion (DEG)          |  2.183 |
| Mean Anomaly (DEG)                    |  0.981 |

Uncertainty for the Orbital Elements from Monte Carlo

</div>

### Discussion

The orbital elements returned from JPL Horizons are displayed below:

<div>

|                                       |        |                     |
|:--------------------------------------|:-------|:--------------------|
| Semimajor Axis (AU)                   | 2.636  | 2.609 $\pm$ 0.0443  |
| Eccentricity                          | 0.3747 | 0.3718 $\pm$ 0.0047 |
| Inclination (DEG)                     | 27.27  | 27.74 $\pm$ 0.444   |
| Longitude of the Ascending Node (DEG) | 165.68 | 165.65 $\pm$ 0.609  |
| Argument of Perihelion (DEG)          | 101.2  | 101.7 $\pm$ 2.183   |
| Mean Anomaly (DEG)                    | 11.41  | 11.37 $\pm$ 0.981   |

2003GE42 Orbital Elements on July 18 (JPL/Observed)

</div>

Most of our data differed from the expected JPL Horizons values by less than $1$ percent. Most of the elements also fell within the bounds of error determined in the Monte Carlo simulations, so we cannot definitively improve on the orbital elements provided by JPL. However, the minor changes to 2003 GE42’s orbital elements can be explained due to several reasons, which are listed as follows:

- Although weak, the gravitational pull of various bodies over time causes the asteroid’s orbit to change. The JPL Horizons values were extrapolated from an observation made at 04:00 UTC, April 25, 2020. In this time, the asteroid’s orbit may have been measurably perturbed by Mars’ orbit.

- Our Method of Gauss calculations are ultimately approximations. This is because we used the Newton-Raphson method to estimate the roots of the Scalar Equation of Lagrange to $12$ decimal places. Since the roots were not exact, it is possible that our Method of Gauss code built up errors over time. Floating point errors may have also built up through the math operations in the code.

- The Yarkovsky effect may have also played a role in tweaking the asteroid’s orbit over time. The momentum of the photons from the sun that hit the asteroid over time may have applied a force large enough to slightly change the asteroid’s orbit in the five years since JPL Horizons’ last reported observation (Nancy Neal-Jones and Daniel Stolte 2012).

- Other minor effects which could have impacted our asteroid’s orbit include radiation pressure and the Poynting-Robertson Effect. Both of these effects will apply a maximum of 1N of force to our asteroid, but these effects may have a measurable effect after a significant amount of time (Klacka 1992).

## Extras

### Orbital Visualization

To visualize our asteroid, a Python program which took the six orbital elements of an object revolving around the Sun as input and returned a working visualization of the object’s $3$-dimensional orbit was coded. We used it to visualize the orbits of all the planets in the inner solar system, the orbit of 2003 GE42, and the orbits of Halley’s Comet and Comet NEOWISE as well.

Here are some v-Python visualizations, with captions indicating which objects are visualized.

![Earth in blue, Mars in red, and 2003 GE42 in orange](reports/source/Image/Asteroid-2003GE42.jpg)

Fig 1: Earth = Blue, Mars = Red, and Orange = 2003GE42

![A second view of the orbit visualization](reports/source/Image/Asteroid2-2003GE42.jpg)

Fig 2: Different perspective of Fig. 1

### Method of Laplace

The Method of Laplace is a simpler method for determining the orbital elements of an asteroid. It can work with orbits of all types (elliptical, circular, and hyperbolic), and with any number of observations. It does, however, give less accurate values initially, and is typically refined with differential corrections (Branham 2003).

Although the Method of Laplace works well for low-eccentricity orbits, it fails on Near-Earth asteroids, especially because they have small $\rho$. After running our observations through the Method of Laplace, and the results were:

<div>

|                                       |         |
|:--------------------------------------|--------:|
| Semimajor Axis (AU)                   |    3.76 |
| Eccentricity                          |    0.51 |
| Inclination (DEG)                     |   33.71 |
| Longitude of the Ascending Node (DEG) | 158.432 |
| Argument of Perihelion (DEG)          |  130.45 |

2003GE42 Orbital Elements from Method of Laplace

</div>

When tested on a separate test case, the Method of Laplace did converge to the correct approximate values. However, because 2003 GE42 is very fast and has a small $\rho$ value, it does not produce results that are comparable to those of the Method of Gauss.

## Reflection

The experience of working on this project has been both challenging and rewarding. The steep learning curve of the program motivated us all to work together as a group to keep up with the "firehose" of information, and we quickly learned to celebrate our differences, as well as our similarities. Interacting with students from all across the world, each with different personalities and perspectives, was truly an eye-opening experience for all of us. Every student brought their own unique talents and cultures to the program and complemented others in every possible way.

For our particular Observing Team (CUB 10), we also had to strategically divide up tasks based on our interests and skills. All three of us contributed equally to the Observing Requests, and Michelle Dong completed the data reduction, plate solving, and magnitude calculations. Anshul Guha programmed the orbital corrections code (although the final RMS of the corrected orbital elements was greater than that of the uncorrected orbital elements) and a VPython Visualization based on Dr. Aaron Bauer’s original code. Cole Bixby compiled the Minor Planet Center report for the group, which was sent to the Minor Planet Center’s database of asteroids in our solar system. He also used SAOImageDS9 to retrieve photos of the night sky in the area we expected our asteroid to be prior to observations. Overall, all three of us collaborated to help each other in completing the work.

One of the main challenges that our group faced was coordinating times to work on assignments together. With two of our observing members in New Jersey and one in China, it was difficult to find periods of time outside the Work-Play block to collaborate and complete assignments face-to-face over Zoom. Instead, we mainly relied on GroupMe to discuss our OD project. GroupMe also provided the added advantage of being able to contact other members of our group instantly, instead of having to decide on a specific time. To communicate with a wider group, we used Slack, which helped us to get in touch with all of our SSP-mates, as well as our faculty and TAs.

For collaborative assignments, our group utilized Google Docs, mainly for its multiple-user functionality. This was especially helpful in completing our Observing Requests. For the OD report itself, we attempted to use Papeeria; however, the program frequently failed to compile our text, so we ultimately switched to Overleaf instead. Since Overleaf only allowed two of us to edit a document, one of our team members used Google Docs, and we updated and edited accordingly.

For the Orbit Determination report, all of us worked equally. Michelle Dong was the most familiar with image reduction and observations, so she wrote section 2, and created the tables throughout the report. Michelle Dong and Anshul Guha also collaborated to write Sections 3 − 5 of the Final report, as well as the technical derivations of the Method of Gauss and Method of Laplace in the Appendix. Cole Bixby provided the base for sections 1, 6, and 7, with Anshul and Michelle reviewing and adding on to it. Cole Bixby also provided the citations for our final report.

## Acknowledgements

This research was supported by the University of Colorado-Boulder (CUB), New Mexico Tech (NMT), and the generous contributions of 60 years of SSP alumni. A big round of applause goes to Dr. Richard Bowdon, Gary Einhorn, and Amy Belote. We are also deeply indebted to our Academic Directors - Dr. Agnes Kim, Dr. Adam Rengstorf, Dr. Cassandra Fallscheer, Dr. William Anderson, and Dr. Aaron Bauer, who have helped us navigate the whole course through good humor and knowledge. Our deepest gratitude goes to our very caring, loving and supportive Mark Greenbrg and Barb Martinez. It was always a great comfort and relief to know that you were around and willing to help.

A special thanks goes out to Lizhou Sha, Claire Burch, Alberto Mosconi, Lili Houston, Katie Dunn, and Maria Remolina. You continue to be our inspiration and impetus. Our eternal gratitude also goes out to our guest speakers - Dr.Michael Hannawald, Dr.Nick Suntzeff, Dr.Larry Sverdrup, Dr.Nina Lanza, Richard Chuang, Dr.Hannah Kaplan, Blaise Aguera y Arcas, Dr. Eric Cornell, Dr. Fran Bagenal, and Dr.Allison Youngblood - for their continued encouragement and inspiring stories that ticked our curiosity and built our confidence. We can not express how surreal it was to be able to talk and ask questions to some of the most successful scientists in the world!

We offer our sincere appreciation to the admissions officers of Caltech, CU Boulder, Harvey Mudd, and MIT, for the learning opportunities they provided us during the College Round Table.

Our long-felt admiration goes out to all the CUB and NMT participants for their friendship, expertise, and time. Each and every one of us was willing to help with our struggles, and the community that we built together will carry on long after SSP 2020 ends.

Once again, thank you to everyone who made SSP 2020 possible.

Lastly, we’d like to thank our family members for catapulting us on this wonderful journey of science and for their unwavering belief in what we can achieve.

## Appendix

In this section, we show rigorous derivations of the formulas used in the Method of Gauss and the Method of Laplace.

### Preliminaries

#### Orbital Elements

The image reductions provide three values of right ascension, declination, and magnitude for the asteroid, at three separate times. The goal of the Orbital Determination is to take the raw data from the observations and calculate the six orbital elements of the asteroid. To determine the orbital elements, we primarily rely on the Method of Gauss, which takes three separate observations as inputs and outputs the $\vec{r}$ and $\dot{\vec{r}}$ vectors for the middle observation. These vectors can then be plugged into an ephemeris generator to return the six orbital elements semimajor axis $a$, eccentricity $e$, angle of inclination $i$, longitude of ascending node $\Omega$, argument of perihelion $\omega$, and mean anomaly $M$. The following table summarizes the range of possible values for each orbital element.

<div id="table3">

| Orbital elements                     |             range              |
|:-------------------------------------|:------------------------------:|
| Semimajor axis $a$                   |              N.A               |
| Eccentricity $e$                     |       (0, 1) for ellipse       |
| Inclination $i$                      | \[$0^{\circ}$, $180^{\circ}$\] |
| Longitude of ascending node $\Omega$ | \[$0^{\circ}$, $180^{\circ}$\] |
| Argument of perihelion $\omega$      | \[$0^{\circ}$, $360^{\circ}$\] |
| Mean anomaly $M$                     | \[$0^{\circ}$, $360^{\circ}$\] |

The Orbital Elements and Their Range

</div>

#### Units and the Constant $k$

To facilitate our calculations, we start with some variable transformations. The standard equation of motion is 

$$
\frac{\mathrm{d}^2 \vec{r}}{\mathrm{d}t^2} = -\mu \frac{\vec{r}}{r^3} \;\;\;\;\;\; \mu = G(M_{\bigodot} + m_2)
\tag{6}
$$

 where $M_{\bigodot}$ is the mass of the Sun and $m_2$ is the mass of the asteroid. Since the asteroid’s mass $m_2$ is negligible, we can adopt the constant $k = \sqrt{GM_{\bigodot}}$ and assume that $k^2 = \mu$. The value $k = 0.01720209895$ has been determined to a high degree of accuracy. In fact, it is known to a greater degree of accuracy than either of $G$ or $M_{\bigodot}$, so calculating $k$ from the formula $k = \sqrt{GM_{\bigodot}}$ is unnecessary.

We now attempt to eliminate $\mu$ from the standard equation of motion by adopting a new unit of time $\tau$, also known as Gaussian days. If we define $t = k\tau$, we get that 

$$
\mathrm{d}\tau^2 = k^2\mathrm{d}t^2.
\tag{7}
$$

 Thus, the standard equation of motion simplifies to 

$$
\frac{\mathrm{d}^2 \vec{r}}{\mathrm{d}\tau^2} = -\frac{\vec{r}}{r^3}
\tag{8}
$$

 due to a coordinate transformation.

#### The Newton-Raphson Method

The Newton-Raphson Method is an iterative process that finds the zeroes of any polynomial. The basic idea can be encapsulated in three steps:

1.  Pick a function $f(x)$ and a starting point $x_0$. The starting point should be relatively close to the actual root.

2.  Define a sequence $x_n$ given by the recursive relation 

$$
x_{n+1} = x_n-\frac{f(x_n)}{f'(x_n)}
$$

3.  Repeat step $2$ until $|x_{n+1}-x_n|$ is less than some predetermined tolerance limit.

We use the Newton-Raphson method in order to determine $\Delta E$ as part of the Method of Gauss. We also use it in the process of implementing the Scalar Equations of Lagrange to obtain initial values of $r_{2}$ and $\rho_{2}$.

<a id="appendix-method-of-gauss"></a>

### Method of Gauss

#### Definitions and Basic Quantities

For any asteroid, it is well-known that its orbital plane passes through the Sun. As a result, when we have three position vectors of the same asteroid $\vec{r_1}$, $\vec{r_2}$, and $\vec{r_3}$, we can express $r_2$ as a linear combination of $r_1$ and $r_3$: 

$$
\vec{r_2} = c_1(\vec{r_1}+c_3\vec{r_3}).
\tag{9}
$$

 Because the angular momentum vector is perpendicular to the orbital plane, the velocity vectors $\dot{\vec{r_1}}$, $\dot{\vec{r_2}}$, and $\dot{\vec{r_3}}$ are perpendicular to the angular momentum vector $\vec{h}$. Thus, we can express $\vec{r_1}$ and $\vec{r_3}$ as linear combinations of $\vec{r_2}$ and $\dot{\vec{r_2}}$: 

<a id="equation-r1fg"></a>

$$
\vec{r_1} = f_1\vec{r_2}+g_1\vec{r_2}
\tag{10}
$$

 

<a id="equation-r3fg"></a>

$$
\vec{r_3} = f_3\vec{r_2}+g_3\vec{r_2},
\tag{11}
$$

 which, when taken together, yield 

$$
\begin{aligned}
\vec{r_2} 
&= c_1\left(f_1\vec{r_2}+g_1\dot{\vec{r_2}}\right)+c_3\left(f_3\vec{r_2}+g_3\dot{\vec{r_2}}\right) \\
&= \vec{r_2}\left(c_1f_1+c_3f_3\right) + \dot{\vec{r_2}}\left(c_1g_1+c_3g_3\right).
\end{aligned}
\tag{12}
$$

Combining the same terms and equating the coefficients of $\vec{r_2}$ and $\dot{\vec{r_2}}$ in the above expression, we get: 

$$
\begin{aligned}
c_{1}f_{1}+c_{3}f_{3} &=1 \\
c_{1} g_{1}+c_{3} g_{3} &=0,
\end{aligned}
\tag{13}
$$

which can be rearranged to give 

<a id="equation-fgc"></a>

$$
\begin{aligned}
c_{1} = \frac{g_{3}}{f_{1} g_{3}-g_{1} f_{3}} \\
c_{3} = \frac{-g_{1}}{f_{1} g_{3}-g_{1} f_{3}}
\end{aligned}
\tag{14}
$$

Now, consider the vectors $\dot{\vec{r_1}}$, $\dot{\vec{r_2}}$, $\dot{\vec{r_3}}$. Since they also all lie in the orbital plane, $\dot{\vec{r_2}}$ can be written as a linear combination of $\dot{\vec{r_1}}$ and $\dot{\vec{r_3}}$ in the following way:

<a id="equation-fgd"></a>

$$
\begin{aligned}
\dot{\vec{r_2}} &=d_{1} \vec{r}_{1}+d_{3} \vec{r}_{3} \\
\text { where } d_{1} &=\frac{-f_{3}}{f_{1} g_{3}-f_{3} g_{1}} \\
\text { and } d_{3} &=\frac{f_{1}}{f_{1} g_{3}-f_{3} g_{1}}
\end{aligned}
\tag{15}
$$

.

#### Scalar Equation of Lagrange

Ultimately, the Method of Gauss requires us to iteratively apply a process until the values of $r_2$ and $\rho_2$ converge. However, if the initial values of ${r_2}$ and $\vec{\rho_2}$ are too far from the actual values, the iterations may not converge at all. The idea on the Scalar Equation of Lagrange is to estimate values for $r_2$ and $\rho_2$ ahead of time, so that our iteration does not fail.

First, we observe that 

$$
f_1g_3 - f_3g_1 = \tau - \frac{\mu{\tau}^3}{6r_2^3}
\tag{16}
$$

 Making the substitutions $\tau = {\tau}_3 - {\tau}_1$, and $u_2 = \frac{\mu}{r_2^3}$ and it gives the following formulas for $c_1$ and $c_3$:\

$$
\begin{aligned}
    c_1 &\approx \frac{\tau_3}{\tau}\left(1 + \frac{u_2}{6}\left({\tau}^2 - {\tau}_3^2\right)\right)\\
    c_3 &\approx -\frac{\tau_1}{\tau}\left(1 + \frac{u_2^2}{6}\left(\tau^2 - \tau_1^2\right)\right)
    \end{aligned}
\tag{17}
$$

To make the last two equations more manageable, we let 

$$
\begin{aligned}
    A_1 &= \frac{\tau_3}{\tau}, B_1 = \frac{A_1}{6}(\tau^2 - \tau_3^2), \\
    A_3 &= -\frac{\tau_1}{\tau}, B_3 = \frac{A_3}{6}(\tau^2 - \tau_1^2)
\end{aligned}
\tag{18}
$$

 which gives us 

$$
\begin{aligned}
    c_1 &\approx A_1 + u_2B_1 \\
    c_3 &\approx A_3 + u_2B_3
\end{aligned}
\tag{19}
$$

Now, eq.([32](#equation-rho))gives 

$$
\rho_{2} =\frac{c_{1} D_{21}+c_{2} D_{22}+c_{3} D_{23}}{c_{2} D_{0}}
\tag{20}
$$

 which simplifies to 

$$
\rho_2 = \frac{(A_1+u_2B_1)D_{21} - D_{22} + (A_3 + u_2B_3)D_{23}}{-D_{o}}
\tag{21}
$$

 Next, consider the fact that 

$$
\begin{aligned}
        &\vec{r_2} = \vec{\rho_2} - \vec{R_2}\\
        \implies &\vec{r_2} \cdot \vec{r_2} =(\vec{\rho_2} - \vec{R_2}) \cdot (\vec{\rho_2} - \vec{R_2})\\
        \implies &r_2^2 = \rho_2^2 + R_2^2 - 2\vec{\rho_2} \cdot \vec{R_2}\\
        \implies &r_2^2 = \rho_2^2 + E\rho_2 + F\\
    \end{aligned}
\tag{22}
$$

 where $E = -2(\hat{\rho_2} \cdot \vec{R})$ and $F = R_2^2$. At this point, we have two equations: 

$$
\begin{aligned}
    \rho_2 &= A + \frac{{\mu}B}{r_2^3} \\
    r_2^2 &= \rho_2^2 + E\rho_2 + F
\end{aligned}
\tag{23}
$$

 Plugging the first equation in for $\rho_2$ into the second equation and clearing denominators eventually results in an $8^{th}$ degree polynomial in $r_2$ of the form 

$$
r_2^8 + ar_2^6 + br_2^3 + c = 0
\tag{24}
$$

with $a = -(A^2 + AE + F)$, $b = -\mu (2AB+BE)$, and $c = -{\mu}^2B^2$. Solving this polynomial equation using either the Newton-Raphson Method or a polynomial root-finder gives us an estimate of $r_2$. These estimates can be plugged into 

$$
\rho_2 = A + \frac{{\mu}B}{r_2^3}
\tag{25}
$$

In the case where the Scalar Equation of Lagrange returns more than one positive root $r_2$ that also has a positive corresponding $\rho_2$, we have to test all the possible combinations of roots and rhos with the Method of Gauss and select the final answers that make the most physical sense for our own asteroid.

#### f and g series

After deriving the initial magnitude of earth-asteroid vector of middle observation $r_2$, we can get the truncated second order f and g series along with known $\tau$: 

$$
f_{i}=1-\frac{\mu}{2 r_{2}^{3}} \tau_{i}^{2}
\tag{26}
$$

 and 

$$
g_{i}=\tau_{i}-\frac{\mu}{6 r_{2}^{3}} \tau_{i}^{3},
\tag{27}
$$

 $c_1$ ,$c_3$ from known $u_2 = \frac{\mu}{r_2^{3}}$: 

<a id="equation-equation-c1-c3-for-the-first-step"></a>

$$
c_1 \approx \frac{\tau_3 - \frac{u_2 \tau_3^{3}}{6}}{\tau - \frac{u_2 \tau^{3}}{6}}
\approx \frac{\tau_3}{\tau} (1 + \frac{u_2}{6}(\tau^{2} - \tau_3^{2}) ),
\tag{28}
$$

 

$$
c_3 \approx \frac{-\tau_1 - \frac{u_2 \tau_3^{1}}{6}}{\tau - \frac{u_2 \tau^{3}}{6}}
\approx \frac{-\tau_1}{\tau} (1 + \frac{u_2}{6}(\tau^{2} - \tau_1^{2}) ),
\tag{29}
$$

 and $d_1$, $d_3$ from f and g series: 

<a id="equation-equation-d1-d3"></a>

$$
\begin{aligned}
d_{1} &=\frac{-f_{3}}{f_{1} g_{3}-f_{3} g_{1}} \\
d_{3} &=\frac{f_{1}}{f_{1} g_{3}-f_{3} g_{1}}. 
\end{aligned}
\tag{30}
$$

 With $c_1$ and $c_3$, we can get

<a id="equation-equation-rho-from-c-and-d"></a>

$$
\begin{aligned}
\rho_{1} &=\frac{c_{1} D_{11}+c_{2} D_{12}+c_{3} D_{13}}{c_{1} D_{o}} \\
\rho_{2} &=\frac{c_{1} D_{21}+c_{2} D_{22}+c_{3} D_{23}}{c_{2} D_{o}} \\
\rho_{3} &=\frac{c_{1} D_{31}+c_{2} D_{32}+c_{3} D_{33}}{c_{3} D_{o}},
\end{aligned}
\tag{31}
$$

 which then allows us to compute 

<a id="equation-rho"></a>

$$
\begin{aligned}
\vec{\rho_{1}} &= \hat{\rho_{1}} \cdot \rho_{1} \\
\vec{\rho_{2}} &= \hat{\rho_{2}} \cdot \rho_{2} \\
\vec{\rho_{3}} &= \hat{\rho_{3}} \cdot \rho_{3},
\end{aligned}
\tag{32}
$$

 and thus get 

$$
\begin{aligned}
\vec{r_1} &= \vec{\rho_{1}} - \vec{R_1} \\
\vec{r_2} &= \vec{\rho_{2}} - \vec{R_2} \\
\vec{r_3} &= \vec{\rho_{3}} - \vec{R_3}.
\end{aligned}
\tag{33}
$$

 As 

$$
\dot{\vec{r_2}} =d_{1} \vec{r}_{1}+d_{3} \vec{r}_{3},
\tag{34}
$$

 we now have $\vec{r_2}$ and $\dot{\vec{r_2}}$.

There are two possible methods of determining the true magnitude of the earth-asteroid vector $r_2$ after getting the initial set of $\vec{r_2}$ and $\dot{\vec{r_2}}$. One is switching to use the f and g functions which will be discussed in the later subsection. The other is continuing to use f and g series, but using the one to the third or fourth order instead of the truncated one to the second order as we have $\dot{\vec{r_2}}$ this time. To get a more accurate value, we use f and g series expansion to the fourth order: 

$$
\begin{array}{l}
f_{i}=1-\frac{\mu}{2 r_{2}^{3}} \tau_{i}^{2}+\frac{\mu\left(\vec{r}_{2} \cdot \dot{\vec{r}}_{2}\right)}{2 r_{2}^{5}} \tau_{i}^{3}+\ldots \\
g_{i}=\tau_{i}-\frac{\mu}{6 r_{2}^{3}} \tau_{i}^{3}+\ldots
\end{array}
\tag{35}
$$

 And instead of the truncated $c_1$ and $c_3$, we can get a more accurate value with the f and g series to the fourth order 

$$
c_{1}=\frac{g_{3}}{f_{1} g_{3}-g_{1} f_{3}}
\tag{36}
$$

 

$$
\text { and } 
c_{3}=\frac{-g_{1}}{f_{1} g_{3}-g_{1} f_{3}}.
\tag{37}
$$

 Next, we can get and $d_1$, $d_3$ from f and g series according to eq.([30](#equation-equation-d1-d3)), $\rho_1$, $\rho_2$, and $\rho_3$ according to eq.([31](#equation-equation-rho-from-c-and-d)), and $\dot{\vec{{r_2}}}$ according to eq.([32](#equation-rho)), as they only depend on constant variables from observations and JPL-Horizons, and the f and g series. With $\tau_1$, $\tau_3$, new $\vec{r_2}$, and new $\dot{\vec{{r_2}}}$, we can attain a new f and g series expansion and we can proceed with the same procedures until the change in $\vec{r_2}$, $\vec{\rho_2}$, $r_2$, or ${\rho_2}$ is very small (to around $10^{-12}$). At that point, we can exit the loop and get a much closer $\vec{r_2}$ and $\dot{\vec{{r_2}}}$ compared to their real value. Thereupon, we can calculate the six orbital elements with the improved $\vec{r_2}$ and $\dot{\vec{{r_2}}}$.

#### f and g functions

After the first pass with f and g series, we have a new $\vec{r_2}$ and new $\dot{\vec{{r_2}}}$, which as the to calculate six orbital elements $\vec{r_2}$, $\dot{\vec{{r_2}}}$, and $\tau$s are the only necessary variables. We can obtain our initial six orbital elements, which are not yet accurate.

From 

$$
\vec{r}_{1}=f_{1} \vec{r}_{2}+g_{1} \dot{\vec{r}}_{2}
\tag{38}
$$

 and 

$$
\vec{r}_{3}=f_{3} \vec{r}_{2}+g_{3} \dot{\vec{r}}_{2},
\tag{39}
$$

 and by converting them into the Cartesian coordinates, we get 

<a id="equation-equation-xe-ye"></a>

$$
\begin{aligned}
x_{e} &=f x_{e 2}+g \dot{x}_{e 2} \\
y_{e} &=f y_{e 2}+g \dot{y}_{e 2}.
\end{aligned}
\tag{40}
$$

 As the true anomaly $\nu$ is the angle between the Perihelion vector $\vec{P}$ and the sun-asteroid vector $\vec{r}$, 

$$
\begin{aligned}
x_{e} &= r \cos\nu = a (\cos E - e) \\
y_{e} &= r \sin \nu = a \sqrt{1 - e^{2}} \sin E,
\end{aligned}
\tag{41}
$$

 where $a$ is the semimajor axis, $e$ is the eccentricity, and $E$ is the eccentric anomaly. To derive $f_i$ and $g_i$, we convert eq.([40](#equation-equation-xe-ye)) to 

<a id="equation-fgfunc1"></a>

$$
x_{e}\dot{y}_{e 2} 
=f x_{e 2}\dot{y}_{e 2}+g \dot{x}_{e 2}\dot{y}_{e 2}
\tag{42}
$$

 

<a id="equation-fgfunc2"></a>

$$
y_{e}\dot{x}_{e 2} 
=f y_{e 2}\dot{x}_{e 2}+g \dot{y}_{e 2}\dot{x}_{e 2}.
\tag{43}
$$

 and 

<a id="equation-fgfunc3"></a>

$$
x_{e}y_{e 2}
=f x_{e 2}y_{e 2}+g \dot{x}_{e 2}y_{e 2}
\tag{44}
$$

 

<a id="equation-fgfunc4"></a>

$$
y_{e}x_{e 2} 
=f y_{e 2}x_{e 2}+g \dot{y}_{e 2}x_{e 2}.
\tag{45}
$$

 Subtracting eq.([43](#equation-fgfunc2)) from eq.([42](#equation-fgfunc1)) and subtracting eq.([45](#equation-fgfunc4)) from eq.([44](#equation-fgfunc3)), we get 

$$
\begin{aligned}
f_{i}&=\frac{x_{i} \dot{y}_{2}-y_{i} \dot{x}_{2}}{x_{2} \dot{y}_{2}-y_{2} \dot{x}_{2}}\\
g_{i}&=\frac{y_{i} x_{2}-x_{i} y_{2}}{x_{2} \dot{y}_{2}-y_{2} \dot{x}_{2}}.
\end{aligned}
\tag{46}
$$

 From 

$$
\begin{aligned}
x_{e} &= r \cos\nu = a (\cos E - e) \\
y_{e} &= r \sin \nu = a \sqrt{1 - e^{2}} \sin E,
\end{aligned}
\tag{47}
$$

 we get 

$$
\begin{aligned}
\dot{x_{e}} &= -a \sin (E) \dot{E} \\
\dot{y_{e}} &= a \sqrt{1 - e^{2}} \cos(E)\dot{E},
\end{aligned}
\tag{48}
$$

 and, as 

$$
\dot{E} = \frac{dE}{dt} = \frac{\sqrt{\mu a}}{a r},
\tag{49}
$$

 

$$
n = \sqrt{\frac{\mu}{a^{3}}} = \frac{h}{a^{2} \sqrt{1 - e^{2}}},
\tag{50}
$$

 and 

$$
x_{2} \dot{y}_{2}-y_{2} \dot{x}_{2} = h,
\tag{51}
$$

 along with the Kepler’s equation, we get 

$$
\begin{aligned}
f_i &= \frac{a (\cos E_i - e) \cdot a \sqrt{1 - e^{2}} \cos(E_2)\cdot \frac{\sqrt{\mu a}}{a r_2} - a \sqrt{1 - e^{2}} \sin E_i \cdot a \sin (E_2) \cdot \frac{\sqrt{\mu a}}{a r_2}}{h} \\
& = \frac{a^{2}}{h} \cdot \dot{E_2} \sqrt{1 - e^{2}}
[(\cos E_i - e) \cos E_2 + \sin E_i \sin E_2]\\
& = \frac{a}{r_2}[cos(E_i - E_2) - ecos(E_2)]\\
& = \frac{a}{r_2}[cos(E_i - E_2) - (1 - \frac{a}{r_2})]\\
& = 1 - \frac{a}{r_2}[1 - \cos (E_i - E_2)]\\
& = 1-\frac{a}{r_{2}}\left[1-\cos \Delta E_{i}\right]\\
\end{aligned}
\tag{52}
$$

 and 

$$
\begin{aligned}
g_i &= \frac{a \sqrt{1 - e^{2}} \sin E_i \cdot a (\cos E_2 - e) - a (\cos E_i - e) \cdot a \sqrt{1 - e^{2}} \sin E_2}{h}\\
& =  \frac{a^{2}}{h} \sqrt{1 - e^{2}}[\sin E_i (\cos E_2 - e) - (\cos E_i - e)\sin E_2]\\
& =  \frac{a^{2}}{\sqrt{\mu a (1 - e^{2})}} \sqrt{1 - e^{2}}[\sin E_i (\cos E_2 - e) - (\cos E_i - e)\sin E_2]\\
& = \sqrt{\frac{a^{3}}{\mu}} \cdot \sqrt{1 - e^{2}}[\sin E_i (\cos E_2 - e) - (\cos E_i - e)\sin E_2]\\
& = \frac{1}{n} [\sin E_i (\cos E_2 - E) - (\cos E_i - e) \sin E_2]\\
& = \tau_{i}+\frac{1}{n}\left[\sin \Delta E_{i}-\Delta E_{i}\right].\\
\end{aligned}
\tag{53}
$$

 From the derieved equation, 

<a id="equation-f-function"></a>

$$
f_{i}=1-\frac{a}{r_{2}}\left[1-\cos \Delta E_{i}\right]
\tag{54}
$$

 

<a id="equation-g-function"></a>

$$
g_{i}=\tau_{i}+\frac{1}{n}\left[\sin \Delta E_{i}-\Delta E_{i}\right],
\tag{55}
$$

 $\Delta E_{i}$ should be obtained first. According to Kepler equation, we have 

$$
\begin{aligned}
n(t_i - \tau) &= E_i - e\sin E_i \\
n(t_2 - \tau) &= E_2 - e\sin E_2 \implies\\ 
n(t_i - t_2) &= E_i - E_2 - e\sin E_i + e\sin E_2 \implies\\ 
n(t_i - t_2) & = E_i - E_2 - e\sin(E_2 + \Delta E_i) + e \sin E_2 \implies\\ 
n \Delta t &= \Delta E_i - e \cos E_2 \sin \Delta E_i + e \sin E_2 (1 - \cos \Delta E_i).
\end{aligned}
\tag{56}
$$

 To get our true $\Delta E_i$, we employ Newton-Raphson method.Here, let $x = \Delta E_i,$ 

$$
\begin{aligned}
e \cos E_2 &= 1 - \frac{r_2}{a}\\
e \sin E_2 &= \frac{ \vec{r_2} \cdot \dot\vec{{r_2}}}{n a^{2}},\\
\end{aligned}
\tag{57}
$$

 we have 

$$
f(x) = x - (1 - \frac{r_2}{a}) \sin x + \frac{ \vec{r_2} \cdot \dot\vec{{r_2}}}{n a^{2}} (1 - \cos x) - n \Delta t
\tag{58}
$$

 

$$
f'(x) = 1 - (1 - \frac{r_2}{a}) \cos x + \frac{ \vec{r_2} \cdot \dot\vec{{r_2}}}{n a^{2}} \sin x.
\tag{59}
$$

 Before enter the iterations, we need to decide our initial $x$ value. When $e \leq 1$, $x_0 = n \Delta t$ is chosen. Otherwise, 

$$
x_0 = n \Delta t \pm 0.85 e - \frac{ \vec{r_2} \cdot \dot\vec{{r_2}}}{n a^{2}}
\tag{60}
$$

 where the \[$\pm$\] matches the sign of 

$$
[\frac{ \vec{r_2} \cdot \dot{\vec{r_2}}}{n a^{2}} \cos(n \Delta t - \frac{ \vec{r_2} \cdot \dot {\vec{r_2}}}{n a^{2}}) + (1 - \frac{r_2}{a}) \sin(n \Delta t - \frac{ \vec{r_2} \cdot \dot\vec{{r_2}}}{n a^{2}})]
\tag{61}
$$

 When the change in x approaches to zero (or $10^{-12}$ in our case, when $\Delta E_i = x$), and we exit the loop. Adopting this $\Delta E_i$ to eq.([54](#equation-f-function)) and eq.([55](#equation-g-function)), we have a more accurate new $\vec{r_2}$ and $\dot{\vec{r_2}}$.

### Orbital Elements from $\vec{r}$ and $\dot{\vec{r}}$

Once we figure out values of $\vec{r}$ and $\dot{vec{r}}$, we can use standard formulas in order to find the six orbital elements of our asteroid.

#### Angular Momentum and Perihelion Vector

Once we have our $\vec{r}$ and $\dot{\vec{v}}$ vectors, we are able to deduce each of the orbital elements. However, a preliminary to determining the actual elements, we calculate the angular momentum vector $\vec{h}$ and the perihelion vector $\vec{P}$.

The general idea of the vector $\vec{h}$ is that since the asteroid will always move along a single plane, the vectors $\vec{r}$ and $\dot{\vec{v}}$ will always lie on the orbital plane as well. This means that their cross product will be perpendicular to the orbital plane. Since the angular momentum vector is known to be perpendicular to both the $\vec{r}$ and $\dot{\vec{r}}$ vectors, $\vec{h}$ is an important invariant that allows us to pin down the location of the asteroid. We know the angular momentum $\vec{h}$ is constant because 

$$
\frac{d}{d t}(\vec{h})=\frac{d}{d t}(\vec{r} \times \dot{\vec{r}})=(\dot{\vec{r}} \times \dot{\vec{r}})+(\vec{r} \times \ddot{\vec{r}})=\vec{r} \times \ddot{\vec{r}}
\tag{62}
$$

 and 

$$
\vec{r} \times \ddot{\vec{r}}=\vec{r} \times\left(-\mu \frac{\vec{r}}{r^{3}}\right)=-\mu\left(\frac{\vec{r} \times \vec{r}}{r^{3}}\right)=0,
\tag{63}
$$

 and thus 

$$
\vec{h}=(\vec{r} \times \dot{\vec{r}})=c
\tag{64}
$$

 where c is a constant.

In the following sections, we utilize the notation $h_x$, $h_y$, and $h_z$ to represent the magnitude of $\vec{h}$ in the x, y, and z-directions.

The vector $\vec{h}$ also allows us to find the perihelion vector $\vec{P}$, a vector that points from the Sun towards the point of the asteroid’s perihelion, as 

$$
\begin{aligned}
\vec{h} \times \ddot{\vec{r}} &=\vec{h} \times\left(-\mu \frac{\vec{r}}{r^{3}}\right) \\
&=-\left(\frac{\mu}{r^{3}}\right) \vec{h} \times \vec{r} \\
&=-\left(\frac{\mu}{r^{3}}\right)(\vec{r} \times \dot{\vec{r}}) \times \vec{r} \\
&=-\left(\frac{\mu}{r^{3}}\right)[(\vec{r} \cdot \vec{r}) \dot{\vec{r}}-(\vec{r} \cdot \dot{\vec{r}}) \vec{r}]\\
&=-\frac{\mu}{r^{3}}\left(r^{2} \dot{\vec{r}}-r \dot{r} \vec{r}\right) \\
&=-\mu \left(\frac{r \vec{r}-\vec{r} \dot{r}}{r^{2}}\right) \\
&=-\mu \frac{d}{d t}\left(\frac{\vec{r}}{r}\right) \\
&=-\mu \frac{d \hat{r}}{d t}.
\end{aligned}
\tag{65}
$$

 By integrating the equation above with respect to time, we get 

$$
\vec{h} \times \dot{\vec{r}}=-(\mu \hat{r}+\vec{P}).
\tag{66}
$$

 And thus, the perihelion vector can be calculated as 

$$
\vec{P} = -\vec{h} \times \dot{\vec{r}}-\hat{r},
\tag{67}
$$

 where $\hat{r}$ is the unit vector in the direction of $\vec{r}$.

#### Semimajor Axis

The next step in determining the orbital elements is to calculate the semimajor axis. To do so, we use the Vis-Viva Equation, which states that

$$
v^2 = \frac{2}{r} - \frac{1}{a}
\tag{68}
$$

where $v = \dot{\vec{r}} \cdot \dot{\vec{r}}$ is the velocity of the asteroid and $r = \sqrt{\vec{r} \cdot \vec{r}}$ is its distance from the Sun.

#### Eccentricity

Performing vector manipulations on the equation $\vec{P} = -\vec{h} \times \dot{\vec{r}}-\hat{r}$ gives us the well-known equation 

$$
\frac{h^2}{r} = 1+ P\cos{\nu} \implies r = \frac{h^2}{1+P\cos{\nu}} = \frac{a(1-e^2)}{1+e\cos{\nu}},
$$

 where the last equation represents the polar form of an ellipse ($e$ = eccentricity, $a$ = semimajor axis). Equating the numerator and denominator, we obtain

$$
h^2 = a(1-e^2) \implies e = \sqrt{1-\frac{h^2}{a}}
\tag{69}
$$

In addition, we also obtain the equality $|P| = e$.

#### Inclination

The inclination is the angle between the ecliptic plane and the orbital plane of the asteroid at its ascending node. To obtain equations for this, we can turn to the $\vec{h}$ vector, which is perpendicular to the orbital plane. Thus, performing some right-angle trigonometry, we obtain the equation 

$$
\tan(i) = {\frac{\sqrt{h_x^2+h_y^2}}{h_z}}
$$

 Note that $0^{\circ} < i < 180^{\circ}$; therefore the value of $\tan{i}$ is sufficient to uniquely determine $i$.

#### Longitude of Ascending Node

The Longitude of Ascending Node can be expressed in two different ways in terms of its inclination. They are:

$$
\begin{array}{l}
\sin \Omega=\frac{h_{x}}{h \sin i} \\
\cos \Omega=-\frac{h_{y}}{h \sin i}.
\end{array}
\tag{70}
$$

These two equations can be solved simultaneously to return one angle between $0^{\circ}$ and $360^{\circ}$.

#### Argument of Perihelion

To calculate the argument of perihelion $\omega$, we write $\omega = U - \nu$, where $U$ is the angle between the ascending node and asteroid itself, and the true anomaly $\nu$ is the angle between the ascending node and the point of perihelion.

Doing some vector manipulations involving $\hat{n}$, we can obtain two equations for $\cos{U}$ and $\sin{U}$ respectively:

$$
\cos U=\frac{r_x \cos \Omega+r_y \sin \Omega}{r}.
\tag{71}
$$

 

$$
\sin U=\frac{z}{r \sin i}.
\tag{72}
$$

Together, these two equations allow us to calculate the value of $U$ without ambiguity. Afterward, more vector manipulations yield

$$
\sin{\nu} = \frac{a(1-e^2)}{eh}\frac{\vec{r} \cdot \dot{\vec{r}}}{r}
$$

 

$$
\cos{\nu} = \frac{1}{e}\left(\frac{a(1-e^2)}{r}-1\right)
$$

.

These two equations determine $\nu$ exactly. Finally, $\omega$ can be calculated from $U-\nu$, taking modulo $360$ if necessary.

#### Mean Anomaly

To determine the mean anomaly, we first solve for the eccentric anomaly, which is the angle obtained by projecting the path of the asteroid into a circle using a vertical stretch. To find the eccentric anomaly, we start with a well-known equation that follows from the definition of an ellipse and trigonometry:

$$
r = a(1-e\cos{E}) \implies \cos{E} = \frac{1}{e}(1-\frac{r}{a})
$$

The mean anomaly $M$ is simply defined to be equal to $E-e\sin{E}$. The Mean Anomaly is actually proportional to the amount of area the asteroid sweeps out since the time of last Perihelion (Finch, S. R. 2000). Due to Kepler’s laws, this means that the mean anomaly changes linearly, which allows us to write an alternative equation:

$$
\Delta M = \sqrt{\frac{\mu}{a^3}}\cdot\Delta \tau
$$

 where $\tau$ is a unit of time (Gaussian days) designed to force $\mu = GM_{Sun} = 1$. (As an aside, $n = \sqrt{\frac{\mu}{a^3}}$ is known as the mean angular motion. It reflects Kepler’s Third Law, which states that the square of the period of any orbit is proportional to the cube of the semimajor axis.)

### Method of Laplace

Like the Method of Gauss, the Method of Laplace takes in three observations and their corresponding Sun Vectors and outputs $\vec{r_2}$ and $\dot{\vec{r_2}}$. However, the Method of Laplace also takes $\dot{\vec{R_2}}$ as an input as well as the constant 

$$
\frac{M_{Earth+Moon}}{M_{Sun}} = \frac{1}{328900.5}
\tag{73}
$$

The usage of extra constants, as well as the application of a truncated Taylor series early in the Method of Laplace makes it less accurate in predicting orbital elements than the Method of Gauss.

The Method of Laplace starts by considering the Taylor expansions with respect to $\tau$ of $\hat{\rho_1}-\hat{\rho_2}$ and $\hat{\rho_3}-\hat{\rho_2}$, and truncates each Taylor expansion after two terms. Treating the two resulting equations as a system of equations allows us to solve for $\dot{\hat{\rho}}$ and $\ddot{\hat{\rho}}$, and ultimately results in the following two equations: 

$$
\begin{aligned}
        \dot{\hat{\rho_2}} &= \frac{{\tau_3}^2(\hat{\rho_1}-\hat{\rho_2}) - {\tau_1}^2(\hat{\rho_3}-\hat{\rho_2})}{\tau_1\tau_2\tau_3}\\
        \ddot{\hat{\rho_2}} &= -2\frac{{\tau_3}(\hat{\rho_1}-\hat{\rho_2}) - {\tau_1}(\hat{\rho_3}-\hat{\rho_2})}{\tau_1\tau_2\tau_3}
    \end{aligned}
\tag{74}
$$

 (where $\tau_1 = t_3 - t_2$, $\tau_2 = t_3 - t_1$, and $\tau_3 = t_1 - t_2$)

Thus, we can calculate $\dot{\hat{\rho_2}}$ and $\ddot{\hat{\rho_2}}$ directly from the inputs to our function. The next step in Method of Lagrange is to solve for $r_2$ and $\rho_2$

To solve for $r_2$ and $\rho_2$, we require two equations; one which takes $r_2$ as an input and returns $\rho_2$, and one which takes $\rho_2$ as an input and outputs $r_2$. One of the two equations which relate these two constants is the following:

$$
\rho_2 = \frac{A}{{r_2}^3}-B
\tag{75}
$$

 where 

$$
A = \frac{\hat{\rho_2}\times\dot{\hat{\rho_2}\cdot\vec{R_2}}}{\hat{\rho_2}\times\dot{\hat{\rho_2}\cdot\ddot{\hat{\rho_2}}}}
\tag{76}
$$

 and 

$$
B = \left(\frac{1+\frac{1}{328900.5}}{R_2^3}\right)A
\tag{77}
$$

 The other equation involving $\rho_2$ and $r_2$ is 

$$
r_2^2 = \rho_2^2 + R_2^2 -2\rho_2(\hat{\rho_2}\cdot\hat{R_2})
\tag{78}
$$

 which is just the result of expanding out the equality 

$$
\vec{r_2}\cdot\vec{r_2} = (\vec{\rho_2} - \vec{R_2}) \cdot (\vec{\rho_2} - \vec{R_2})
\tag{79}
$$

 Note that $\hat{\rho_2}$, $\dot{\hat{\rho_2}}$, $\ddot{\hat{\rho_2}}$, $\vec{R_2}$ are all constants, so the above two equations really only do depend on $\rho_2$ and $r_2$. Thus, we can iterate between the two equations to find the exact values of $\rho_2$ and $r_2$ in the following way:

1.  Pick a value for $r_1$.

2.  Obtain $\rho_2$ from $\rho_2 = \frac{A}{r_2^3} - B$

3.  Obtain $r_2$ from $r_2^2 = \rho_2^2 + R_2^2 - 2\rho_2(\hat{\rho_2}\cdot\vec{R_2})$

4.  Repeat steps 2 and 3 until both $\rho_2$ and $r_2$ converge to some value.

Once we obtain $r_2$ and $\rho_2$, we can calculate $\dot{\rho_2}$ using the following equation: 

$$
\dot{\rho_2} = -\frac{1}{2}\left(\frac{1}{r_2^3} - \frac{1+\frac{1}{328900.5}}{R_2^3}\right)\left[\frac{\hat{\rho_2} \times  \ddot{\hat{\rho_2}}\cdot\vec{R_2}}{\hat{\rho_2} \times \dot{\hat{\rho_2}} \cdot \ddot{\hat{\rho_2}}}\right]
\tag{80}
$$

 Finally, $\vec{r_2}$ and $\dot{\vec{r_2}}$ can be determined from 

$$
\begin{aligned}
        \vec{r_2} &= \rho_2\hat{\rho_2} - \vec{R_2}\\
        \dot{\vec{r_2}} &= \dot{\rho_2}\hat{\rho_2} + \rho_2\dot{\hat{\rho_2}} - \dot{\vec{R_2}}
    \end{aligned}
\tag{81}
$$

 where $\vec{R_2}$ and $\dot{\vec{R_2}}$ are both determined from JPL Horizons.\

## Raw Data/MPC report

<div>

<table>
<caption>2003GE42 Magnitude Determination Table</caption>
<thead>
<tr>
<th style="text-align: left;">Date</th>
<th style="text-align: left;">Set</th>
<th style="text-align: left;">Catalog</th>
<th style="text-align: left;">Star Source-Sky</th>
<th style="text-align: left;">Star rmag</th>
<th style="text-align: left;">Ast Source-Sky</th>
<th style="text-align: left;">Ast rmag</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">July 2</td>
<td style="text-align: right;">2</td>
<td style="text-align: left;">UCAC4</td>
<td style="text-align: right;">69085.539265</td>
<td style="text-align: right;">14.092</td>
<td style="text-align: right;">8693.625581</td>
<td style="text-align: right;">16.34246555</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">61478.958205</td>
<td style="text-align: right;">13.986</td>
<td style="text-align: right;">8693.625581</td>
<td style="text-align: right;">16.10981392</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">59189.209408</td>
<td style="text-align: right;">14.043</td>
<td style="text-align: right;">8693.625581</td>
<td style="text-align: right;">16.12560402</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">117445.586902</td>
<td style="text-align: right;">13.469</td>
<td style="text-align: right;">8693.625581</td>
<td style="text-align: right;">16.29558943</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid rmag:</td>
<td style="text-align: right;">16.21836823</td>
</tr>
<tr>
<td style="text-align: left;">July 10</td>
<td style="text-align: right;">2</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: right;">458146.244207</td>
<td style="text-align: right;">13.800</td>
<td style="text-align: right;">33776.85539</td>
<td style="text-align: right;">16.63096229</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">204660.255582</td>
<td style="text-align: right;">14.830</td>
<td style="text-align: right;">33776.85539</td>
<td style="text-align: right;">16.78603574</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">395981.772115</td>
<td style="text-align: right;">14.250</td>
<td style="text-align: right;">33776.85539</td>
<td style="text-align: right;">16.92263995</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">56516.546113</td>
<td style="text-align: right;">16.000</td>
<td style="text-align: right;">33776.85539</td>
<td style="text-align: right;">16.558891</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">35275.322357</td>
<td style="text-align: right;">16.290</td>
<td style="text-align: right;">33776.85539</td>
<td style="text-align: right;">16.33712944</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">100872.548929</td>
<td style="text-align: right;">15.250</td>
<td style="text-align: right;">33776.85539</td>
<td style="text-align: right;">16.43788445</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">64303.610153</td>
<td style="text-align: right;">15.980</td>
<td style="text-align: right;">33776.85539</td>
<td style="text-align: right;">16.67904035</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">330429.149623</td>
<td style="text-align: right;">14.390</td>
<td style="text-align: right;">33776.85539</td>
<td style="text-align: right;">16.86614785</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid rmag:</td>
<td style="text-align: right;">16.65234138</td>
</tr>
<tr>
<td style="text-align: left;">July 3</td>
<td style="text-align: right;">2</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: right;">100534.363659</td>
<td style="text-align: right;">13.910</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">16.16873749</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">105362.098724</td>
<td style="text-align: right;">15.090</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">17.39966218</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">48415.778387</td>
<td style="text-align: right;">15.530</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">16.99541845</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">134928.236407</td>
<td style="text-align: right;">14.470</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">17.04820826</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">86912.285034</td>
<td style="text-align: right;">14.340</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">16.44065407</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">76640.003543</td>
<td style="text-align: right;">14.970</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">16.93408994</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">24055.463877</td>
<td style="text-align: right;">15.930</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">16.63598549</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">52030.240131</td>
<td style="text-align: right;">15.580</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">17.12359073</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">20638.428431</td>
<td style="text-align: right;">16.360</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">16.89964271</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">100896.294421</td>
<td style="text-align: right;">15.340</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">17.60263919</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">26373.306062</td>
<td style="text-align: right;">15.960</td>
<td style="text-align: right;">12555.08159</td>
<td style="text-align: right;">16.76586259</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid rmag:</td>
<td style="text-align: right;">16.91040828</td>
</tr>
<tr>
<td style="text-align: left;">July 22</td>
<td style="text-align: right;">1</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: right;">59860.69492</td>
<td style="text-align: right;">15.560</td>
<td style="text-align: right;">21274.52215</td>
<td style="text-align: right;">16.68320485</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">64254.59871</td>
<td style="text-align: right;">15.190</td>
<td style="text-align: right;">21274.52215</td>
<td style="text-align: right;">16.390111</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">105036.1376</td>
<td style="text-align: right;">14.870</td>
<td style="text-align: right;">21274.52215</td>
<td style="text-align: right;">16.60369732</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">108694.9647</td>
<td style="text-align: right;">14.860</td>
<td style="text-align: right;">21274.52215</td>
<td style="text-align: right;">16.63087403</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid rmag:</td>
<td style="text-align: right;">16.5769718</td>
</tr>
<tr>
<td style="text-align: left;">July 22</td>
<td style="text-align: right;">2</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: right;">60296.62695</td>
<td style="text-align: right;">15.560</td>
<td style="text-align: right;">17004.01847</td>
<td style="text-align: right;">16.93435362</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">108441.7305</td>
<td style="text-align: right;">14.860</td>
<td style="text-align: right;">17004.01847</td>
<td style="text-align: right;">16.87161218</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">96759.57266</td>
<td style="text-align: right;">14.870</td>
<td style="text-align: right;">17004.01847</td>
<td style="text-align: right;">16.75785593</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">57997.85556</td>
<td style="text-align: right;">15.190</td>
<td style="text-align: right;">17004.01847</td>
<td style="text-align: right;">16.52215092</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">94938.73153</td>
<td style="text-align: right;">13.940</td>
<td style="text-align: right;">17004.01847</td>
<td style="text-align: right;">15.80722964</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid rmag:</td>
<td style="text-align: right;">16.57864046</td>
</tr>
<tr>
<td style="text-align: left;">July 22</td>
<td style="text-align: right;">3</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: right;">100952.2594</td>
<td style="text-align: right;">14.860</td>
<td style="text-align: right;">18098.94783</td>
<td style="text-align: right;">16.72615679</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">62272.66509</td>
<td style="text-align: right;">15.560</td>
<td style="text-align: right;">18098.94783</td>
<td style="text-align: right;">16.90161031</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">99571.44022</td>
<td style="text-align: right;">14.870</td>
<td style="text-align: right;">18098.94783</td>
<td style="text-align: right;">16.72120365</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">98767.40124</td>
<td style="text-align: right;">13.940</td>
<td style="text-align: right;">18098.94783</td>
<td style="text-align: right;">15.78240075</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">92279.17948</td>
<td style="text-align: right;">14.840</td>
<td style="text-align: right;">18098.94783</td>
<td style="text-align: right;">16.60862599</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">59457.68076</td>
<td style="text-align: right;">15.190</td>
<td style="text-align: right;">18098.94783</td>
<td style="text-align: right;">16.48138659</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid rmag:</td>
<td style="text-align: right;">16.53689735</td>
</tr>
</tbody>
</table>

</div>

<div>

<table>
<caption>2003GE42 Magnitude Determination Table (Continued)</caption>
<thead>
<tr>
<th style="text-align: left;">Date</th>
<th style="text-align: left;">Set</th>
<th style="text-align: left;">Catalogue</th>
<th style="text-align: left;">Star Source-Sky</th>
<th style="text-align: left;">Star rmag</th>
<th style="text-align: left;">Ast Source-Sky</th>
<th style="text-align: left;">Ast rmag</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">July 18</td>
<td style="text-align: right;">1</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: right;">2600.983252</td>
<td style="text-align: right;">15.950</td>
<td style="text-align: right;">3837.931737</td>
<td style="text-align: right;">15.52760077</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">3000.740181</td>
<td style="text-align: right;">15.940</td>
<td style="text-align: right;">3837.931737</td>
<td style="text-align: right;">15.67282787</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">2931.618458</td>
<td style="text-align: right;">14.560</td>
<td style="text-align: right;">3837.931737</td>
<td style="text-align: right;">14.2675255</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">13654.62674</td>
<td style="text-align: right;">14.890</td>
<td style="text-align: right;">3837.931737</td>
<td style="text-align: right;">16.26795647</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">15721.764</td>
<td style="text-align: right;">14.510</td>
<td style="text-align: right;">3837.931737</td>
<td style="text-align: right;">16.04101007</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">26717.74483</td>
<td style="text-align: right;">13.720</td>
<td style="text-align: right;">3837.931737</td>
<td style="text-align: right;">15.82675638</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10123.84161</td>
<td style="text-align: right;">15.410</td>
<td style="text-align: right;">3837.931737</td>
<td style="text-align: right;">16.46312024</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid rmag:</td>
<td style="text-align: right;">15.72382819</td>
</tr>
<tr>
<td style="text-align: left;">July 18</td>
<td style="text-align: right;">2</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: right;">14957.75067</td>
<td style="text-align: right;">14.890</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">16.29318713</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">3604.827449</td>
<td style="text-align: right;">15.940</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">15.7982326</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">2598.720221</td>
<td style="text-align: right;">15.950</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">15.45292022</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10159.67495</td>
<td style="text-align: right;">15.410</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">16.39322093</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">29550.97412</td>
<td style="text-align: right;">13.720</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">15.8624509</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">17245.37897</td>
<td style="text-align: right;">14.510</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">16.06770326</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">16944.40051</td>
<td style="text-align: right;">14.560</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">16.09858692</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5856.092596</td>
<td style="text-align: right;">15.670</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">16.05504124</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">8800.426817</td>
<td style="text-align: right;">15.000</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">15.82728074</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">36093.60152</td>
<td style="text-align: right;">14.050</td>
<td style="text-align: right;">4107.63116</td>
<td style="text-align: right;">16.40959695</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid rmag:</td>
<td style="text-align: right;">16.02582209</td>
</tr>
<tr>
<td style="text-align: left;">July 18</td>
<td style="text-align: right;">3</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: right;">16193.98147</td>
<td style="text-align: right;">14.510</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">16.10805539</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">14169.08615</td>
<td style="text-align: right;">14.890</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">16.3430259</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">10735.11579</td>
<td style="text-align: right;">15.410</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">16.56168813</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">27895.5405</td>
<td style="text-align: right;">13.720</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">15.90850825</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">3469.398561</td>
<td style="text-align: right;">15.940</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">15.86530678</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">2623.442932</td>
<td style="text-align: right;">15.950</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">15.57185035</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">5535.360205</td>
<td style="text-align: right;">15.670</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">16.10253601</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">8353.512159</td>
<td style="text-align: right;">15.000</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">15.87934407</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">16640.42808</td>
<td style="text-align: right;">14.560</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">16.18758253</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;">34293.31925</td>
<td style="text-align: right;">14.050</td>
<td style="text-align: right;">3716.477283</td>
<td style="text-align: right;">16.4626951</td>
</tr>
<tr>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td style="text-align: right;"></td>
<td colspan="3" style="text-align: right;">Average Asteroid Magnitude:</td>
<td style="text-align: right;">16.09905925</td>
</tr>
</tbody>
</table>

</div>

<div>

<table>
<caption>2003GE42 Minor Planet Center Report 1</caption>
<tbody>
<tr>
<td style="text-align: left;">COD</td>
<td style="text-align: left;">H06</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">CON</td>
<td style="text-align: left;">A. W. Rengstorf</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">CON</td>
<td style="text-align: left;">[adamwr@pnw.edu]</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">OBS</td>
<td colspan="2" style="text-align: left;">C. Bixby, M. Dong, A. Guha</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">MEA</td>
<td colspan="2" style="text-align: left;">C. Bixby, M. Dong, A. Guha</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">TEL</td>
<td colspan="2" style="text-align: left;">0.25-m f/3.4 reflector + CCD</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">NET</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">BND</td>
<td style="text-align: left;">R</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">NUM</td>
<td style="text-align: left;">3</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">ACK</td>
<td colspan="2" style="text-align: left;">Team 10 - 2003GE42</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 18.16767</td>
<td style="text-align: left;">19 26 13.45</td>
<td style="text-align: left;">+26 53 18.2</td>
<td style="text-align: left;">15.7 R</td>
<td style="text-align: left;">H06</td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 18.17984</td>
<td style="text-align: left;">19 26 13.13</td>
<td style="text-align: left;">+26 53 03.3</td>
<td style="text-align: left;">16.0 R</td>
<td style="text-align: left;">H06</td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 18.19162</td>
<td style="text-align: left;">19 26 12.74</td>
<td style="text-align: left;">+26 52 47.9</td>
<td style="text-align: left;">16.1 R</td>
<td style="text-align: left;">H06</td>
</tr>
</tbody>
</table>

</div>

<div>

<table>
<caption>2003GE42 Minor Planet Report 2</caption>
<tbody>
<tr>
<td style="text-align: left;">COD</td>
<td style="text-align: left;">463</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">CON</td>
<td style="text-align: left;">A. W. Rengstorf</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">CON</td>
<td style="text-align: left;">[adamwr@pnw.edu]</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">OBS</td>
<td colspan="2" style="text-align: left;">C. Bixby, M. Dong, A. Guha</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">MEA</td>
<td colspan="2" style="text-align: left;">C. Bixby, M. Dong, A. Guha</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">TEL</td>
<td colspan="2" style="text-align: left;">14-in f/6.8 reflector + CCD</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">NET</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">BND</td>
<td style="text-align: left;">R</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">NUM</td>
<td style="text-align: left;">3</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">ACK</td>
<td colspan="2" style="text-align: left;">Team 10 - 2003GE42</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 10.26141</td>
<td style="text-align: left;">19 29 49.52</td>
<td style="text-align: left;">+29 18 31.2</td>
<td style="text-align: left;">16.6 R</td>
<td style="text-align: left;">463</td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 10.27329</td>
<td style="text-align: left;">19 29 49.15</td>
<td style="text-align: left;">+29 18 20.5</td>
<td style="text-align: left;">16.6 R</td>
<td style="text-align: left;">463</td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 10.28312</td>
<td style="text-align: left;">19 29 48.86</td>
<td style="text-align: left;">+29 18 11.4</td>
<td style="text-align: left;">16.6 R</td>
<td style="text-align: left;">463</td>
</tr>
</tbody>
</table>

</div>

<div>

<table>
<caption>2003GE42 Minor Planet Report 3</caption>
<tbody>
<tr>
<td style="text-align: left;">COD</td>
<td style="text-align: left;">XXX</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">CON</td>
<td style="text-align: left;">C. Fallscheer</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">CON</td>
<td colspan="2" style="text-align: left;">[cassandra.fallscheer@cwu.edu]</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">OBS</td>
<td colspan="2" style="text-align: left;">C. Bixby, M. Dong, A. Guha</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">MEA</td>
<td colspan="2" style="text-align: left;">C. Bixby, M. Dong, A. Guha</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">TEL</td>
<td colspan="2" style="text-align: left;">0.6-m f/6 reflector + CCD</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">NET</td>
<td style="text-align: left;">UCAC5</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">BND</td>
<td style="text-align: left;">R</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">NUM</td>
<td style="text-align: left;">3</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">ACK</td>
<td colspan="2" style="text-align: left;">Team 10 - 2003GE42</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 22.35526</td>
<td style="text-align: left;">19 24 29.12</td>
<td style="text-align: left;">+25 16 18.9</td>
<td style="text-align: left;">16.6 R</td>
<td style="text-align: left;">XXX</td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 22.36491</td>
<td style="text-align: left;">19 24 28.89</td>
<td style="text-align: left;">+25 16 04.6</td>
<td style="text-align: left;">16.6 R</td>
<td style="text-align: left;">XXX</td>
</tr>
<tr>
<td style="text-align: left;">E9537</td>
<td style="text-align: left;">C2020 07 22.37342</td>
<td style="text-align: left;">19 24 28.87</td>
<td style="text-align: left;">+25 15 47.7</td>
<td style="text-align: left;">16.5 R</td>
<td style="text-align: left;">XXX</td>
</tr>
</tbody>
</table>

</div>

(Dan Boulet 1991) (*Funamentals of Celestial Mechanics, 2nd ed.* 1992) (Finch, S. R. 2000)

## References

<div>

<div id="ref-Laplace" class="csl-entry">

Branham, Jr., R. L. 2003. *Laplacian Orbit Determination*. Edited by R. Teixeira, N. V. Leister, V. A. F. Martin, and P. Benevides-Soares. Vol. 1.

</div>

<div id="ref-Boulet" class="csl-entry">

Dan Boulet. 1991. *Methods of Orbit Determination for the Micro Computer*. Richmond, VA: Willmann-Bell, Inc.

</div>

<div id="ref-Finch" class="csl-entry">

Finch, S. R. 2000. *Laplace Limit Constant*. Cambridge, England: Cambridge University Press.

</div>

<div id="ref-Danby" class="csl-entry">

*Funamentals of Celestial Mechanics, 2nd ed.* 1992. Richmond, VA: Willmann-Bell, Inc.

</div>

<div id="ref-Poynting" class="csl-entry">

Klacka, J. 1992. *Poynting-Robertson effect*. Edited by A. Brahic, J. -C. Gerard, and J. Surdej. Vol. 30. Liege International Astrophysical Colloquia.

</div>

<div id="ref-Yarkovsky" class="csl-entry">

Nancy Neal-Jones and Daniel Stolte. 2012. *Asteroid Nudged by Sunlight: Most Precise Measurement of Yarkovsky Effect*. NASA and the University of Arizona.

</div>

<div id="ref-Planetaryresources" class="csl-entry">

PLANETARY RESOURCES. n.d. *About the Exploration Program*. <https://www.planetaryresources.com/missions/arkyd-301/>.

</div>

<div id="ref-Researchcampaign" class="csl-entry">

scistarter. 2020. *AWB Asteroid Search Campaign*. <https://scistarter.org/awb-asteroid-search-campaign>.

</div>

<div id="ref-OSIRIS" class="csl-entry">

SOLAR SYSTEM EXPLORATION. 2019. *OSIRIS-REx*. <https://solarsystem.nasa.gov/missions/osiris-rex/in-depth/>.

</div>

</div>

## File guide

Here’s what each file is for and how we used it.

### Start here

- [`FILES.tsv`](FILES.tsv) Where each file came from, with its SHA-256 checksum.
- [`README.md`](README.md) Our final report and my notes on what each project file is for.
- [`START-HERE.md`](START-HERE.md) The short version of how the folders fit together and how to run my Python scripts.

### My code and test inputs

- [`2020test.txt`](code/Michelle_Dong_2020_OD/2020test.txt) The SSP test observations for asteroid 2000 VJ61. This is the input my DongOD.py script opens.
- [`__init__.py`](code/Michelle_Dong_2020_OD/__init__.py) Lets Python import the files in the submission as one package.
- [`DifferentialCorrection.py`](code/Michelle_Dong_2020_OD/DifferentialCorrection.py) My differential-correction draft. This is where I started working out how to adjust the orbit to fit the observations.
- [`DongOD.py`](code/Michelle_Dong_2020_OD/DongOD.py) My main orbit-determination script. I use Gauss’s method to go from observations to orbital elements.
- [`DongSEL.py`](code/Michelle_Dong_2020_OD/DongSEL.py) My earlier standalone scalar equation of Lagrange, which I later incorporated into DongOD.py.
- [`ephemeris_generation.py`](code/Michelle_Dong_2020_OD/ephemeris_generation.py) My code for predicting right ascension and declination from an orbit.
- [`input.py`](code/Michelle_Dong_2020_OD/input.py) My test script for reading the observation rows and converting right ascension and declination to decimal degrees.
- [`LSPR.py`](code/Michelle_Dong_2020_OD/LSPR.py) My least-squares plate reduction code. It uses stars with known coordinates to find the coordinates of an object in the image.
- [`LSPRtestinput1.txt`](code/Michelle_Dong_2020_OD/LSPRtestinput1.txt) The star coordinates and pixel positions for my first plate-reduction test.
- [`LSPRtestinput2.txt`](code/Michelle_Dong_2020_OD/LSPRtestinput2.txt) The star coordinates and pixel positions for my second plate-reduction test.
- [`odlib.py`](code/Michelle_Dong_2020_OD/odlib.py) My helper functions for turning the position and velocity vectors into orbital elements.
- [`readme.txt`](code/Michelle_Dong_2020_OD/readme.txt) The notes I wrote when I turned in the code, including where my numbers differed and what I was still working on.
- [`OrbitViz.py`](code/visualization/OrbitViz.py) The VPython script for viewing the orbits of 2003 GE42 and other objects in three dimensions.

### Our reports and LaTeX source

- [`Black_Rhinos_Progress_Report_1.docx`](reports/progress/Black_Rhinos_Progress_Report_1.docx) Our Team 10 research progress report #1, with an update on the work before the final report.
- [`Black_Rhinos_Progress_Report_2.docx`](reports/progress/Black_Rhinos_Progress_Report_2.docx) Our Team 10 research progress report #2, with an update on the work before the final report.
- [`Black_Rhinos_Progress_Report_3.docx`](reports/progress/Black_Rhinos_Progress_Report_3.docx) Our Team 10 research progress report #3, with an update on the work before the final report.
- [`apa.bst`](reports/source/apa.bst) The BibTeX style that formats our bibliography.
- [`Asteroid-2003GE42.jpg`](reports/source/Image/Asteroid-2003GE42.jpg) The first orbit view from the report, with Earth, Mars, and 2003 GE42.
- [`Asteroid2-2003GE42.jpg`](reports/source/Image/Asteroid2-2003GE42.jpg) The same orbits from a different angle, shown in the second figure.
- [`main.tex`](reports/source/main.tex) The LaTeX source for our team report in Overleaf.
- [`sspod.bib`](reports/source/sspod.bib) The bibliography entries we cite in the report.
- [`SSP_The_Black_Rhinos_Final_Report.pdf`](reports/SSP_The_Black_Rhinos_Final_Report.pdf) The final Black Rhinos report as we submitted it, with the original layout and page numbers.
- [`FINALREPORT-2.pdf`](reports/versions/FINALREPORT-2.pdf) A separate version of our team report, kept so we can see how the write-up changed.

### July 2 observations

- [`Jul2 Astrometry/Aperture_Set_Aligned_GE42.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Aperture_Set_Aligned_GE42.fits) The aligned July 2 image saved with our aperture setup for the measurements.
- [`Aperture_Set_Aligned_GE42.jpg`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Aperture_Set_Aligned_GE42.jpg) A quick view of the aperture setup on the aligned July 2 image.
- [`Magnitude Determination 1.xlsx`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Magnitude%20Determination%201.xlsx) Our spreadsheet for calculating the asteroid’s magnitude from the July 2 images.
- [`Measurements1.xls`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Measurements1.xls) The AstroImageJ measurements from the July 2 reduction.
- [`Screen Shot 2020-07-10 at 10.42.12.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2010.42.12.png) A screenshot saved at 10:42:12 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 14.40.36.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2014.40.36.png) A screenshot saved at 14:40:36 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 14.42.32.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2014.42.32.png) A screenshot saved at 14:42:32 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 16.39.10.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2016.39.10.png) A screenshot saved at 16:39:10 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 17.36.35.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2017.36.35.png) A screenshot saved at 17:36:35 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 17.52.03.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2017.52.03.png) A screenshot saved at 17:52:03 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 17.52.20.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2017.52.20.png) A screenshot saved at 17:52:20 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 18.01.09.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2018.01.09.png) A screenshot saved at 18:01:09 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 18.01.22.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2018.01.22.png) A screenshot saved at 18:01:22 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 18.02.24.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2018.02.24.png) A screenshot saved at 18:02:24 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 18.51.51.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2018.51.51.png) A screenshot saved at 18:51:51 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 18.53.42.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2018.53.42.png) A screenshot saved at 18:53:42 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 18.53.57.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2018.53.57.png) A screenshot saved at 18:53:57 while we worked through the July 2 astrometry.
- [`Screen Shot 2020-07-10 at 18.58.35.png`](data/observations/Jul2%20GE42%20CUB10/Jul2%20Astrometry/Screen%20Shot%202020-07-10%20at%2018.58.35.png) A screenshot saved at 18:58:35 while we worked through the July 2 astrometry.
- [`Jul2_Aligned/2003GE42 - CUB 10_5194525_Lum_000_red.fits.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Aligned/2003GE42%20-%20CUB%2010_5194525_Lum_000_red.fits.fits) Aligned July 2 luminance frame 000, ready to compare with the other frames.
- [`Jul2_Aligned/2003GE42 - CUB 10_5194525_Lum_002_red.fits.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Aligned/2003GE42%20-%20CUB%2010_5194525_Lum_002_red.fits.fits) Aligned July 2 luminance frame 002, ready to compare with the other frames.
- [`Jul2_Aligned/2003GE42 - CUB 10_5194525_Lum_004_red.fits.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Aligned/2003GE42%20-%20CUB%2010_5194525_Lum_004_red.fits.fits) Aligned July 2 luminance frame 004, ready to compare with the other frames.
- [`Jul2_DSO-14_master_frames/DSO-14_mbias_535417.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_master_frames/DSO-14_mbias_535417.fits) The July 2 master bias frame we used to remove the CCD readout offset.
- [`Jul2_DSO-14_master_frames/DSO-14_mdark_20.0_535429.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_master_frames/DSO-14_mdark_20.0_535429.fits) The July 2 master dark frame for the 20-second DSO-14 images.
- [`Jul2_DSO-14_master_frames/DSO-14_mflat_Lum_535340.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_master_frames/DSO-14_mflat_Lum_535340.fits) The July 2 master luminance flat for correcting uneven response across the image.
- [`Jul2_DSO-14_raw/2003GE42 - CUB 10_5194525_Lum_000.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_raw/2003GE42%20-%20CUB%2010_5194525_Lum_000.fits) Raw July 2 DSO-14 luminance exposure 000 for reducing the asteroid images.
- [`Jul2_DSO-14_raw/2003GE42 - CUB 10_5194525_Lum_001.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_raw/2003GE42%20-%20CUB%2010_5194525_Lum_001.fits) Raw July 2 DSO-14 luminance exposure 001 for reducing the asteroid images.
- [`Jul2_DSO-14_raw/2003GE42 - CUB 10_5194525_Lum_002.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_raw/2003GE42%20-%20CUB%2010_5194525_Lum_002.fits) Raw July 2 DSO-14 luminance exposure 002 for reducing the asteroid images.
- [`Jul2_DSO-14_raw/2003GE42 - CUB 10_5194525_Lum_003.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_raw/2003GE42%20-%20CUB%2010_5194525_Lum_003.fits) Raw July 2 DSO-14 luminance exposure 003 for reducing the asteroid images.
- [`Jul2_DSO-14_raw/2003GE42 - CUB 10_5194525_Lum_004.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_raw/2003GE42%20-%20CUB%2010_5194525_Lum_004.fits) Raw July 2 DSO-14 luminance exposure 004 for reducing the asteroid images.
- [`Jul2_DSO-14_raw/2003GE42 - CUB 10_5194525_Lum_005.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_DSO-14_raw/2003GE42%20-%20CUB%2010_5194525_Lum_005.fits) Raw July 2 DSO-14 luminance exposure 005 for reducing the asteroid images.
- [`Jul2_Reduced 3/2003GE42 - CUB 10_5194525_Lum_000_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%203/2003GE42%20-%20CUB%2010_5194525_Lum_000_red.fits) Reduced July 2 luminance frame 000 in our three-image working set.
- [`Jul2_Reduced 3/2003GE42 - CUB 10_5194525_Lum_002_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%203/2003GE42%20-%20CUB%2010_5194525_Lum_002_red.fits) Reduced July 2 luminance frame 002 in our three-image working set.
- [`Jul2_Reduced 3/2003GE42 - CUB 10_5194525_Lum_004_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%203/2003GE42%20-%20CUB%2010_5194525_Lum_004_red.fits) Reduced July 2 luminance frame 004 in our three-image working set.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_000_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_000_red.fits) Reduced July 2 luminance frame 000 in our six-image working set.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_000_red.fits.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_000_red.fits.fits) The saved .fits.fits copy of July 2 luminance frame 000 in our six-image reduction folder.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_001_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_001_red.fits) Reduced July 2 luminance frame 001 in our six-image working set.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_002_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_002_red.fits) Reduced July 2 luminance frame 002 in our six-image working set.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_002_red.fits.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_002_red.fits.fits) The saved .fits.fits copy of July 2 luminance frame 002 in our six-image reduction folder.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_003_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_003_red.fits) Reduced July 2 luminance frame 003 in our six-image working set.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_004_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_004_red.fits) Reduced July 2 luminance frame 004 in our six-image working set.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_004_red.fits.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_004_red.fits.fits) The saved .fits.fits copy of July 2 luminance frame 004 in our six-image reduction folder.
- [`Jul2_Reduced 6/2003GE42 - CUB 10_5194525_Lum_005_red.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/2003GE42%20-%20CUB%2010_5194525_Lum_005_red.fits) Reduced July 2 luminance frame 005 in our six-image working set.
- [`Jul2_Reduced 6/Fake Stablized GE42.fits`](data/observations/Jul2%20GE42%20CUB10/Jul2_Reduced%206/Fake%20Stablized%20GE42.fits) A working image in the six-frame July 2 reduction folder, with its original name.

### July 3 observations

- [`0703_GE42_Aligned_Reduced0000.fits`](data/observations/Jul3%20GE42%20CUB6/0703_GE42_Aligned_Reduced0000.fits) Aligned and reduced July 3 image 0000 from the CUB6 observing folder.
- [`0703_GE42_Aligned_Reduced0001.fits`](data/observations/Jul3%20GE42%20CUB6/0703_GE42_Aligned_Reduced0001.fits) Aligned and reduced July 3 image 0001 from the CUB6 observing folder.
- [`0703_GE42_Aligned_Reduced0002.fits`](data/observations/Jul3%20GE42%20CUB6/0703_GE42_Aligned_Reduced0002.fits) Aligned and reduced July 3 image 0002 from the CUB6 observing folder.
- [`0703Measurements.xls`](data/observations/Jul3%20GE42%20CUB6/0703Measurements.xls) The measurement table saved with the July 3 CUB6 images.

### July 10 observations

- [`0710_2_2Measurements2003GE42.xls`](data/observations/Jul10%20GE42%20CUB10/0710_GE42_reduced_112233/0710_2_2Measurements2003GE42.xls) Our AstroImageJ measurement table for the July 10 set 2, frame 002.
- [`2003GE42_set2_002_red.txt`](data/observations/Jul10%20GE42%20CUB10/0710_GE42_reduced_112233/2003GE42_set2_002_red.txt) The text measurements saved for that same reduced July 10 frame.

### July 14 observations

- [`2003GE42_600s_001.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_600s_001.fits) July 14 asteroid exposure 001 from the 600-second series.
- [`2003GE42_600s_002.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_600s_002.fits) July 14 asteroid exposure 002 from the 600-second series.
- [`2003GE42_set1_001.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set1_001.fits) July 14 asteroid image from observing set 1, frame 001.
- [`2003GE42_set1_002.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set1_002.fits) July 14 asteroid image from observing set 1, frame 002.
- [`2003GE42_set1_003.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set1_003.fits) July 14 asteroid image from observing set 1, frame 003.
- [`2003GE42_set2_001.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set2_001.fits) July 14 asteroid image from observing set 2, frame 001.
- [`2003GE42_set2_002.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set2_002.fits) July 14 asteroid image from observing set 2, frame 002.
- [`2003GE42_set2_003.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set2_003.fits) July 14 asteroid image from observing set 2, frame 003.
- [`2003GE42_set3_001.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set3_001.fits) July 14 asteroid image from observing set 3, frame 001.
- [`2003GE42_set3_002.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set3_002.fits) July 14 asteroid image from observing set 3, frame 002.
- [`2003GE42_set3_003.fits`](data/observations/Jul14%20GE42%20CUB10/2003GE42_set3_003.fits) July 14 asteroid image from observing set 3, frame 003.

### Our observing requests

- [`Astro Observation Request #6.pdf`](data/observing-requests/Astro%20Observation%20Request%20%236.pdf) The PDF of our observing request #6 for 2003 GE42.
- [`Astro Observing Request # 2 Revision (2).pdf`](data/observing-requests/Astro%20Observing%20Request%20%23%202%20Revision%20%282%29.pdf) The PDF of the second saved revision of our observing request #2 for 2003 GE42.
- [`Astro Observing Request # 2 Revision.docx`](data/observing-requests/Astro%20Observing%20Request%20%23%202%20Revision.docx) The editable copy of our revised observing request #2 for 2003 GE42.
- [`Astro Observing Request # 2 Revision.pdf`](data/observing-requests/Astro%20Observing%20Request%20%23%202%20Revision.pdf) The PDF of our revised observing request #2 for 2003 GE42.
- [`Astro Observing Request #2.docx`](data/observing-requests/Astro%20Observing%20Request%20%232.docx) The editable copy of our observing request #2 for 2003 GE42.
- [`Astro Observing Request #2.pdf`](data/observing-requests/Astro%20Observing%20Request%20%232.pdf) The PDF of our observing request #2 for 2003 GE42.
- [`Astro Observing Request #3.pdf`](data/observing-requests/Astro%20Observing%20Request%20%233.pdf) The PDF of our observing request #3 for 2003 GE42.
- [`Astro Observing Request #4 Revision.pdf`](data/observing-requests/Astro%20Observing%20Request%20%234%20Revision.pdf) The PDF of our revised observing request #4 for 2003 GE42.
- [`Astro Observing Request #4.pdf`](data/observing-requests/Astro%20Observing%20Request%20%234.pdf) The PDF of our observing request #4 for 2003 GE42.
- [`Astro Observing Request #5.pdf`](data/observing-requests/Astro%20Observing%20Request%20%235.pdf) The PDF of our observing request #5 for 2003 GE42.

### Reduction notes and measurements

- [`Data Reduction July22.docx`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Data%20Reduction%20July22.docx) The notes we used to work through the July 22 images and record our results.
- [`Magnitude Determination 1.xlsx`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Magnitude%20Determination%201.xlsx) Our spreadsheet for calculating the asteroid’s magnitude from the July 22 images.
- [`Measurements 0722 image22.xls`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Measurements%200722%20image22.xls) The AstroImageJ measurements we saved for July 22 image 22.
- [`Measurements 0722 Image33.xls`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Measurements%200722%20Image33.xls) The AstroImageJ measurements we saved for July 22 image 33.
- [`Measurements0722 IMAGE11.xls`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Measurements0722%20IMAGE11.xls) The AstroImageJ measurements we saved for July 22 image 11.
- [`Screen Shot 2020-07-22 at 20.26.20.png`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Screen%20Shot%202020-07-22%20at%2020.26.20.png) A screenshot saved at 20:26:20 while we worked through the July 22 image reduction.
- [`Screen Shot 2020-07-22 at 20.44.35.png`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Screen%20Shot%202020-07-22%20at%2020.44.35.png) A screenshot saved at 20:44:35 while we worked through the July 22 image reduction.
- [`Screen Shot 2020-07-22 at 20.49.06.png`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Screen%20Shot%202020-07-22%20at%2020.49.06.png) A screenshot saved at 20:49:06 while we worked through the July 22 image reduction.
- [`Screen Shot 2020-07-22 at 20.55.12.png`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Screen%20Shot%202020-07-22%20at%2020.55.12.png) A screenshot saved at 20:55:12 while we worked through the July 22 image reduction.
- [`Screen Shot 2020-07-22 at 21.01.06.png`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Screen%20Shot%202020-07-22%20at%2021.01.06.png) A screenshot saved at 21:01:06 while we worked through the July 22 image reduction.
- [`Screen Shot 2020-07-22 at 21.04.28.png`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Screen%20Shot%202020-07-22%20at%2021.04.28.png) A screenshot saved at 21:04:28 while we worked through the July 22 image reduction.
- [`Screen Shot 2020-07-22 at 21.10.21.png`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Screen%20Shot%202020-07-22%20at%2021.10.21.png) A screenshot saved at 21:10:21 while we worked through the July 22 image reduction.
- [`Screen Shot 2020-07-22 at 21.16.17.png`](data/reduction-notes/0722%20CUB10%202003GE42%20Data%20Reduction/Screen%20Shot%202020-07-22%20at%2021.16.17.png) A screenshot saved at 21:16:17 while we worked through the July 22 image reduction.
- [`July 18 Data reduction.docx`](data/reduction-notes/July%2018%20Data%20reduction.docx) Our notes on reducing the July 18 images.
- [`Magnitude Determination 1 - email copy.xlsx`](data/reduction-notes/Magnitude%20Determination%201%20-%20email%20copy.xlsx) The copy of our magnitude calculations that I sent to Cole.

### Our Minor Planet Center submission

- [`CUB.10.MPC.txt`](data/mpc/CUB.10.MPC.txt) Our formatted observation records for the Minor Planet Center.
- [`CUB.10.MPC.zip`](data/mpc/CUB.10.MPC.zip) The original ZIP Cole sent with the two Minor Planet Center text files.
- [`CUB.10.XXX.txt`](data/mpc/CUB.10.XXX.txt) The other text file included with our team’s Minor Planet Center submission.

### SSP course references

- [`2020testOutput.txt`](references/2020testOutput.txt) The course’s expected orbit calculation for the test file, so I can compare it with my output.
- [`ApPhot code.pdf`](references/ApPhot%20code.pdf) The SSP assignment for writing aperture photometry code.
- [`AsteroidAstrometryProcessing_AIJ.pdf`](references/AsteroidAstrometryProcessing_AIJ.pdf) The course walkthrough for processing asteroid images and measuring positions in AstroImageJ.
- [`f and g code.pdf`](references/f%20and%20g%20code.pdf) The assignment notes for calculating the f and g functions in the orbit solution.
- [`LSPR code.pdf`](references/LSPR%20code.pdf) The course instructions and example for least-squares plate reduction.
- [`MPC Submission Cookbook.pdf`](references/MPC%20Submission%20Cookbook.pdf) The course guide for formatting and submitting measurements to the Minor Planet Center.
- [`OD 2020.pdf`](references/OD%202020.pdf) The 2020 SSP orbit-determination packet with the math behind the calculation.
- [`OD code.pdf`](references/OD%20code.pdf) The original instructions for what to turn in with the orbit-determination code.
- [`OD_code4_ephemeris.pdf`](references/OD_code4_ephemeris.pdf) The course instructions for predicting coordinates from the orbit.
- [`OD_code_values_1st_test_case.txt`](references/OD_code_values_1st_test_case.txt) Intermediate numbers for the first orbit-determination test case, useful for checking the calculation step by step.
- [`orbital_elements_summary.pdf`](references/orbital_elements_summary.pdf) A course reference for the orbital elements and how to calculate them.
- [`PreliminaryOrbitDetermination.pdf`](references/PreliminaryOrbitDetermination.pdf) The SSP notes on finding a first orbit from a small set of observations.
- [`scalar_equation_of_Lagrange.pdf`](references/scalar_equation_of_Lagrange.pdf) The SSP notes on the scalar equation I used in the Gauss calculation.
