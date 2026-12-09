# Notation and Conventions

For images in Chapter 12, $I_{ij}$ and $J_{ij}$ denote normalized linear intensities on a
fine grid, and $K_{ab}$ is a finite PSF kernel whose weights sum to one. The fraction of the
full discrete field retained by cropping, before renormalization, is $c$. The fine-grid
spacing is $\Delta=1.1\ \mu\mathrm m$ and the pixel pitch is $b\Delta$. In the repeat
measurements of Chapter 17, $L,A,R$ are the numbers of specimens, mountings per specimen,
and frames per mounting, respectively. Each count is at least two. Here $\mu$ is the
population mean MTF, $\sigma_\alpha^2,\sigma_\beta^2,\sigma_\varepsilon^2$ are the generating
variances at the three levels, and $M_\alpha,M_\beta,M_\varepsilon$ are the observed mean
squares in Equation (17.4). Radiance, radius, and charge retain their own notation where
used in other chapters.

## Radiation and Exposure

| Symbol | Meaning | Unit |
|---|---|---|
| $\lambda$ | Wavelength in vacuum | m, often expressed in nm |
| $h$ | Planck constant | J s |
| $c$ | Speed of light in vacuum | m/s |
| $\Omega$ (Chapter 1) | Solid angle, the area cut out on a sphere divided by its radius squared | sr |
| $L_{e,\lambda}$ | Spectral radiance | W m$^{-2}$ sr$^{-1}$ m$^{-1}$ |
| $L_v$ | Photometric luminance in the metering model | cd/m$^2$ |
| $K_m$ | Reflected-light metering calibration constant, with units set by the luminance and exposure-index conventions | As in Equation (5.1) |
| $E_{e,\lambda}$ | Spectral irradiance | W m$^{-2}$ m$^{-1}$ |
| $H_{e,\lambda}$ | Spectral radiant exposure, $\int E_{e,\lambda}dt$ | J m$^{-2}$ m$^{-1}$ |
| $t$ | Exposure time | s |
| $E(x,y,t),H_j(x)$ (Chapter 6) | Image-plane irradiance and radiant exposure of row $j$, with $H_j=\int E\,dt$ | W/m², J/m² |
| $t_j,T_e,\Delta t$ (Chapter 6) | Exposure start time in row $j$, exposure duration, and spacing between successive row starts. The window midpoint is $t_j+T_e/2$ | s |
| $P,d,\phi$ (Chapter 6) | PWM period, duty cycle, and phase of the on interval's start, expressed in units of time | s, dimensionless, s |
| $n(t),r(t),A(t)$ (Chapter 6) | Period index, elapsed time within a period, and antiderivative giving cumulative on-time | integer, s, s |
| $\bar E,E_a,E_\mathrm{ref}$ (Chapter 6) | Mean PWM irradiance, constant ambient irradiance, and reference irradiance in the demonstration | W/m² |
| $T_\mathrm{scan},T_\mathrm{common}$ (Chapter 6) | Difference between first and last row start times, and duration of the common integration window across the frame. Chapter 3 uses scan time for an ADC conversion | s |
| $t_f,\delta,H_f,\ell_j$ (Chapter 6) | Start time and duration of a single flash, total flash radiant exposure, and duration of its overlap with row $j$ | s, s, J/m², s |
| $f$ | Effective focal length | m or mm |
| $D$ | Entrance pupil diameter | Same as $f$ |
| $N=f/D$ | f-number, with operating conditions stated in context | Dimensionless |
| $T$ | Lens transmittance. Exposure time is $t$ | Dimensionless |

## Sensors and Statistics

| Symbol | Meaning | Unit |
|---|---|---|
| $A_p$ | Area of the whole pixel cell at the QE reference plane. Include any fill-factor loss already in the QE only once | m$^2$ |
| $q$ | Elementary charge | C |
| $\alpha(\lambda)$ | Spectral absorption coefficient of the semiconductor | m$^{-1}$ |
| $\eta(\lambda)$ | External quantum efficiency (QE) | Dimensionless |
| $\mathcal R(\lambda)$ | Photoresponsivity | A/W |
| $N_\gamma$ | Incident photon count | photon |
| $N_e$ | Collected photoelectron count | e$^-$ |
| $\mu_e,\sigma_e$ (Chapter 2) | Mean and standard deviation of the electron count over repeated exposures | e$^-$ |
| $Q_\mathrm{FW}$ | Linear full-well capacity | e$^-$ |
| $\sigma_r$ | Input-referred rms read noise | e$^-$ rms |
| $\mu_d$ | Mean dark electron count in one exposure | e$^-$ |
| $g$ | System gain, in DN/e$^-$ unless specified otherwise | DN/e$^-$ |
| $g_c,g_a$ | System conversion factor at unity analog gain, and dimensionless analog gain before the ADC | DN/e$^-$, dimensionless |
| $K$ | Charge-to-voltage conversion gain | V/e$^-$ |
| $C_\mathrm{FD}$ | Effective capacitance of the floating diffusion node | F |
| $k_{\mathrm B}$ | Boltzmann constant | J/K |
| $y$ | Digital number before or after black-level subtraction, as specified in context | DN |
| $Q,Q_V$ | Quantization error in digital numbers and volts, respectively, in Chapter 3, with $Q=Q_V/\Delta$ | DN, V |
| $V_\mathrm{FS},\Delta$ | ADC voltage span and width of one code interval in Chapter 3 | V |
| $T_\mathrm{scan},f_\mathrm{clk}$ | Full single-slope scan time and counter clock frequency | s, Hz |
| $H,L,Z$ (Chapter 5) | High- and low-gain readings after black-level subtraction and conversion to electrons, and their fused result. Optical OTF notation is local to the optics chapters | e$^-$ |
| $\sigma_c,\sigma_H,\sigma_L$ | Rms upstream noise shared by the paths, and their respective independent read noise, in Chapter 5 | e$^-$ rms |
| $\epsilon_d$ | Calibration error in the shared master dark at a single pixel in Chapter 4 | e$^-$ |
| $B,W$ | Digital black and white levels. In the optics chapters, $W$ denotes wavefront aberration | DN |
| $E$ | Signal electron rate in the HDR model of Chapter 8 | e$^-$/s |
| $\mathrm{SNR}$ | Mean signal divided by the standard deviation of the noise | Dimensionless, also expressed in dB |
| $\mathrm{DR}$ | Dynamic range between specified upper and lower limits | stops or dB |

Write a Poisson distribution as $N\sim\operatorname{Poisson}(\mu)$. Then
$\mathbb E[N]=\operatorname{Var}(N)=\mu$. The variances of independent random variables add.

## Optics and Imaging

| Symbol | Meaning |
|---|---|
| $n(\lambda)$ | Refractive index of a material |
| $V_d$ | Abbe number defined using the Fraunhofer $d,F,C$ lines |
| $\boldsymbol r=(x,y)$ | Image-plane coordinates |
| $\boldsymbol\nu=(\nu_x,\nu_y)$ | Spatial frequency in cycles/mm or cycles/pixel |
| $h(\boldsymbol r)$ | Incoherent intensity point spread function (PSF), normalized to integral $1$ |
| $H(\boldsymbol\nu)$ | Optical transfer function (OTF), the Fourier transform of $h$ |
| $\operatorname{MTF}(\boldsymbol\nu)=|H(\boldsymbol\nu)|$ | Modulation transfer function |
| $p$ | Pixel pitch |
| $\boldsymbol\xi,a_p$ | Physical pupil coordinates and pupil radius. The normalized coordinates are $\boldsymbol\rho=\boldsymbol\xi/a_p$ |
| $\nu_N=1/(2p)$ | One-dimensional Nyquist spatial frequency |
| $\ell_1,\ell_2$ | Directed distances between the reference planes of a thick optical system and its two principal planes |
| $W,\sigma_W$ | Wavefront aberration and its rms over the pupil after removal of the specified modes |
| $\mathcal S$ | Strehl peak ratio in a fixed image plane, relative to the aberration-free peak with the same pupil amplitude and total flux |
| $S_0$ (Chapter 13) | On-axis intensity ratio at a fixed reference origin. It equals $\mathcal S$ only when the peak is at the origin |
| $\ell(x)$ | Line spread function (LSF) obtained by integrating the two-dimensional PSF along one direction |
| $H,s_N,s_F,c_0$ | Hyperfocal distance, near and far depth-of-field limits, and acceptable circle of confusion diameter in Chapter 16 |
| $\alpha_T$ | Linear thermal expansion coefficient of a material, in K$^{-1}$ |

The Fourier transform convention is

$$
\widehat f(\boldsymbol\nu)
=\int_{\mathbb R^2}f(\boldsymbol r)
e^{-2\pi i\boldsymbol\nu\cdot\boldsymbol r}\,d^2\boldsymbol r.
$$

In the finite circular pupil calculation in Chapter 1, $a,z,h$ denote the pupil
radius, the axial separation of the two planes, and the height of the image point.
All three use the same length unit. The angle $\theta=\arctan(h/z)$ is measured
along the line of sight to the center of the exit pupil. In this calculation $h$
is an image height. In the ray-clipping example of Chapter 11, $\boldsymbol h=(h_x,h_y)$
is the entrance coordinate in mm and $u$ is the paraxial inclination in rad.
$A_i,B_i$ map the entrance height and inclination to the $i$th aperture plane.
$c_i,r_i$ are the circle center and radius mapped back to the entrance plane, in mm.

In the oblique-incidence section of Chapter 15, $\kappa=n_j\sin\theta_j$ is
dimensionless, and $d_j,\lambda$ are both in nm. The normalized tangential field
admittances are $Y^{(s)}=n\cos\theta$ and $Y^{(p)}=n/\cos\theta$, while
$\delta_j=2\pi n_jd_j\cos\theta_j/\lambda$ is in rad. The coefficients $r,t$ use
tangential electric-field amplitudes, with
$T_\sigma=(Y_s^{(\sigma)}/Y_0^{(\sigma)})|t_\sigma|^2$.
The subscript on $Y_s$ denotes the substrate. $w_p$ is the fraction of the
incident energy flux in p polarization. The s and p contributions to
reflectance and transmittance are weighted by power. The time convention is
$e^{+i\omega t}$.

## Diagram Conventions

Labels, coordinates, and line styles define what the figures show, with color
used for identification. In spectral diagrams, blue, green, and red distinguish
wavelengths. CFA cell colors identify the filter channel and the numbers in the
cells give the RAW samples. In other ray diagrams, color distinguishes paths or
branches of a calculation as indicated in the caption. Dashed lines may show
backward extensions, reference planes, or analytical comparisons. See the legend
in the individual figure.

An equivalent plane of a thin paraxial lens group is drawn as a vertical line with
arrows. Arrows pointing outward indicate positive optical power and inward arrows
indicate negative power. A gap in a thick line denotes a stop. The thin-group
symbol identifies its location and the sign of its power. Diagrams with a lens
prescription show the actual spherical surfaces, thicknesses, and glass segments.
Ray diagrams usually use different horizontal and vertical scales, so read lengths
from the axes and numerical values.

## Digital Values and Color

- “Linear” ordinarily means that the digital value is proportional to the exposure
  in the corresponding channel. Absolute scene radiance requires a separate calibration.
- $x$ often denotes the normalized linear camera signal, and $v=f(x)$ the
  value after OETF or Log encoding.
- RAW mosaic samples are denoted by $R,G_1,G_2,B$, and the demosaiced camera
  RGB vector by $\boldsymbol c_\mathrm{cam}$.
- $W_b$ denotes a diagonal white balance matrix and $\Sigma$ is the noise
  covariance matrix in the stated coordinates.
- In the four-band example of Chapter 7, $S_0$ is the reference camera's
  $3\times4$ response matrix and $\boldsymbol q=(1,-1,1,-1)^{\mathsf T}$ is a
  direction in its null space. $\boldsymbol\varrho$ gives the piecewise
  reflectance and $\boldsymbol e$ the relative spectral exposure density.
  Dividing the integral by 75 nm gives a dimensionless relative linear response.
  Display RGB and human-observer XYZ require their own mappings.
- In the two-dimensional registration of Chapter 8, $x,y$ are positive to the
  right and down, $d_x,d_y$ are the displacements used to generate the data,
  and $s_x,s_y$ are the corresponding offsets searched from the observations.
  All are in px. Match $R(x,y)$ to $M(x+s_x,y+s_y)$. Hold $\Omega$ fixed across
  candidates. $\rho(\boldsymbol s)$ is a normalized correlation coefficient.
- A one-stop exposure difference is a factor of $2$ in radiant exposure, and
  $n$ stops correspond to a ratio of $2^n$.
- For intensity ratios in decibels, use $10\log_{10}$. For amplitude ratios,
  use $20\log_{10}$. The sensor dynamic range in this book is a ratio of
  electron counts. Following industry convention, we express it in decibels
  using $20\log_{10}$ and also give the value in stops using $\log_2$.

For calibration drift in Chapter 4, $\delta$ is a fixed offset on the electron
scale. In Equation (4.6a), $b$ is the background noise variance. The worked example
that runs through the book uses the fixed parameters from the preface, with any
changes stated explicitly.

## Local Symbols and Units

The ramp error calculation in Chapter 3 uses $\tau=t/T_\mathrm{scan}$, dimensionless
curvature $a$, and column voltage offset $b_j$ in V. The clock thresholds $v_k$
are in V, and $\Delta=V_\mathrm{FS}/L$ is the ideal LSB. INL is defined relative
to the fixed endpoint thresholds.

In Chapter 7, $Z_j,Z_c$ are independent standard normal variables, and $\sigma_c$
is the shared read noise in e$^-$ rms. $W$ is the white balance matrix and
$M_\beta$ is the example mixing matrix. After transformation, e_ref denotes a
scale referred back to input electrons.

The EI examples in Chapters 5 and 9 use $g=2^{s_E}$ for the EI multiplier,
$v$ for additional actual exposure compensation in stops, and $r$ for gain
before encoding. $Q_\mathrm{file}$ is the nominal continuous file ceiling
in e$^-$, $c_R,c_L$ are RAW and Log values in DN, and $d$ is the dimensionless
monitor code in the demonstration. Here $H$ is the number of stops above
middle gray. In wave optics, the same symbol denotes the OTF.

## Local Parameters in the Demonstrations

- In Chapter 2, $z_0,L_c$ are the entrance dead-layer thickness and the collection
  decay length, both in μm. The absorption penetration depth is $1/\alpha$.
- In Chapter 4, $M,N$ are the numbers of calibration and science frames, $b$
  is the mean bias after calibration in e$^-$, and $v_c,v_s$ are the single-frame
  variances. $s$ is the specified lower SNR criterion.
- In Chapters 6 and 17, $x,y$ are normalized image-field coordinates. $C,A,K$
  give the mean corner focus position, half the separation between directional
  foci, and sensor sag, all in μm. Here $z_0$ sets the global focus position.
- In the Chapter 7 interpolation example, $X_j$ is the independent noise on
  original samples of one color and $Y_i$ is the interpolated output, with
  digital values in DN. The white balance example instead uses the
  input-referred electron scale.
- In the local motion example of Chapter 8, $t_i$ is measured in units of one
  short exposure and $L$ is the expected electron count for a short exposure.
  The estimated weights use an initial estimate of $L$ from observations.
  The ground-truth calculation uses the known $L$.
- In Chapter 9, $T_k$ is the demonstration tone-mapping shoulder and $k$ its
  dimensionless start point. The capture ceiling $Q$ and display gain $g$
  are specified independently.
- In Chapters 12 and 13, $z,z_j,\Delta_j$ are positions and defocus on the
  same image-plane coordinate scale in μm, with $\Delta_j=z-z_j$.
  The quadratic phase coefficient for a circular pupil is
  $\beta_j=-\pi\Delta_j/(4N^2\lambda_j)$, with $\lambda_j$ also in μm.
  Normalize detection weights by intensity.
- In the Chapter 13 distortion example, $k$ and $r$ are dimensionless, and
  the local area scale factor is $(1+kr^2)(1+3kr^2)$.
- In Chapter 14, $a_b$ is the lens barrel's linear expansion coefficient in
  K$^{-1}$, and $b=dn/dT$ is measured in K$^{-1}$ in that thermal model.
  Chapter 4 uses the symbol for a bias in electrons.
- In Chapter 15, $A_4$ is in mm$^{-3}$, $z,r,R$ in mm, and $dz/dr$ is
  dimensionless. Sag differences are converted to μm in the figure.
- In Section 8.5, $u,\delta_i,a,\sigma_o$ are in px and $f$ is in cycles/px.
  $\boldsymbol c\in\mathbb R^{33}$ gives the real Fourier coefficients and
  $A$ is the forward observation matrix. Here $\lambda\ge0$ is the least-squares
  regularization parameter. Intensity and observation noise are on a relative
  linear scale.
- In Section 13.7, $u,v,\rho$ are dimensionless pupil coordinates obtained by
  dividing by the equal-area pupil radius $r_0$. The wavefront polynomial
  coefficients $c,s$ are in wavelengths and are rms coefficients only for
  the complete disk. $\Delta z$ is in μm and measures the displacement of
  the actual image plane relative to the nominal focal plane, positive along
  the image-side optical axis. In this propagation convention, positive
  $c$ corresponds to negative $\Delta z$.
- In Section 15.6, $(z,y)$ and signed radius of curvature $R$ are in mm.
  The global paraxial slope is $u=dy/dz$ and is retained on reverse
  propagation. $R_s,R_p$ are dimensionless power reflectances. The 41
  meridional rays have equal input weight. Power percentages refer to that
  discrete input. A two-dimensional pupil integral would require a different
  calculation.
- In the two-dimensional column banding experiment of Chapter 3,
  $Y_{y,j},Y^0_{y,j},D_{y,j}$ are the biased, offset-free, and calibration
  observations, respectively, in DN. $\widehat d_j$ is the calibration code
  difference relative to the stable reference columns, and $r_{y,j}$ is the
  residual error in DN. $V_\mathrm{cal}$ is in V. Reference column indexing
  starts at 0. The rms includes the residual mean.
- The repeated PTC experiment in Chapter 4 uses $K=24$ for the number of
  complete acquisitions. $\widehat g_k$ is the gain estimate from acquisition
  $k$. The two summaries $\overline g,s_g$ are the mean and the sample standard
  deviation with a $K-1$ denominator. Both are in DN/e$^-$. They characterize
  variation in the gain estimate across acquisitions.
- In the multifrequency texture example of Chapter 7, $a_\ell$ is a
  dimensionless intensity amplitude, $f_{x,\ell},f_{y,\ell}$ are in cycles/px,
  and $\phi_\ell$ is in cycles. $w,\sigma_o,d$ are the pixel integration width,
  the optical Gaussian standard deviation, and the lateral shift, all in px.
  $H_\ell$ is the corresponding amplitude multiplier. Equivalent RGB values
  are defined on the effective image after filtering.

In Chapter 18, $D_\mathrm{EP},D_a,M_\mathrm{EP}$ are the entrance pupil diameter,
the physical aperture-stop diameter, and the magnitude of the pupil
magnification of the front group, respectively. $\ell,\alpha,D_\mathrm{clear}$
are the length, half field angle, and clear diameter of the empty front space
with no refraction. In an empty image-side segment, $u_c,u_a$ are the chief-ray
slope and the marginal-ray slope's deviation from it, expressed as the half-width
in slope. $R_\mathrm{rear}$ is the required clear semi-aperture at that section.
$M_b,\rho_g,D_b,t_b$ give the mass, density, diameter, and thickness of a cylindrical
blank. $M\ge1$ is the teleconverter magnification. $f_c<0$ is the focal length of
the negative group, $\delta$ is its axial distance to the original focal plane,
and $q$ is its distance to the new image plane, all in mm. $e$ is the additional
empty extension. $m_0,m$ are the nonnegative magnification magnitudes in the
extension-tube formulas. The reverse-mounting sketch gives signed lateral
magnification separately. $N_\mathrm{eff}$ is the paraxial f-number of the
image-side cone in the stated pupil model. $p_s,n_s,n_\mu$ are the screw lead, full
steps per revolution, and microsteps per full step. $m_g$ is the mass of the moving
lens group, and $K_F$ is the voice-coil force constant in N/A.

For digital compensation in Chapter 16, $(X,Y)$ are reference scene coordinates,
$(x,y)$ are coordinates centered on the original frame, and $(u,v)$ are output
coordinates. All are measured using the same pixel pitch. $a_t,d_t$ are the true
scale and horizontal displacement, quantities with hats are the given estimates,
and $K$ is the fixed target scale. Bilinear sampling stays within the convex hull
of the original pixel centers. Missing regions are excluded from the RMSE. For
veiling glare in Chapter 15, $\mu_H,\mu_L,b$ are expected electron counts per pixel.
Subtract the mean background and account for the count variance as separate steps.

In the actuator playback of Chapter 18, $r_c$ is the commanded number of revolutions,
$N_c=n_sn_\mu$ is the number of microsteps per revolution, $q$ is the theoretical
axial position after quantization, and $b_h$ is reversal backlash in mm. The parameter
$T$ of the two-stage voice-coil pulse is in seconds, with $\tau=t-T$. For mass in kg,
displacement, velocity, and acceleration are in m, m/s, and m/s². In the ultrasonic
model, $R,h,A$ are the mean ring radius, thickness, and amplitude. $\phi,n,\omega,\sigma$
are the material angular coordinate, circumferential mode number, angular frequency,
and propagation direction. $u,w$ are the tangential and normal displacements.
The drive frequency is $f_d=\omega/(2\pi)$ and $\gamma=hn/(2R)$. The magnified
display geometry and the physical values have separate labels.

In the Chapter 16 lens cross sections, L numbers the glass elements, G groups them
by air spaces, and S numbers the actual refracting surfaces. The paraxial optical
power of a single interface is $\Phi_s=(n_R-n_L)/R$, and $R>0$ places the center
of curvature to the right. Compute the combined power of a cemented group or
functional section separately. In a prescription table, $n_D$ is the reference
refractive index of the original table. To rescale to a common 50 mm focal length,
multiply all lengths by one common factor and retain the original refractive
indices.

## Local Notation for Focus, Motion, and Diffraction

- In the CDS example of Chapter 3, $w,\tau$ are the rectangular averaging
  width and separation between sample centers in seconds. $v_k$ is the temporal
  variance in V² of the $k$th random-phase spectral line. Here
  $\operatorname{sinc}(x)=\sin x/x$.
- In Chapter 6, $R_\alpha$ is a two-dimensional rotation by $\alpha$, and
  $\omega$ is the rotor's angular velocity in rad/s. A row image is the
  time average over its exposure window.
- In Chapter 8, $f_\mathrm{px}$ is focal length in pixels and $X,Z,\Delta X$
  are all in m. $K$ is the camera intrinsic matrix and $R$ is the viewing
  rotation. The conversion gain uses $K$ in the sensor chapters.
- In the Chapter 12 diffraction-spike example, $N=f/(2a)$ uses the radius
  $a$ of the circle circumscribing the aperture. The actual areas of
  regular polygons and apertures with rounded transitions are listed
  separately. The PSF is again normalized to unit total flux.
- In Equation (13.5), $u,v,d,r$ are the normalized pupil coordinates,
  the offset between the circles, and the radius ratio. $c$ gives the
  defocus in waves at the edge relative to the center. The Zernike rms
  coefficients have their own convention. The clipped point image is
  normalized to fixed incident illumination. Its integral over the full
  field is the intersection area divided by $\pi$.
- In Chapter 16, $\sigma$ is the rms horizontal displacement in px after
  removal of the mean. $\nu$ is in cycles/pixel and time is normalized to
  one exposure. A fixed shift changes the phase while the mean-subtracted
  rms stays fixed.
- In Chapter 17, $a,r$ give the strength and integer radius in px of a
  horizontal three-tap sharpening filter. $G(\nu)$ is its discrete frequency
  gain. The blur kernel, sharpening kernel, and display clipping are
  specified separately.
- In Chapter 18, $b,p,g$ are the half-pupil strip width, pixel pitch, and
  axial shift of the lens group in mm. $d$ is the split-pupil displacement
  in px. $\gamma$ is the dimensionless fraction of the correction applied
  in a control step. The ultrasonic ring example uses the symbol for a
  thickness ratio.

In the continuous aperture description in Chapter 12, $\boldsymbol e_j,\boldsymbol m_j$
are the directed edge displacement vectors and edge midpoints in the normalized
pupil. $A$ is the normalized pupil area, and $F(\boldsymbol k)$ is the complex
integral over that aperture. $\boldsymbol k=\pi\boldsymbol r/(\lambda N)$ is
dimensionless. The complex pupil demonstration uses a focal length of 50 mm for
its aperture size examples. The aperture plot is 30 mm wide and the PSF plot is
48 μm wide. $U/A$ is normalized by the sampled pupil area. “Accumulating strips”
shows the summation order of the calculation. The displayed sequence does not
model propagation in time or changes in the physical aperture opening.

## Illumination Timing, Beam-Splitting Filters, and Cover Glass

The Chapter 6 derivations use seconds, and the demonstration panels use
milliseconds. The plots express radiant exposure in
$E_\mathrm{ref}\,\mathrm{ms}$. The PWM example holds time-averaged irradiance
fixed. The single-flash example holds the total radiant exposure of one
pulse fixed.

In the OLPF example of Section 12.4, $d$ is the distance between the centers
of the two secondary images, in the same length unit as the pixel pitch $p$.
$k_x,k_4$ are the two-point and four-point shift kernels of unit total mass.
$H_2,H_4$ are the corresponding signed OTFs. The frequencies
$f_x=p\nu_x,f_y=p\nu_y$ are in cycles/px. The square-pixel integration width
is $wp$, with $w\in[0,1]$.

Section 13.8 uses $L,z_p,t$ for the convergence position without a plate, the
position of the plate's front surface, and its thickness, all in mm, with
$0<z_p<z_p+t<L$. Setting $t=0$ removes the plate. $y_0$ is the meridional
height in the reference pupil plane, $u=-y_0/L$ is the incident slope, and
$i,r$ are the angles of incidence and refraction, satisfying $\sin r=\sin i/n$.
$\Delta(i),\Delta_0$ give the rearward focus shift for each pupil height and
its paraxial limit, respectively, as in Equations (13.6)–(13.7).
$\delta_{\rm mer}$ is the rearward image-plane shift minimizing the rms
intercept error for the specified meridional rays and weights. See Equation
(13.9). The best focus by maximum Strehl optimizes a different quantity.
