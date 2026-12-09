# Chapter 1. Radiometry, Aperture, and Exposure

In the same scene, changing the shutter speed from $1/125$ s to $1/250$ s roughly halves the
average number of photons a pixel receives. Opening the aperture from $f/4$ to $f/2.8$ makes up
most of the difference. Raising the ISO can also brighten the photograph while the light reaching
the sensor stays the same. To see how these adjustments differ, we first need to describe how much
light the lens delivers per unit area and how much energy a pixel receives over the exposure.

## 1.1 From Radiant Power to Radiance

**Definition 1.1 (Radiant flux).** Radiant flux $\Phi_e$ is the rate at which radiant energy is
transferred, measured in watts. The flux received per unit area is the irradiance.

$$
E_e=\frac{d\Phi_e}{dA},\qquad [E_e]=\mathrm{W\,m^{-2}}.
$$

Irradiance accounts for all the light arriving at a surface regardless of its direction. A
*solid angle* measures a range of directions. Center a sphere of radius $r$ at the point of
observation. A patch of area $A_s$ on the sphere subtends a solid angle of $\Omega=A_s/r^2$,
measured in steradians (sr). A full sphere spans $4\pi$ sr and a hemisphere spans $2\pi$ sr.
For a fixed bundle of directions, the solid angle is independent of the sphere's radius.

We can also resolve the light by wavelength. For an area $dA\cos\theta$ projected onto a plane
perpendicular to the direction of propagation, a solid angle $d\Omega$, and an interval
$d\lambda$ in wavelength, the spectral radiance is

$$
L_{e,\lambda}
=\frac{d^3\Phi_e}
{dA\cos\theta\,d\Omega\,d\lambda}.
$$

To find the spectral irradiance at a receiving surface, integrate the incident radiance over
direction with the appropriate projection factor.

$$
E_{e,\lambda}
=\int_{\Omega_+}L_{e,\lambda}(\theta,\phi)
\cos\theta\,d\Omega.                                      \tag{1.1}
$$

![Figure 1.1 Radiance, projected area, and solid angle](figures/numbered/01_radiance_geometry.svg)

*Figure 1.1. The area factor for radiance is the projected area $dA\cos\theta$, perpendicular
to the direction of propagation. The solid angle $d\Omega$ measures the range of directions.
Differential geometry schematic, not to scale.*

**Proposition 1.2 (Uniform radiance over a hemisphere).** If $L_{e,\lambda}=L_0$ is independent
of direction throughout the incident hemisphere, then $E_{e,\lambda}=\pi L_0$.

**Proof.** In spherical coordinates, $d\Omega=\sin\theta\,d\theta\,d\phi$. Thus

$$
E_{e,\lambda}
=L_0\int_0^{2\pi}\int_0^{\pi/2}
\cos\theta\sin\theta\,d\theta\,d\phi
=2\pi L_0\left[\frac{\sin^2\theta}{2}\right]_0^{\pi/2}
=\pi L_0.
$$

The hemisphere spans $2\pi$ sr and the irradiance is $\pi L_0$ because oblique rays carry
the projection factor $\cos\theta$. A lens collects light with the same weighting. Along with the
area of the opening, we need to know how large an angle it subtends at the image point.

## 1.2 Radiant Exposure and Photon Counts

**Definition 1.3 (Radiant exposure).** The spectral radiant exposure over the interval $[0,t]$ is

$$
H_{e,\lambda}(\lambda)=\int_0^t E_{e,\lambda}(\lambda,s)\,ds.
$$

Under steady illumination, $H_{e,\lambda}=tE_{e,\lambda}$. A single photon of wavelength
$\lambda$ has energy

$$
\varepsilon_\gamma(\lambda)=\frac{hc}{\lambda}.
$$

If the exposure is approximately uniform over a pixel of area $A_p$, the mean number of photons
that reach it is

$$
\mu_\gamma
=A_p\int_0^\infty
\frac{H_{e,\lambda}(\lambda)}{hc/\lambda}\,d\lambda
=\frac{A_p}{hc}\int_0^\infty
\lambda H_{e,\lambda}(\lambda)\,d\lambda.                 \tag{1.2}
$$

Equation (1.2) shows why equal energies at the focal plane can give different photon counts.
Each photon at a longer wavelength carries less energy. The sensor's quantum efficiency also
varies with wavelength, so the electron count depends on the photon count and the spectrum.

**Example 1.4 (Photon budget in green light).** A $4\ \mu\mathrm m\times4\ \mu\mathrm m$ pixel
is exposed to narrowband light at $550\ \mathrm{nm}$ with radiant exposure
$H_e=1.0\times10^{-4}\ \mathrm{J\,m^{-2}}$. The energy incident on the pixel is

$$
E_p=A_p H_e=16\times10^{-12}\times10^{-4}
=1.6\times10^{-15}\ \mathrm J.
$$

Using $h=6.626\times10^{-34}\ \mathrm{J\,s}$ and $c=2.998\times10^8\ \mathrm{m/s}$, the energy per
photon is about $3.61\times10^{-19}\ \mathrm J$. The mean incident photon count is therefore

$$
\mu_\gamma\approx\frac{1.6\times10^{-15}}{3.61\times10^{-19}}
\approx4.43\times10^3.
$$

At a quantum efficiency of $70\%$, the mean signal is about $3.10\times10^3$ electrons. The next
chapter follows those electrons.

## 1.3 The f-Number and Inverse-Square Scaling of Image-Plane Irradiance

For a lens of effective focal length $f$ and entrance pupil diameter $D$, the f-number is

$$
N=\frac fD.
$$

Start with an ideal thin lens whose aperture stop lies in the lens plane and whose entrance and
exit pupils both have diameter $D$. Take a small, extended patch of a distant object on the
optical axis, with nearly uniform radiance. Assume air on both sides of the lens and neglect
vignetting and aberrations. The circular exit pupil subtends a cone of half-angle $\alpha$ at
the image point. In the small-angle approximation,

$$
\sin\alpha\approx\tan\alpha\approx\frac{D}{2f}=\frac1{2N}.
$$

If the lens transmittance is $T$, integrating over the solid angle of the exit pupil as in
Proposition 1.2 gives the on-axis image-plane irradiance.

$$
E_\mathrm{img}
=T L_e\int_0^{2\pi}\int_0^\alpha
\cos\theta\sin\theta\,d\theta\,d\phi
=T L_e\pi\sin^2\alpha
\approx\frac{\pi T L_e}{4N^2}.                            \tag{1.3}
$$

The demonstration opens at the end of the exposure, with both sides set to f/4 and 4 ms.
Select **Match exposure · stop down one stop**. Check that the photon count ratio is close to 1,
then compare the lengths of the motion trails. Play the animation to watch the signal accumulate.
The photon bars can be the same length even when the motion trails differ.

<div data-mb-component="exposure">

![Figure 1.2 f-number and image-plane irradiance](figures/numbered/01_fnumber_exposure.svg)

*Figure 1.2. In this paraxial model, focal length and object radiance are fixed. The entrance
pupil diameter determines the solid angle subtended by the exit pupil at the image point,
so $E_\mathrm{img}\propto D^2/f^2=N^{-2}$. The diagram shows the marginal rays of each bundle.*

</div>

The demonstration also uses the finite cone angle so you can check the approximation. In the
thin-lens model with the stop in the lens plane and pupil magnification of 1, let $m\ge0$ be
the magnitude of the lateral magnification. The image distance is $f(1+m)$, giving
$\tan\alpha=1/[2N(1+m)]$. The cone integral above then gives

$$
E_\mathrm{img}
=\pi T L_e\sin^2\alpha
=\frac{\pi T L_e}{4N^2(1+m)^2+1}.
$$

The paraxial approximation drops the $+1$ in the denominator. The demonstration checks the
angular integral against the analytical result and uses the same cone model to set the exposure
times for the matched-exposure preset. During playback, the background photon count and the trail
of the moving point build up separately. Two exposures can collect the same mean number of photons
and leave trails of different lengths because their durations differ.

**Corollary 1.5.** In the paraxial approximation of Equation (1.3), with object radiance and lens
transmittance held fixed, multiplying the f-number by $\sqrt2$ halves the image-plane irradiance.
At a fixed exposure time, this is a decrease of one stop.

**Proof.** Equation (1.3) gives $E_\mathrm{img}\propto N^{-2}$, so

$$
\frac{E_\mathrm{img}(\sqrt2N)}{E_\mathrm{img}(N)}
=\frac{N^2}{(\sqrt2N)^2}=\frac12.
$$

A factor of one-half is a decrease of one stop by definition. $\square$

The finite-cone model gives a ratio of $[4N^2(1+m)^2+1]/[8N^2(1+m)^2+1]$, slightly greater
than one-half. For example, starting at $N=1,m=0$ and stopping down to $N=\sqrt2$ gives a
ratio of $5/9$. To maintain the radiant exposure, multiply the exposure time by $9/5$.
As $N(1+m)$ increases, these ratios approach $1/2$ and $2$, respectively.

Actual lens transmittance can fall below $1$. Cinematography accounts for this loss with the
T-stop. For a T-number $N_T$, the first-order relationship is

$$
N_T\approx\frac{N}{\sqrt{T}}
$$

Lenses with the same f-number can have different transmittances because of coatings, the number of
elements, and obstructions. Over a broad spectrum, $T$ varies with wavelength, so the measured
T-number also depends on the spectral weighting of the source and the receiver.

In a compound lens, the entrance and exit pupils can differ in diameter and can lie away from the
principal planes. Compute the image-side cone angle from the exit pupil diameter and its distance
from the image plane. For an object at infinity, with air as the surrounding medium and under
the paraxial approximation, the optical invariant still gives $\sin\alpha\approx1/(2N)$. The
$N^{-2}$ scaling in Equation (1.3) therefore holds. The geometry requires the exit pupil and its
location. The distance from an arbitrary lens element to the sensor gives no such angle.
Chapter 11 defines the pupils and develops first-order ray tracing.

## 1.4 Off-Axis Irradiance, Magnification, and Effective Aperture

Consider a planar exit pupil of area $A$, at an axial distance $z$ from a planar image surface.
The on-axis image point is a distance $z$ from the center of the exit pupil. For an off-axis
line of sight at angle $\theta$ to the optical axis, the distance is $z/\cos\theta$. In the
small-pupil approximation, the solid angle changes from the on-axis value $A/z^2$ to
$A\cos\theta/(z/\cos\theta)^2$, a factor of $\cos^3\theta$. The receiving surface contributes
another projection factor of $\cos\theta$, giving an irradiance ratio of $\cos^4\theta$. This
derivation assumes a fixed pupil plane and radiance and transmittance that are independent of
direction. Exit pupil distortion, mechanical vignetting, and the angular response of the pixels
can cause real wide-angle lenses to depart from this falloff law.

Over a finite exit pupil, distances and incidence angles vary with position. The four cosine
factors for the central ray are an approximation. The next calculation integrates over the
pupil to measure its accuracy. On a first reading, you can look at the diagram and then skip
to §1.5.

### How Accurate Is the cos⁴θ Law for a Finite Exit Pupil?

Let $a$ be the exit pupil radius and $h=z\tan\theta$ be the height of the image point above
the optical axis. In this section $h$ denotes a length. In the photon energy equation it
denotes Planck's constant. Here $\theta$ is the angle between the optical axis and the line
from the image point to the **center of the exit pupil**. In a real lens, the object-side
field angle can differ from this angle. The distance from a point $(x,y)$ in the pupil plane
to the image point is $r=\sqrt{z^2+(x-h)^2+y^2}$. With the two planes parallel, the area
element subtends a solid angle $z\,dA/r^3$ and the receiving surface contributes an additional
projection factor of $z/r$. Therefore

$$
\frac{E(h)}{TL}
=\iint_{x^2+y^2\le a^2}
\frac{z^2\,dx\,dy}{[z^2+(x-h)^2+y^2]^2}.                  \tag{1.3a}
$$

Here $L$ is uniform, direction-independent radiance and $T$ is a constant energy transmittance.
Every point of the pupil is visible. With $a,z,h$ in the same unit of length, the integral gives
a projected solid angle and $E/(TL)$ is measured in sr. This integral accounts for the contribution
of each point over the full area of the exit pupil.

A second method avoids computing on an area grid. Let $\boldsymbol v=(x-h,y)$ and use
$\nabla\cdot[\boldsymbol v/(z^2+|\boldsymbol v|^2)]
=2z^2/(z^2+|\boldsymbol v|^2)^2$ to turn the area integral into an integral around the
circumference. Set $A=z^2+h^2+a^2$, $B=2ah$, and $C=z^2+h^2-a^2$. Then

$$
\frac{E(h)}{TL}
=\frac12\int_0^{2\pi}\frac{a^2-ah\cos\varphi}{A-B\cos\varphi}\,d\varphi
=\frac\pi2\left(1-\frac{C}{\sqrt{A^2-B^2}}\right).       \tag{1.3b}
$$

The second step uses $a^2-ah\cos\varphi=(A-B\cos\varphi-C)/2$ and
$\int_0^{2\pi}(A-B\cos\varphi)^{-1}d\varphi=2\pi/\sqrt{A^2-B^2}$. The half-angle substitution
$t=\tan(\varphi/2)$ reduces the latter integral to
$2\int_{-\infty}^{\infty}[(A-B)+(A+B)t^2]^{-1}dt$. The condition $z>0$ ensures $A>|B|$.
The on-axis result and the small-pupil limit are

$$
\frac{E(0)}{TL}=\frac{\pi a^2}{z^2+a^2},\qquad
\lim_{a/z\to0}\frac{E(z\tan\theta)}{E(0)}=\cos^4\theta.  \tag{1.3c}
$$

Start with **Small exit pupil · 45°** and step through the three geometric factors. Then
select **Enlarge the exit pupil**. The gap between the irradiance curves shows the correction
for a finite aperture. The integration error below the curves measures numerical accuracy
separately from the error of the cos⁴θ approximation.

<div data-mb-component="offaxis">

![Interactive diagram of the three geometric factors in cos⁴θ and the finite circular pupil integral](figures/experiments/offaxis/fallback.svg)

*Interactive diagram. The parallel exit pupil and receiving surface are 60 mm apart, with
$\theta=45^\circ$ and $a/z=0.05$. Step through the projection of the exit pupil, the inverse-square
distance factor, and the projection onto the receiving surface. The cos⁴θ law gives 25%. The
finite circular pupil calculation is checked by comparing the area integral with the analytical
result from the boundary integral. The projection insets use a fixed viewing direction and
parallel projection.*

</div>

Increase $a/z$ to see the finite-pupil correction. As the pupil gets smaller, the two irradiance
curves converge. Playback steps through the three geometric factors with the physical parameters
held fixed. The demonstration reports numerical integration error and the error of the cos⁴θ
approximation separately. Both calculations assume no pupil distortion or barrel obstruction
and a receiving surface with the ideal cosine response. Gardner's finite-aperture analysis also
emphasizes that these conditions determine when the simple cosine law applies to a real lens.

At close focusing distances, the image distance increases. The thin-lens equation gives
$s'=f(1+m)$. Here $m\ge0$ denotes the magnitude of the lateral magnification. Later chapters
will identify signed magnification explicitly when it is used in ray tracing. The image-side
cone is set by $D/s'$. For an approximately symmetric lens with pupil magnification near $1$,
the effective f-number is approximately

$$
N_\mathrm{eff}\approx N(1+m).                             \tag{1.4}
$$

At $1:1$ magnification, $N_\mathrm{eff}\approx2N$. The image-plane irradiance is about one-quarter
of its value for a subject at infinity. This is why some macro lenses report a higher working
f-number at close focus. For an asymmetric lens, calculate the working aperture from the exit
pupil geometry. Internal focusing can also change the focal length and pupil positions. Whether
the camera displays those changes depends on the system.

## 1.5 Equal Exposure and Differences in the Image

For a static, uniform scene, opening the aperture one stop and halving the exposure time keeps
radiant exposure approximately constant.

$$
H_e\propto\frac{t T}{N^2}.
$$

The images can still differ. Aperture affects depth of field, aberrations, and diffraction.
Exposure time affects motion blur, the sampling of flickering light, and the buildup of dark
current. For a moving subject, $f/4$ at $1/250$ s and $f/5.6$ at $1/125$ s give nearly the
same image-plane exposure, but the subject travels about twice as far during the second
exposure. Equal radiant exposure fixes one part of the photon budget. Spatial blur and time
averaging each require a separate check.

### Checking One Exposure Budget in Two Demonstrations

In the exposure accumulation demonstration, compare the final photon counts for the original
exposure and for **Match exposure · open up one stop**, which uses a wider aperture and
a shorter exposure time. Then compare the motion trails. Equal photon counts allow for
different trail lengths. In the off-axis demonstration, hold
the distance between the exit pupil and receiving surface fixed and gradually reduce the pupil
radius. The normalized irradiance from the finite-pupil integral should approach the cos⁴θ
curve while the absolute irradiance decreases.

To predict the falloff of a real wide-angle lens, you also need the location and distortion of
the pupil, the mechanical vignetting, and the angular response of the pixels. Chapter 11
covers ray clipping and pupil imaging. To combine these effects into a vignetting curve for an
actual lens, use a consistent model of ray propagation, transmittance, and detection, then test
the prediction against measurements.

## Exercises

<div data-mb-exercise="ex-1-1">

**Exercise 1.1.** Show that if uniform radiance fills a cone of half-angle $\alpha$, the
irradiance at the receiving surface is $\pi L\sin^2\alpha$.

</div>

<div data-mb-exercise="ex-1-2">

**Exercise 1.2.** Stop a lens down from $f/2$ to $f/5.6$, keeping the exposure time fixed.
Neglect changes in transmittance and use the paraxial model. What fraction of the original
radiant exposure reaches the image plane? Also express the change in stops.

</div>

<div data-mb-exercise="ex-1-3">

**Exercise 1.3.** A $6\ \mu\mathrm m$ square pixel exposed to monochromatic light at $650\ \mathrm{nm}$
receives $2.0\times10^{-5}\ \mathrm{J\,m^{-2}}$ of radiant exposure. Its quantum efficiency is
$60\%$. Calculate the mean photon count and the mean electron count.

</div>
