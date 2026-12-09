# Chapter 12. Diffraction, PSF, OTF, MTF, and Sampling

As you stop down a lens, the edges of the image may sharpen at first. Stop down farther and fine textures can begin to soften even in the center. The initial improvement often comes from reducing aberrations. At smaller apertures, diffraction also matters. Even an ideal, aberration-free lens forms a spot of finite size from a point source. The point spread function (PSF) describes the intensity distribution of that spot in the image plane. The optical transfer function (OTF) and modulation transfer function (MTF) describe how the lens transfers different spatial frequencies. Pixel-area integration and discrete sampling further change the detail the camera records. Chapter 11 used the ideal paraxial ray intersection to locate the nominal image plane. Here we calculate the point-image intensity on that plane.

## 12.1 From the Pupil Function to the Point Spread Function

Consider monochromatic light from a single object point. Light arriving at the same image point from different parts of the pupil interferes constructively or destructively according to its phase. A complex number describes amplitude and phase together. Sum the complex amplitudes to obtain $U$, then take the squared magnitude $|U|^2$ to obtain the intensity. The pupil function describes the amplitude and phase of the wave at each point in the pupil plane. Integrating the propagated contributions of the entire pupil gives the complex amplitude in the image plane.

Use a scalar, monochromatic, paraxial model. Begin with imaging at the back focal plane of an ideal thin lens in air, with the pupil in the lens plane. Write the physical pupil coordinates as $\boldsymbol\xi$, in the same length units as $f,\lambda$. After removing the reference phase of ideal focusing, the Fraunhofer form of the complex pupil function is

$$
P(\boldsymbol\xi)
=A(\boldsymbol\xi)
\exp\left(\frac{2\pi i}{\lambda}W(\boldsymbol\xi)\right), \tag{12.1}
$$

Here $A$ is amplitude transmittance and $W$ is the optical path difference relative to the ideal reference wavefront. For an ideal, aberration-free circular pupil, $A=1,W=0$ inside the pupil, and the pupil function is zero outside it. Where $A=0.5$, for example, the transmitted intensity is one-quarter of what it would be at $A=1$. Changing only $W$ to $\lambda/2$ leaves the magnitude of the amplitude constant and increases the phase by $\pi$. The propagation formula uses physical pupil coordinates. If you use $\boldsymbol\rho=\boldsymbol\xi/a_p$, where $a_p$ is the pupil radius, multiply the Fourier variable by $a_p$ accordingly.

The image-plane complex amplitude is proportional to the Fourier transform of $P$. The intensity point spread function (PSF) for incoherent imaging is

$$
h(\boldsymbol r)
=\frac{|\widehat P(\boldsymbol r/(\lambda f))|^2}
{\displaystyle\int_{\mathbb R^2}
|\widehat P(\boldsymbol r'/(\lambda f))|^2
\,d^2\boldsymbol r'}.                                   \tag{12.2}
$$

A nonzero, square-integrable pupil of finite area gives a finite, positive normalization denominator. Since $\int h(\boldsymbol r)d^2\boldsymbol r=1$, the units of $h$ are inverse image-plane area. The Fourier argument in Eq. (12.2), $\boldsymbol r/(\lambda f)$, has units of inverse length, as required for physical pupil coordinates. A compound lens requires the corresponding exit pupil and propagation scale. In close-up photography, use the working f-number in the diffraction formulas below.

In ordinary photography, intensities from different object points generally add incoherently. First map the ideal image into image-plane coordinates using the geometric magnification to obtain the ideal intensity image $o$. Where the response is locally shift-invariant, the actual intensity image is the convolution

$$
i=o*h.                                                     \tag{12.3}
$$

Off-axis aberrations make $h$ vary with image height, so a single convolution can no longer describe the whole image. Lens MTF charts therefore show how the curves vary with image height.

Here “incoherent” means that there are no stable mutual-coherence terms between different object points. Light from a single object point still adds in amplitude across the pupil. If a coherent complex amplitude $u$ describes the object plane, the local model first computes the image-plane field $u*g$ and then takes $|u*g|^2$, where $g$ is the amplitude point response. In general this differs from $|u|^2*h$. For the same uniform circular pupil in the same physical image-plane coordinates, the coherent amplitude transfer function is a rescaled pupil function, with a cutoff along an axis at $1/(2\lambda N)$. The incoherent intensity OTF comes from the pupil autocorrelation and has the cutoff $1/(\lambda N)$ given by Eq. (12.8). The cutoffs refer to different kinds of input, so their ratio does not directly quantify a gain in detail.

On a first reading, you can treat the PSF as the intensity image of a point source, work through the OTF and MTF definitions and the sinusoidal grating calculation in Eq. (12.6), and then turn to the scale examples in §§12.3–12.4. With Appendix A in hand, return to the complex-pupil autocorrelation proof and the two-wavelength integration. Those calculations establish the conditions under which the model applies.

## 12.2 OTF and MTF

**Definition 12.1.** The optical transfer function (OTF) is the Fourier transform of the PSF.

$$
H(\boldsymbol\nu)=\widehat h(\boldsymbol\nu).
$$

Its magnitude is the modulation transfer function, $\mathrm{MTF}=|H|$, and its phase is the phase transfer function. For a normalized PSF, $H(0)=1$.

Normalization divides out the total radiant flux so that the response describes the spatial distribution of light in the image plane. Thus $H(0)=1$ gives unit response at zero frequency. Account for transmission losses separately using the energy budget in Chapter 1.

**Proposition 12.2 (The Incoherent OTF as the Normalized Autocorrelation of the Complex Pupil).** Write the pupil function in physical coordinates $\boldsymbol\xi$. Under Fraunhofer conditions,

$$
H(\boldsymbol\nu)=
\frac{\int P(\boldsymbol\xi)
P^*(\boldsymbol\xi+\lambda f\boldsymbol\nu)\,d^2\boldsymbol\xi}
{\int|P(\boldsymbol\xi)|^2\,d^2\boldsymbol\xi}.            \tag{12.4}
$$

**Proof.** Let $\boldsymbol a=\lambda f\boldsymbol\nu$ and translate the pupil function to obtain $P_{\boldsymbol a}(\boldsymbol\xi)=P(\boldsymbol\xi+\boldsymbol a)$. A change of variables in the Fourier transform gives

$$
\widehat{P_{\boldsymbol a}}(\boldsymbol q)
=e^{2\pi i\boldsymbol q\cdot\boldsymbol a}\widehat P(\boldsymbol q).
$$

Take the Fourier transform of Eq. (12.2) and substitute $\boldsymbol r=\lambda f\boldsymbol q$. The area factor $(\lambda f)^2$ cancels between numerator and denominator, giving

$$
\begin{aligned}
H(\boldsymbol\nu)
&=\frac{\int |\widehat P(\boldsymbol q)|^2
e^{-2\pi i\boldsymbol q\cdot\boldsymbol a}\,d^2\boldsymbol q}
{\int |\widehat P(\boldsymbol q)|^2\,d^2\boldsymbol q}\\
&=\frac{\int\widehat P(\boldsymbol q)
\widehat{P_{\boldsymbol a}}^{\,*}(\boldsymbol q)\,d^2\boldsymbol q}
{\int |\widehat P(\boldsymbol q)|^2\,d^2\boldsymbol q}.
\end{aligned}
$$

Use Plancherel's identity from Appendix A to convert the numerator and denominator back to the pupil plane, which yields Eq. (12.4). Square integrability ensures that these inner products exist and gives $H(0)=1$. $\square$

For an aberration-free circular pupil, $P$ is the indicator function of a disk. The numerator in Eq. (12.4) is then the overlap area of two shifted disks. With wavefront aberration, phase factors also contribute to the correlation integral, so the geometric overlap area alone is insufficient.

By the convolution theorem, Eq. (12.3) becomes

$$
\widehat i(\boldsymbol\nu)
=H(\boldsymbol\nu)\widehat o(\boldsymbol\nu).            \tag{12.5}
$$

Take $\bar o>0$, $0<m_o\le1$, and a positive frequency $\nu>0$. When the nonnegative sinusoidal grating $o(x)=\bar o[1+m_o\cos(2\pi\nu x)]$ passes through the normalized linear system of this section, its modulation becomes $m_i=|H(\nu)|m_o$. Thus

$$
\mathrm{MTF}(\nu)=\frac{m_i}{m_o},
\qquad
m=\frac{I_{\max}-I_{\min}}{I_{\max}+I_{\min}}.                  \tag{12.6}
$$

MTF measures contrast transfer at a specified frequency. Low frequencies contribute to the contrast of large structures, while high frequencies contribute to fine detail and edges. Phase reversals, differences between color channels, and nonlinear sharpening require more information than the magnitude of the transfer function supplies.

## 12.3 The Diffraction Limit of an Ideal Circular Aperture

An ideal circular pupil produces an Airy pattern. The radius of the first dark ring is

$$
r_1\approx1.22\lambda N,
$$

The full radial intensity profile is

$$
\frac{I(r)}{I(0)}
=\left[
\frac{2J_1\!\left(\pi r/(\lambda N)\right)}
{\pi r/(\lambda N)}
\right]^2,                                                \tag{12.7}
$$

Here $J_1$ is the Bessel function of the first kind of order one. Its first positive zero is $3.8317\ldots$, so $r_1=(3.8317/\pi)\lambda N=1.2197\ldots\lambda N$.

![Figure 12.1. Airy point spread function of an ideal circular aperture](figures/numbered/12_airy_psf.svg)

*Figure 12.1. Rings outside the central spot carry some of the energy. The “Airy diameter” usually means the diameter of the first dark ring. The pattern extends beyond that diameter. The horizontal axis on the right is $u=\pi r/(\lambda N)$, whose first zero is about 3.8317. The left panel applies a square-root mapping to the peak-normalized intensity to make weak rings visible. The right panel uses linear intensity, which is the quantity to integrate for energy. Both panels use the same Airy function. The orange circle and dashed orange line mark the same first dark ring.*

The diameter of the first dark ring is about $2.44\lambda N$. The cutoff frequency of the incoherent OTF for a circular aperture is

$$
\nu_c=\frac1{\lambda N}.                                 \tag{12.8}
$$

Let $\rho=\nu/\nu_c$. For $0\le\rho\le1$, the ideal circular-aperture MTF is

$$
\mathrm{MTF}_\mathrm{diff}(\rho)
=\frac2\pi\left[\cos^{-1}\rho-\rho\sqrt{1-\rho^2}\right], \tag{12.9}
$$

The MTF is zero for $\rho>1$. Equation (12.9) is the overlap area of two unit disks separated by $2\rho$, divided by the area of one disk. This construction gives the pupil autocorrelation.

The overlap consists of two circular segments. Each sector has a half-angle of $\cos^{-1}\rho$, so the two sectors have a combined area of $2\cos^{-1}\rho$. Subtract the combined area of the two triangles, $2\rho\sqrt{1-\rho^2}$, and divide by the disk area $\pi$ to obtain Eq. (12.9). This is the incoherent intensity transfer result. Coherent illumination has its own amplitude transfer model and cutoff frequency.

![Figure 12.2. Ideal diffraction MTF at different f-numbers](figures/numbered/12_diffraction_mtf.svg)

*Figure 12.2. The horizontal axis is in lp/mm in the sensor plane. At a fixed wavelength, increasing the f-number lowers the cutoff frequency. The curves exclude geometric aberrations, obstruction, spectral weighting, and sensor sampling.*

**Example 12.3 (f/8 and 6 µm Pixels).** Take $\lambda=0.55\ \mu\mathrm m$ and $N=8$. The diameter of the first dark ring of the Airy pattern is

$$
2.44\lambda N\approx10.74\ \mu\mathrm m,
$$

Compared with a $6\ \mu\mathrm m$ pixel, this diameter is about $1.79$ times as large.

The diffraction cutoff frequency is $1/(0.00055\times8)\approx227$ lp/mm, and the sensor Nyquist frequency is $1/(2\times0.006)=83.3$ lp/mm. A cutoff above Nyquist still allows the MTF to fall below $1$ at Nyquist. At $\rho=83.3/227=0.367$, the diffraction MTF is about $0.54$. Multiply by the full-fill rectangular pixel response at that frequency, $2/\pi$, to get a presampling response of about $0.54\times0.637\approx0.35$. An Airy diameter spanning one or two pixels therefore marks no abrupt transition. Contrast declines continuously with spatial frequency.

For a broad spectrum, first combine the OTFs. Suppose the object's spatial structure is separable from its spectrum. Let $w(\lambda)\ge0$ account for the source, transmission, and channel response, with $\int w>0$. Incoherent addition of the intensities at different wavelengths gives

$$
H_\mathrm{poly}(\boldsymbol\nu)
=\frac{\int w(\lambda)H_\lambda(\boldsymbol\nu)\,d\lambda}
{\int w(\lambda)\,d\lambda},\qquad
\mathrm{MTF}_\mathrm{poly}=|H_\mathrm{poly}|.               \tag{12.9a}
$$

This follows by taking the Fourier transform of the sum of the weighted PSFs. Different wavelengths may have different amounts of defocus and lateral shift, so the OTFs may have different phases. Averaging the MTF magnitudes at each wavelength generally gives a different result. For a colored object whose spectrum varies with position, model each channel using the local spectrum.

### Point Images and Transfer Functions for Two Spectral Lines

First specialize Eq. (12.9a) to two spectral lines. Let $a\in[0,1]$ be the fraction of the detected signal from line B, with $1-a$ from line A. These weights already account for the source, transmission, and detection channel. The two spectral lines share the same object structure and add incoherently in intensity. In common image-plane coordinates and at the same spatial frequency,

$$
h_\mathrm{mix}=(1-a)h_A+a h_B,\qquad
H_\mathrm{mix}=(1-a)H_A+aH_B,\qquad
\mathrm{MTF}_\mathrm{mix}=|H_\mathrm{mix}|.            \tag{12.9b}
$$

To isolate the spatial phase, shift the normalized point image for B along $x$ by $\delta$ while keeping its shape fixed. Substitute $x'=x-\delta$ in its Fourier integral to obtain $H_B(\nu_x,\nu_y)=H_{B,0}(\nu_x,\nu_y)\exp(-2\pi i\nu_x\delta)$. If $\nu_x$ is in lp/mm, express $\delta$ in mm.

To check the order of summation and taking the magnitude, use two equally weighted incoherent components at 550 nm, both with an f/8 circular pupil. At 100 lp/mm, set $\delta=5$ µm. Then $\nu_x\delta=1/2$, so the two OTFs have opposite signs and the correctly combined value is zero. Taking the magnitudes first and then averaging would instead give the monochromatic MTF. The phase here is the OTF phase associated with a spatial displacement of the image pattern. The two optical fields contribute incoherently, and the PSF intensity remains the sum of two nonnegative point images.

Begin with equal weights and a 5 μm shift of the point image for B. Select “A only” and “B only” to identify the two complex OTFs, then return to equal weights. Select “Same wavelength · phase cancellation” and look at the two opposing vectors at 100 lp/mm. Finally, set only the shift to zero and compare intensity superposition with addition of the complex OTFs.

<div data-mb-component="spectrum">

![Interactive demonstration of combining point-image intensities and complex OTFs for two spectral lines on a common image-plane scale](figures/experiments/spectrum/fallback.svg)

*Interactive demonstration. At f/8, A is 500 nm and B is 650 nm. Each contributes half the detected signal, and the point image for B is shifted laterally by 5 µm. Each monochromatic PSF is normalized over the full two-dimensional image plane. Green indicates the weighted result. The OTF plot also shows the real and imaginary parts and, for comparison, the incorrect result from averaging magnitudes. The PSF plot shows only the $y=0$ cross section, with the horizontal axis fixed at ±40 μm. The OTF frequency axis spans 0–400 lp/mm. The PSF vertical axis adapts to the current peak, so compare densities by reading the scale in μm$^{-2}$.*

</div>

For each spectral line, the model uses the Airy density and disk-overlap OTF for a uniform, aberration-free circular pupil. An explicit linear pupil phase produces the lateral shift. Independent continuous pupil integration checks the point-image readings, and direct integration over the pupil overlap checks the complex OTF. First express both wavelengths on the same image-plane scale before you add their sampled arrays. The combination formula applies to the separable spectrum assumed here. Modeling a colored scene, axial chromatic aberration, or a real lens requires additional inputs.

### The Complex Pupil, Complex Amplitude, and Transfer Function

At $\lambda=550\ \mathrm{nm}$ and $N=8$, $\lambda N=4.4\ \mu\mathrm m$, the first dark ring has radius about $5.37\ \mu\mathrm m$, and the cutoff is about $227.27$ lp/mm. At half the cutoff frequency, the overlap of the two circular pupils is $0.3910$ of a pupil's area, so the OTF and the MTF are both $0.3910$. These readings check the image-plane length scale, the frequency scale, and the intensity normalization together.

Select f/4 and f/16 to compare aperture diameter and point-image spread in fixed viewing windows. Then select “Center: in phase” and “First dark ring: cancellation.” The strip-by-strip playback shows the amplitude sum for the current image point, marked by the yellow crosshair. The full PSF and OTF remain displayed throughout.

<div data-mb-component="pupil">

![Interactive demonstration of the complex pupil, complex amplitude, PSF, and OTF, with a circular-pupil ground-truth comparison](figures/experiments/pupil/fallback.svg)

*Interactive demonstration. The wavelength is 550 nm and the aperture is f/8. The focal length is fixed at 50 mm for the aperture example. The circular aperture diagram spans 30 mm and the point image spans 48 μm. The yellow crosshair, the complex-amplitude sample, and the vertical line on the profile mark the same point. Select the texture frequency separately in lp/mm. Grayscale views share a reference white point. Dark-ring enhancement affects the display only.*

</div>

Switch between f/4 and f/16. At a fixed focal length of 50 mm, the aperture diameter decreases from 12.50 mm to 3.125 mm. At the same 550 nm wavelength, the radius of the first dark ring increases from 2.68 μm to 10.73 μm. The diagram scales remain fixed so you can compare how the aperture contracts and the point image spreads. Changing the wavelength leaves the aperture size fixed and changes the diffraction scale through $\lambda N$. The PSF describes the distribution per unit total flux. To find how much light is collected at a fixed illumination, also account for the aperture area.

Next, select “Center: in phase” or “First dark ring: cancellation” and play the strip sum. The pupil is divided into 32 strips, each contributing a complex number to the same image point. The blue polyline traces the cumulative sum, and the orange line gives the current total. An orange pupil strip and the local slider mark the current step. The full aperture stays fixed. At the center, the strips add in phase. Near the first dark ring, the complete sum is close to zero. Intensity is the squared magnitude of the complete amplitude sum. The point image and OTF always represent the full aperture, while strip playback shows how the amplitude at one point is formed.

Drag the sampling position in the image plane to move the yellow crosshair, the vertical line on the profile, and the phasor for that point. The aperture and full PSF stay fixed. The texture-frequency slider moves the OTF probe. Select “f/8 half cutoff” to verify the response of about 0.3910 at 113.64 lp/mm. Above the cutoff, the circular pupils cease to overlap and the transfer is zero.

The circular-aperture point image uses the continuous Airy integral, and the normalized profile retains independent FFT samples. The interface identifies the common white point for the unit-flux grayscale views and separately labels the normalized profile used to compare widths. The FFT comparison uses a 128-cell pupil, zero-padded by a factor of four to $512\times512$. The image-plane spacing is $\Delta x=\lambda N/4$ and the OTF frequency spacing is $\Delta\nu=\nu_c/128$. The continuous profile and numerical grid are drawn separately. “Independent ground truth and numerical accuracy” lists the pupil area error, the discrete Parseval check, $\sum h\Delta x^2$, the direct pupil autocorrelation, and the continuous disk reference. Zero padding refines the image-plane spacing. The discretization error at the aperture boundary remains.

### From a Point Image to a Two-Dimensional Pattern

When a point image has a tail to the right, the same directional blur affects fine lines and dot arrays. In a locally shift-invariant, incoherent model, each input position contributes a shifted intensity PSF. Summing these contributions gives the convolution. We apply this model to known dot arrays or fine lines and then integrate over pixel area.

The initial dot array is processed with an aberration-free PSF and pixel integration. Select “Aberration-free fine lines,” then “Coma and fine lines.” Only coma changes. Look at how the tail direction affects panels 3 and 4. To study pixel size, hold the PSF and pattern fixed and vary the pixel side length on its own. The “Defocus and large pixels” preset changes both quantities together.

<div data-mb-component="psf-image">

![Interactive demonstration of a known two-dimensional pattern, linear convolution with a finite PSF, and sampling over pixel area](figures/experiments/psf-image/fallback.svg)

*Interactive demonstration. The initial pattern is a dot array with no aberrations at 550 nm and f/8. The input and convolution panels use a fixed linear range of 0 to 1, followed by gamma 2.2 for display. The PSF is shown relative to its own peak. The pattern spans 52.8 × 52.8 μm, with a default pixel pitch of 2.2 μm.*

</div>

The horizontal coordinate increases to the right and the vertical coordinate downward. The fine-grid spacing is fixed at $\Delta=1.1\ \mu\mathrm m$. Take the central $33\times33$ cells of the propagation result for a circular pupil 32 cells in diameter, zero-padded by a factor of four. Let $h_{ab}$ be the original discrete PSF and $\mathcal W$ the selected region. Define the dimensionless weights by

$$
c=\sum_{(a,b)\in\mathcal W}h_{ab}\Delta^2,\qquad
K_{ab}=\frac{h_{ab}\Delta^2}{c},\qquad
J_{ij}=\sum_{(a,b)\in\mathcal W}K_{ab}I_{i-a,j-b}.       \tag{12.9c}
$$

$I$ is the normalized linear intensity array, extended by zero outside the image. The interface reports the fraction $c$ of energy retained by the truncation separately. After renormalization, $\sum K_{ab}=1$, so the full convolution satisfies $\sum J=\sum I$. This follows by interchanging the two finite sums and shifting the input indices. When only the central window is displayed, convolution energy outside that window is still clipped. The sum in the displayed window should retain this loss. Here $c$ is a fraction relative to the full discrete field. An exact bound on the tail of the continuous circular-pupil response would require a separate calculation.

The FFT algorithm first zero-pads both arrays to $128\times128$, enough to accommodate all $48+33-1=80$ cells of the full linear convolution, and then crops the center. At the location indicated by the blue box, it also sums the products in Eq. (12.9c) term by term and compares with the FFT result. With insufficient padding, circular convolution would wrap content from one side to the other. The padding here prevents that wraparound.

Set the pixel side length to $b\Delta$ with $b=1,2,3,4$. Treat the intensity as constant within each fine cell and average each $b\times b$ region to obtain one pixel reading. The display retains the original image-plane extent. This integration is exact for the stated fine-grid model and still has discretization error relative to a continuous optical image. Playback moves only the probe that checks the convolution value. The full pattern and PSF stay fixed.

### Comparing Spectral Lines in a Common Image Plane with Axial Chromatic Aberration

Let the three spectral lines focus at $z_j$ and let $z$ be the common observation plane. The defocus is $\Delta_j=z-z_j$, in μm. For a uniform circular pupil in the scalar paraxial model, omitting the piston phase, which does not affect intensity, define $P_j(\rho)=\exp(i\beta_j\rho^2)$ with $\beta_j=-\pi\Delta_j/(4N^2\lambda_j)$. Express $\lambda_j$ in μm as well. The sign follows from the decrease in paraxial propagation phase as the image plane moves rearward. See §13.7 for the derivation. The equal-area radial variable $s=\rho^2$ is uniformly distributed over the circular pupil, so the normalized on-axis amplitude is

$$
A_j(0)=\int_0^1e^{i\beta_js}\,ds
=e^{i\beta_j/2}\frac{\sin(\beta_j/2)}{\beta_j/2}.
$$

At zero defocus, the continuous limit is 1. The uniform circular pupil in this section has only pure defocus. Reversing the sign of defocus conjugates the complex pupil, and circular symmetry then leaves the PSF and the real OTF unchanged. With spherical aberration of fixed sign, as in Chapter 13, the two sides of focus can behave differently. After normalizing to unit energy over the full plane, the on-axis PSF density is $\pi|A_j(0)|^2/[4(\lambda_jN)^2]$ in μm$^{-2}$. The off-axis profile follows by taking the squared magnitude of the complex amplitude integral $\int_0^1e^{i\beta_js}J_0(\pi r\sqrt{s}/(\lambda_jN))\,ds$. The integral provides an independent check against the closed-form on-axis result.

Compare “Green only, in focus” and “Three lines · green focal plane” first. Keep the image plane and f-number fixed, adding only the other two spectral lines. Then drag only “Selected image plane” to find where the combined point image and the MTF are best by their respective criteria. The best focus positions reported below apply to the specified objectives. Other spatial frequencies may reach their maxima elsewhere.

<div data-mb-component="chromatic-focus">

![Interactive demonstration of combining PSFs and signed OTFs for three spectral lines with axial chromatic aberration](figures/experiments/chromatic-focus/fallback.svg)

*Interactive demonstration. The 450, 550, and 650 nm lines have detection weights of 1:2:1 and focal planes at −40, 0, and +40 μm, at f/8. The PSFs are combined in intensity in common physical coordinates. The signed OTFs are weighted and summed before taking the magnitude.*

</div>

The OTF is independently integrated over the intersection of the shifted circular pupils. If the horizontal pupil shift is $a$, the phase difference is $\beta_j[\rho_x^2+\rho_y^2-(\rho_x+a)^2-\rho_y^2]
=-\beta_j(2a\rho_x+a^2)$. Integrate first along the vertical direction to obtain the intersection height, then use one-dimensional quadrature along the horizontal direction. The real part can be negative, so averaging individual MTFs would lose information needed for the combined response. Independent two-dimensional Cartesian quadrature over the intersection checks this reduction. At zero defocus, the model recovers the analytic disk-overlap expression.

The focus positions are assigned directly for the spectral lines. Predicting them from the glasses would require a complete lens prescription. As you move the observation plane, the largest on-axis value and the maximum MTF at a given frequency can occur at different positions. Chapter 13 uses the same experiment to explain how focus depends on the objective.

### Straight Aperture Edges and Diffraction Spikes Around Point Sources

Even an in-focus point source can have long, narrow spikes in particular directions. Diffraction at the stop edges can produce these spikes. Chapter 15 discusses ghosts formed by double reflections, a separate mechanism. Along the tangent to a long straight edge, contributions to the complex amplitude cancel rapidly. They vary more slowly along the normal, so diffraction structure far from the center tends to extend along the edge normals. Each edge of a regular $n$-gon produces a pair of opposing directions. With an even number of sides, opposite edges are parallel and their directions coincide, usually giving $n$ spikes. With an odd number of sides, there are no parallel opposite edges, usually giving $2n$ spikes. The visibility of the spikes depends on the intensity threshold, wavelength, and degree of edge rounding.

Compare “Straight-edged heptagon” and “Straight-edged octagon.” Match the blue edge on the left with the normals marked on the right, then rotate the aperture by 15°. Gradually round the straight edges and watch the concentrated spikes weaken. The f-number controls the image-plane scale. Changing the number of displayed intensity decades changes the display range only and adds no energy.

<div data-mb-component="starburst">

![Interactive demonstration of a regular iris aperture, transition to rounded edges, and diffraction spikes at a common scale](figures/experiments/starburst/fallback.svg)

*Interactive demonstration. The wavelength is 550 nm and the aperture has seven straight edges, with a circular f/8 reference. The image window stays fixed at 177.1 μm. The continuous outline and the diffraction field use the same aperture. A blue edge and dashed blue lines identify a straight edge and its two normal directions. A shared white point and a logarithmic display reveal faint spikes. The geometric area and the energy in the finite image window are reported separately.*

</div>

The demonstration continuously varies the radial boundary from a regular polygon to a circle. As the edges curve, weak light concentrated along a few normals gradually spreads out. Rotating the aperture rotates the diffraction pattern with it. Changing the f-number changes its scale on the same μm coordinates. Here $N=f/(2a)$ is defined using the circumscribed radius $a$. The actual area is reported separately because it varies with aperture shape.

This panel follows the chapter's unit-integral PSF convention to compare patterns at equal total flux. At fixed incident illumination, multiply by the flux transmitted by the aperture to obtain actual energy. The off-axis cat's-eye panel in Chapter 13 directly retains the loss of energy from clipping. Logarithmic display makes faint structure visible but cannot be used to read relative exposure directly from the displayed brightness.

The left panel draws the continuous boundary. The calculation integrates edge by edge for straight-sided apertures, approximates the transition to round edges with short line segments, and recovers the Bessel integral for a circular aperture. As a result, the rotating aperture avoids the stair steps of a coarse Cartesian grid. The original FFT and an independent polar-coordinate area integral provide numerical comparisons. See the [source notes](CHAPTER_SOURCE_NOTES.md#continuous-apertures-and-fixed-physical-scales) for boundary formulas and convergence methods.

## 12.4 Pixel Aperture and Sampling MTF

An ideal rectangular pixel whose width equals the pitch $p$ first integrates intensity over its area. The normalized one-dimensional aperture MTF is

$$
\mathrm{MTF}_\mathrm{pixel}(\nu)
=\left|\frac{\sin(\pi p\nu)}{\pi p\nu}\right|.           \tag{12.10}
$$

At the Nyquist frequency $\nu_N=1/(2p)$, the value is $2/\pi\approx0.637$. If the effective sensitive width is smaller than the pitch, the aperture MTF falls more slowly, leaving more energy above Nyquist and raising the risk of aliasing. Microlenses and charge diffusion change the actual response.

In a linear, shift-invariant model where the stages can be represented by successive convolutions, the presampling system OTF is the product

$$
H_\mathrm{sys}=H_\mathrm{lens}H_\mathrm{OLPF}H_\mathrm{pixel}H_\mathrm{motion}. \tag{12.11}
$$

Begin at f/8 with 6 μm pixels and a probe frequency of 40 lp/mm. Compare f/4 and f/16, changing only the aperture, and see which of the optical and pixel curves changes. Then select “Set to Nyquist frequency” and change the pixel pitch to see where the vertical line moves. Nyquist marks the sampling boundary. The circular pupil has a separate optical cutoff frequency.

<div data-mb-component="mtf">

![Figure 12.3. Lens MTF, pixel-aperture MTF, and system MTF](figures/numbered/12_system_mtf.svg)

*Figure 12.3. The OTFs of successive convolution stages multiply in a linear, shift-invariant model. The system curve shows the modeled mechanisms before CFA demosaicing, aliasing, content-adaptive denoising, or sharpening.*

</div>

The pixel term describes area integration before sampling. Discrete sampling itself carries out a different operation from multiplication by a low-pass MTF. In one dimension, if the presampling spectrum is $F_\mathrm{pre}$, ideal point sampling at spacing $p$ gives the replicated spectrum

$$
F_s(\nu)=\frac1p\sum_{k\in\mathbb Z}
F_\mathrm{pre}(\nu-k/p).                                 \tag{12.12}
$$

This follows by multiplying the continuous image by a Dirac comb with spacing $p$ and taking the Fourier transform. Aliasing occurs when neighboring replicas overlap. A measured low-frequency component can then contain both the original low-frequency content and aliased high-frequency content. Equation (12.11) therefore applies up to the presampling stage.

Demosaicing, spatially varying denoising, and sharpening are often nonlinear and cannot generally be included in the same fixed product. A measured JPEG MTF can even exceed $1$ at some frequencies because of overshoot. The excess modulation comes from digital sharpening after optical transfer.

In the demonstration above, hold the frequency at 40 lp/mm and change only the aperture. In the ideal, aberration-free model, the diffraction MTF falls as you stop down. Then hold the aperture fixed and vary the pixel pitch to change the pixel-aperture curve and the Nyquist marker. Set the aperture to $f/8$ and the pitch to $6\ \mu$m, then select “Set to Nyquist frequency” to reproduce the presampling response of about $0.35$ in Example 12.3.

MTF is the fraction of sinusoidal grating modulation retained after transfer. For example, if the system MTF at a given frequency is $0.40$ and the input modulation is $0.80$, the linear system gives an output modulation of $0.32$. The demonstration's gratings use the same physical image-plane width and retain the sign of the pixel OTF. The MTF value itself is the magnitude. A continuous grating can lie above Nyquist. To interpret its discrete samples, use the spectral folding discussed in Chapter 7.

Stopping down a real lens also reduces certain aberrations, so the image may improve before diffraction becomes limiting. The demonstration models only diffraction and pixel aperture for an aberration-free circular pupil. When comparing apertures on a real lens, account for the image field and focusing conditions discussed in Chapter 13.

### Worked Example on a Common Image-Plane Scale

Use the [parameter table](00_preface_scope_and_measurement.md) values of 550 nm, $f/8$, and 4 μm full-fill pixels. The Airy first dark ring has a diameter of about $2.44\lambda N=10.736$ μm. The diffraction cutoff is about 227.27 lp/mm, and the Nyquist frequency is 125 lp/mm.

At 40 lp/mm, Eq. (12.9) gives a circular-pupil diffraction MTF of about 0.7771 and Eq. (12.10) gives a pixel-aperture MTF of about 0.9584. The product is 0.7448. A small-signal grating with input modulation 0.20 therefore has a presampling output modulation of about 0.1490 at this frequency. Set the demonstration above to these values to check both factors and their product.

At 125 lp/mm, the same calculation gives about $0.3368\times0.6366=0.2144$. This is the presampling response at that frequency, so it cannot be interpreted as “21.44% resolution” in the sampled image. Some of the continuous optical spectrum above Nyquist remains. Sampling still requires a separate check for aliasing.

### How a Birefringent Low-Pass Filter Splits a Point Image

Chapter 7 used a Gaussian kernel to show how smoothing affects aliasing. A birefringent optical low-pass filter (OLPF) uses a crystal to separate light into ordinary and extraordinary rays. Their images of the same object point are displaced in the image plane. [NDK's description of optical components](https://www.ndk.com/en/products/optics/products/) describes this function. [Nikon's D800/D800E explanation, page 3](https://cdn-4.nikon-cdn.com/en_CA/o/CBTZ8ZQ3AzZ4Pm9E2GAU8EKdTa4/PDF/Moire_and_False_Colour.pdf) shows splitting in two directions with an intervening wave plate, how it produces four separated points, and how a different configuration cancels the separation. Here we model the structure as equally weighted replicas whose intensities add incoherently. Calculating the effects of the wave plate, polarization, incidence angle, and dispersion on the actual separations requires a specific prescription.

Let $I_0(x,y)$ be the continuous intensity image before splitting. All coordinates use the same image-plane length unit. First split horizontally into two replicas whose centers are separated by $d\ge0$. The normalized shift kernel and resulting image are

$$
k_x(x,y)=\frac12[\delta(x-d/2)+\delta(x+d/2)]\delta(y),
\qquad I_1(x,y)=\frac{I_0(x-d/2,y)+I_0(x+d/2,y)}2.       \tag{12.12a}
$$

$\delta$ is a Dirac point mass. The two-dimensional kernel has total mass 1, so it redistributes the flux while conserving the total. Apply the same separation vertically to obtain the four-point kernel

$$
k_4(x,y)=\frac14\sum_{s_x,s_y\in\{-1,1\}}
\delta(x-s_xd/2)\delta(y-s_yd/2),\qquad I_2=I_0*k_4.    \tag{12.12b}
$$

Fourier transforming each shifted term gives the factor $\exp[-2\pi i(s_xd\nu_x+s_yd\nu_y)/2]$. Pairing the positive and negative shifts in each direction gives

$$
H_2(\nu_x,\nu_y)=\cos(\pi d\nu_x),\qquad
H_4(\nu_x,\nu_y)=\cos(\pi d\nu_x)\cos(\pi d\nu_y).       \tag{12.12c}
$$

The frequencies $\nu_x,\nu_y$ have inverse-length units, so $d\nu_x,d\nu_y$ are dimensionless. With $d=0$, all replicas coincide and the response is 1. The cosine can be negative, representing a half-period reversal of bright and dark in the intensity grating. This is spatial phase in an intensity image. The intensities of the two optical contributions still add incoherently. Take the magnitude of Eq. (12.12c) at the end to obtain the MTF.

**Example 12.4 (A 4 μm Pixel Pitch and a Separation of One Pitch).** Use pixel pitch $p=4$ μm and separation $d=p$, with full-width square pixels. Along the horizontal axis, the first zero due to splitting is at $\nu_x=1/(2d)=125$ lp/mm, exactly the horizontal Nyquist frequency. The pixel OTF there is still $2/\pi$, so splitting accounts for the zero in the grating response. Along the diagonal at the same frequency magnitude of 125 lp/mm, the two frequency components are each $125/\sqrt2$ lp/mm. The four-point splitting OTF is about 0.1972, and multiplying by the pixel OTF of about 0.6508 still gives 0.1283. The zero along the axis therefore does not define a circular cutoff shared by all directions.

Now use a horizontal frequency of 162.5 lp/mm, or $f_x=p\nu_x=0.65$ cycle/px. The splitting OTF is $\cos(0.65\pi)\approx-0.4540$ and the pixel OTF is $\operatorname{sinc}(0.65)\approx0.4363$, where $\operatorname{sinc}(u)=\sin(\pi u)/(\pi u)$ and $\operatorname{sinc}(0)=1$. The presampling product is −0.1981. A grating with input modulation 0.8 emerges at about 0.1585 modulation, with bright and dark reversed. After sampling, this high-frequency grating and a grating with horizontal component −0.35 cycle/px give the same samples because the frequencies differ by 1 cycle/px. Splitting reduces the amplitude of the alias while the sample spacing stays fixed.

Compare “Same grating · no splitting” and “Same grating · four-point splitting.” Change only the arrangement of the replicas and look at the difference in the continuous grating and in the samples after integration. Next switch from “Axial Nyquist zero” to “Diagonal response remains,” which rotates only the frequency vector. Finally select “Higher frequencies still pass” and check the signs of the splitting and pixel factors separately.

<div data-mb-component="optical-lowpass">

![Interactive demonstration of two- and four-point splitting kernels, signed OTFs, and sampling of the same known grating](figures/experiments/optical-lowpass/fallback.svg)

*Interactive demonstration. The pixel pitch is 4 μm. Four equally weighted images are separated by 1 px. The default grating is 0.65 cycle/px with input modulation 0.8. The continuous plot, samples, and curves share the same input. The blue box marks the fixed sample at (8,4), where the shifted images are evaluated by direct two-dimensional area integration to independently check the cosine and sinc formulas. The splitting distance is an illustrative input and has no D800 calibration associated with it.*

</div>

The panel expresses lengths in multiples of the pixel pitch. For an integration width of $wp$ with $0\le w\le1$, the aperture factor is $\operatorname{sinc}(wf_x)\operatorname{sinc}(wf_y)$, with $w=0$ interpreted as the point-sampling limit. Multiply by this factor after splitting. Discrete sampling occurs last. Changing phase shifts the grating while leaving both response functions fixed. The continuous ground truth comes directly from the known grating. The equivalent low-frequency grating demonstrates ambiguity in the samples. Recovering the original continuous image would require additional information.

The cosine response of a finite splitting kernel increases again beyond a zero, so it does not provide ideal bandlimiting. The Gaussian response in Chapter 7 decays smoothly and has a different shape from Eq. (12.12c). Actual antialiasing depends on the splitting direction and distance, lens PSF, spectrum, pixel aperture, and sampling lattice of each CFA color. A zero at Nyquist on an axis leaves aliases at other orientations and higher frequencies. A more complete polarization model would also require a Jones or Stokes description and material dispersion. The intensity-shift model here relates splitting geometry to sampling.

## 12.5 Resolution Criteria

Under the Rayleigh criterion, two equally bright Airy patterns are separated by the distance at which one peak falls on the other's first dark ring. This is useful for a particular point-source discrimination problem. Photographic tests also use MTF50, MTF20, limiting resolvable line pairs, or visual judgment. Each criterion answers a different question.

The claim that a lens can resolve 50 MP is incomplete without a sensor format, spatial frequency, contrast threshold, and sensor processing conditions. A 45 MP full-frame sensor that is 36 mm wide with about 8,256 pixels across has horizontal Nyquist frequency about $8256/(2\times36)=114.7$ lp/mm. The same 45 MP on a smaller format samples at a higher sensor-plane frequency. Read lens MTF in lp/mm at the relevant image height.

## 12.6 S/M Curves and Orientation

At an off-axis point, describe texture relative to the radial direction from the image center and the perpendicular tangential direction. Manufacturers commonly label the two orientations S/M or S/T, for sagittal and meridional or tangential. The legend may describe either the orientation of the grating lines or the direction in which the contrast varies. Lines that extend radially have a tangential spatial-frequency vector. Check the manufacturer's diagram first to match line orientation, scan direction, and frequency direction. Astigmatism, coma, and other aberrations can make the two responses diverge. Curves close together indicate little directional difference under the stated conditions.

![Figure 12.4. Grating orientation and spatial-frequency direction](figures/numbered/12_frequency_orientation.svg)

*Figure 12.4. A line from the image center to the off-axis point defines the local radial direction and its perpendicular tangential direction. The two textures on the right use the same reference directions. Where the grating lines extend radially, light and dark alternate tangentially, so the frequency vector is tangential. The other texture reverses the roles. Arrows show the frequency direction, and short black lines show the grating line direction. Colors distinguish the directions only.*

A manufacturer's MTF curves may come from a design calculation, a white-light weighted calculation, or an average over measurements of actual samples. A high value at 10 lp/mm primarily indicates strong low-frequency contrast. Detail transfer requires data at 40, 50, or more lp/mm. Align these conditions and conventions before comparing curves.

## Exercises

<div data-mb-exercise="ex-12-1">

**Exercise 12.1.** At $\lambda=550$ nm, calculate the diameter of the first Airy dark ring and the diffraction cutoff frequency for $f/4,f/8,f/16$.

</div>

<div data-mb-exercise="ex-12-2">

**Exercise 12.2.** For a pixel pitch of $4\ \mu$m, find the Nyquist frequency and the MTF at Nyquist of a full-fill rectangular pixel.

</div>

<div data-mb-exercise="ex-12-3">

**Exercise 12.3.** At a certain frequency, the lens, OLPF, and pixel have MTFs of $0.60,0.85,0.64$, respectively. Assume that each stage is linear and shift-invariant and can be represented by a successive convolution. Find the system MTF and explain why this product does not predict the final MTF of a sharpened JPEG.

</div>

<div data-mb-exercise="ex-12-4">

**Exercise 12.4.** A one-dimensional, aberration-free rectangular pupil has width $D$. Its pupil function is 1 inside $[-D/2,D/2]$ and 0 outside. Use Eq. (12.4) to prove that the normalized OTF is $H(\nu)=\max(1-|\lambda f\nu|/D,0)$ and give the cutoff frequency.

</div>

<div data-mb-exercise="ex-12-5">

**Exercise 12.5.** How many distinct edge-normal ray directions do straight-edged regular pentagonal and hexagonal apertures have? How does the point image change when the aperture rotates by 15°? At fixed wavelength and with the same normalized shape, change the circular-aperture reference from f/8 to f/16 and predict the changes in physical diffraction scale and peak intensity per unit flux.

</div>

<div data-mb-exercise="ex-12-6">

**Exercise 12.6.** In the equally weighted four-point model of Eq. (12.12c), take $p=d=4$ μm and full-width square pixels. The input grating alternates light and dark horizontally, with $f_x=1.25$ cycle/px, $f_y=0$, and modulation 0.8. Calculate the splitting OTF, the pixel OTF, the presampling MTF, and the output modulation. Give the signed frequency in the central frequency cell that produces the same samples. Explain how two negative responses yield a positive presampling OTF, and why the axial Nyquist zero does not suppress this higher frequency.

</div>
