# Chapter 13. Spherical Aberration, Coma, Astigmatism, Field Curvature, Distortion, and Chromatic Aberration

Photograph a star field and the stars near the center may look round, while those in the corners have tails or stretch into short lines. Photograph a flat pattern and refocusing on a corner can bring its details into much better definition. Both photographs show weaker detail near the edge, but for different reasons. The star shapes reflect the form of the off-axis point spread function, while the flat pattern may mainly reveal curvature of the best-focus surface. Spherical aberration, coma, astigmatism, and field curvature affect optical path differences in different ways. We can describe them through wavefront aberration and its resulting PSF.

## 13.1 Describing Wavefront Aberration

Let $(\rho,\phi)$ be the normalized pupil coordinates and $h$ the image height. In a rotationally symmetric system, third-order ray aberrations correspond to fourth-order wavefront terms in the pupil and field variables. The usual Seidel terms have the following dependences.

$$
\begin{aligned}
W_\mathrm{sph}&\propto \rho^4,\\
W_\mathrm{coma}&\propto h\rho^3\cos\phi,\\
W_\mathrm{ast}&\propto h^2\rho^2\cos^2\phi,\\
W_\mathrm{field}&\propto h^2\rho^2,\\
W_\mathrm{dist}&\propto h^3\rho\cos\phi.
\end{aligned}                                             \tag{13.1}
$$

For example, the wavefront term for spherical aberration contains $\rho^4$. The cubic ray deviation arises after differentiating with respect to the pupil coordinate. Thus “third-order aberration” specifies the order of the ray error, while the corresponding wavefront term has degree four. See the [OpticStudio documentation on Seidel coefficients](https://ansyshelp.ansys.com/public/Views/Secured/Zemax/v252/en/OpticStudio_User_Guide/OpticStudio_Help/topics/Seidel_Coefficients.html) for coefficient conventions. The coefficients depend on the lens layout, stop position, and sign convention. Equation (13.1) shows how each aberration grows with aperture radius and image height. Accurate predictions for modern large-aperture lenses require higher-order terms or numerical ray tracing.

Define the inner product on the unit circular pupil by

$$
\langle F,G\rangle
=\frac1\pi\int_0^1\int_0^{2\pi}
F(\rho,\phi)G^*(\rho,\phi)\,\rho\,d\phi\,d\rho.
$$

Decomposing the wavefront into shapes separates several effects that are easy to confuse. Piston is a uniform optical path offset across the pupil and changes only the global phase. The two tilt modes are linear optical path slopes in two directions that shift the point image. Defocus is quadratic, corresponding to a change in focus position in the paraxial model. When reporting wavefront error, specify whether defocus is retained at a stated image plane or removed before comparing the remaining error.

Choose Zernike modes $Z_j$ that are orthonormal under this inner product and write $W=\sum_j a_j Z_j$. After removing piston and both tilt modes, and choosing whether to remove defocus to suit the measurement, Parseval's identity gives

$$
\sigma_W^2=\langle W,W\rangle=\sum_j|a_j|^2              \tag{13.2}
$$

The sum includes only the retained modes. A wavefront RMS report must therefore specify which modes were removed, along with the pupil shape, wavelength, and normalization. RMS at best focus and RMS on a fixed plane can use different defocus conventions.

The inner product above assumes a full circular pupil with uniform transmission. With an obstruction or a change in amplitude weighting, use a matching weight in the inner product and recompute the RMS contributions.

To compare point images, first specify where the intensities are measured. Let $h$ be the intensity PSF at a fixed image plane and $h_{\rm ref}$ the aberration-free reference PSF with the same pupil amplitude and total flux, whose peak lies at the origin. This book calls $\mathcal S=\max_{\boldsymbol r}h(\boldsymbol r)/h_{\rm ref}(0)$ the Strehl ratio, or peak-intensity ratio, and denotes the on-axis ratio at the fixed reference origin by $S_0=h(0)/h_{\rm ref}(0)$. The maximum is taken over the given image plane. Report the focus position and the rule for removing tilt when making the comparison. $S_0$ and $\mathcal S$ are equal only when the PSF under test also peaks at the origin. Coma, for example, can shift the peak away from the origin. Table 1 of [Mahajan (1985)](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-2-6-833) reports intensities at the peak, centroid, and origin separately.

When the real phase error $\varphi=2\pi W/\lambda$ has zero mean and is small enough, the normalized complex amplitude at the center of the image plane is $\langle e^{i\varphi}\rangle$. Expanding the exponential gives

$$
\langle e^{i\varphi}\rangle
\approx1-\frac12\langle\varphi^2\rangle,
$$

The second-order expansion of the on-axis ratio $S_0$ can thus be expressed as the familiar exponential Maréchal approximation.

$$
S_0\approx
\exp\left[-\left(\frac{2\pi\sigma_W}{\lambda}\right)^2\right]. \tag{13.3}
$$

Use the same pupil amplitude and total flux as the reference, and compare under the stated focus and tilt-removal conditions. If $|\varphi|\le\varepsilon\ll1$, the mean remainder in the exponential expansion is $O(\varepsilon^3)$, so the intensity ratio to second order is $1-\langle\varphi^2\rangle$. The exponential form in Eq. (13.3) agrees through that order. At $\sigma_W=\lambda/14$, it gives $S_0\approx0.818$, corresponding to a wavefront RMS of about 39 nm at 550 nm. Different mode combinations with the same RMS can still produce different PSFs and different high-frequency MTFs. The on-axis and peak ratios each summarize a single intensity feature. Applying Eq. (13.3) to the peak ratio additionally requires the peak to lie at the reference origin. The relation between the small-phase approximation and particular balanced aberrations is discussed by [Mahajan (1982)](https://opg.optica.org/josa/abstract.cfm?uri=josa-72-9-1258).

### Different Point Images at the Same Wavefront RMS

To relate wavefront error directly to the point image, take four real modes on the unit circular pupil.

$$
\begin{aligned}
Z_\mathrm d&=\sqrt3(2\rho^2-1),\\
Z_\mathrm a&=\sqrt6\rho^2\cos2\phi,\\
Z_\mathrm c&=\sqrt8(3\rho^3-2\rho)\cos\phi,\\
Z_\mathrm s&=\sqrt5(6\rho^4-6\rho^2+1).
\end{aligned}                                             \tag{13.3a}
$$

These modes are defocus, astigmatism, coma, and spherical aberration, respectively. They are balanced Zernike modes that include lower-order terms beyond the individual Seidel monomials $\rho^4$ or $\rho^3\cos\phi$. The circular-pupil inner product above fixes the normalization independently of software indexing conventions. Angular integration separates terms with different angular frequencies. For radial integrals with the same angular frequency, set $u=\rho^2$. Defocus and spherical aberration have zero mean because $\int_0^1(2u-1)\,du=0$ and $\int_0^1(6u^2-6u+1)\,du=0$, respectively. The integral of their product also vanishes. Coma is orthogonal to $x$ tilt because $\int_0^1(3u-2)u\,du=0$. The normalization integrals for the four modes are $3\int_0^1(2u-1)^2\,du=1$, $3\int_0^1u^2\,du=1$, $4\int_0^1(3u-2)^2u\,du=1$, and $5\int_0^1(6u^2-6u+1)^2\,du=1$. Thus $\langle Z_j,Z_k\rangle=\delta_{jk}$, and all four modes are orthogonal to piston and both tilt modes. Writing $W/\lambda=\sum_j c_jZ_j$, the RMS with defocus retained is $\sigma_W/\lambda=\sqrt{\sum_jc_j^2}$.

Begin with 0.12 λ RMS coma. Switch to astigmatism and spherical aberration at the same RMS and compare their point images and MTFs in both directions. Then compare “Coma 0.12 λ” with “Reversed coma.” The point image is mirrored and the imaginary part of the OTF changes sign. The MTF magnitude alone cannot reveal this change in direction.

<div data-mb-component="wavefront">

![Interactive demonstration of PSF and complex OTF obtained by propagating normalized wavefront modes, with independent comparisons](figures/experiments/wavefront/fallback.svg)

*Interactive demonstration. The image plane is fixed and coma is 0.12 λ RMS. The complex OTF has a nonzero imaginary part. The disk-overlap curve for zero wavefront aberration is a reference. Direct pupil autocorrelation and continuous circular-pupil integration provide independent checks for the current aberration.*

</div>

Astigmatism, coma, and spherical aberration at the same RMS can produce different point images and directional MTFs, since one RMS value does not specify the spatial pattern of the wavefront. Reversing the sign of coma mirrors the point image and conjugates the OTF along $x$. The MTF stays constant, while the imaginary part and phase change. Enough pure defocus makes the OTF real part negative at some frequencies. A magnitude-only display hides the phase reversal. The defocus scan keeps the other three coefficients fixed, letting you compare the two directional astigmatic responses separately.

The interface gives the intensity at the origin relative to the aberration-free intensity there as $S_0$. It checks the value independently by continuous circular-pupil integration. $S_0$ is always read at the origin of the same image plane. Observe the peak shift from coma separately. Use the RMS with piston and tilt removed and defocus retained in the small-error approximation of Eq. (13.3). For larger errors, use the propagated result.

Pure defocus also provides an exact comparison. Let $W/\lambda=c\sqrt3(2\rho^2-1)$. Dividing the on-axis complex amplitude by the pupil area gives

$$
\frac1\pi\int_0^{2\pi}\int_0^1
 e^{2\pi i c\sqrt3(2\rho^2-1)}\rho\,d\rho\,d\phi
=\frac{\sin(2\pi\sqrt3c)}{2\pi\sqrt3c},
$$

At $c=0$, take the continuous limit $1$. The identity follows by substituting $u=\rho^2$ and integrating the exponential over $[0,1]$. Thus at $c=0.12$, the exact result is $S_0\approx0.54617$, whereas Eq. (13.3) gives about $0.56638$. The difference between those results is approximation error. The difference between the finite circular-pupil grid and continuous integration is numerical error. The demonstration reports these separately. This model describes the diffraction at one local image point for a specified wavefront. Determining a lens prescription or its performance across the image field requires additional information.

### How Aberrations Affect Fine Lines in Different Directions

Replacing a point with a pattern lets you check whether the direction of the blur after convolution agrees with the PSF. Use the [finite convolution model from Chapter 12](12_diffraction_psf_otf_mtf_and_sampling.md), select “Coma and fine lines,” and then change the sign of coma. On a fixed image-plane scale, compare the PSF asymmetry directly with the spread on one side of a fine line. The model uses one local PSF. A 52.8 μm-wide pattern cannot predict performance across the entire image field.

Compare “Aberration-free fine lines” and “Coma and fine lines” to vary a single parameter. Then change only the sign of coma from positive to negative and see whether the fine-line tail reverses. Place the probe on a line or near its tail to compare the values after optical convolution and pixel averaging. The difference is much less apparent over a uniform background.

<div data-mb-component="psf-image">

![Interactive demonstration of a known two-dimensional pattern, linear convolution with a finite PSF, and sampling over pixel area](figures/experiments/psf-image/fallback.svg)

*Interactive demonstration. The static input is the same as in Chapter 12. Switch presets to compare defocus, coma, and pixel area. The spatial sum at the blue box provides an independent check. The fraction of the PSF retained after truncation and the cropping of the image are reported separately.*

</div>

The contributions of different object points add in intensity. Use linear image-plane intensities for convolution and apply gamma afterward. Mirroring the coma PSF or using correlation in place of convolution can reverse the tail. The point input, sign reversal, and term-by-term summation provide checks of its direction.

## 13.2 Spherical Aberration and Coma

Spherical aberration is a rotationally symmetric on-axis aberration in which rays at different pupil heights converge at different positions along the axis. It is common in spherical lenses and can also arise from a plane-parallel plate in a converging beam. In a uniformly illuminated circular pupil, equal-width annuli have greater area toward the rim, and the spherical wavefront error itself increases as $\rho^4$. Stopping down blocks the outer rings and rapidly reduces spherical aberration while increasing diffraction. Lens designers can balance spherical aberration by choosing meniscus shapes, using aspheres, or distributing positive and negative optical power across multiple elements.

Spherical aberration can cause focus shift, a change in best focus with aperture. Focus wide open and then stop down. With residual spherical aberration, the best-MTF plane at a selected frequency may move forward or backward even with accurate autofocus. The asymmetry on either side of focus refers to how the point image changes through a focus scan. On-axis spherical aberration itself remains rotationally symmetric.

Coma grows linearly with image height, producing off-axis spots with comet-like tails. Stars photographed at night reveal coma readily, but corner star shapes can also reflect astigmatism, sensor microlenses, and demosaicing. A single overexposed stellar image cannot isolate these sources.

![Figure 13.1. Representative spot patterns for common aberrations](figures/numbered/13_aberration_spots.svg)

*Figure 13.1. Parameterized spot diagrams show rotational symmetry, tails, and directional broadening at the same coordinate scale. Colors identify the aberration type. A spot diagram for a specific lens requires tracing rays through each surface and specifying the scale, pupil sampling, wavelength, and focus condition. The diffraction PSF is computed by propagating the complex pupil.*

Three common diagnostics in optical design software measure different quantities. A spot diagram shows two-dimensional geometric ray intersections. A transverse ray aberration plot maps pupil coordinates to intersection errors in the image plane, revealing higher-order shapes and asymmetry. A wavefront map gives optical path difference. Fourier propagation then produces the PSF including diffraction. These three diagnostics describe the same operating point when image height, wavelength, focus plane, and pupil sampling agree.

## 13.3 Astigmatism and Field Curvature

A narrow off-axis bundle has different focal surfaces in the tangential and sagittal directions. Moving through the region between them, the spot can change from a line in one direction, through a nearly circular spot of least confusion, to a line in the other direction. Separation of the S and T curves in a manufacturer's MTF chart often reflects this directional difference. Coma and other aberrations can also affect those curves.

Field curvature means that the mean best-focus surface is curved. With a flat sensor focused at the center, the edges may lie away from best focus. A slight focus adjustment can sharpen the edges and soften the center. If a lens is tested across the field only at the center-focus plane, the results combine field curvature with local image quality. Report the following separately.

- Uniformity of imaging on a single plane
- Best local performance after refocusing at each image height
- Best-focus position as a function of image height

Start at the corner with the image plane focused at the center and with field curvature only. Select “Refocus at current position” and observe the recovery in corner MTF and the possible loss at the center. Then select “Add astigmatism” and refocus again to see why the two orientations cannot both attain their own best response on the same plane. Keep 30 lp/mm for the comparison, then change the detail frequency.

<div data-mb-component="field">

![Figure 13.2. Field curvature and testing on a single plane](figures/numbered/13_field_curvature.svg)

*Figure 13.2. In the Gaussian PSF model of this section, field curvature alone displaces the corner's best-focus plane by 75 μm relative to the center. With the center focus fixed, MTF at 30 lp/mm falls from about 0.944 at the center to about 0.498 in the corner. Refocusing at each image height restores about 0.944 throughout. With astigmatism present, check the two directions individually as well as the mean focus surface.*

</div>

The demonstration uses a simplified local elliptical Gaussian PSF and shows the fixed-plane MTF, the refocused MTF, and the best-focus positions. Let $u=(h/21.6\ \mathrm{mm})^2$. The best-focus surfaces for the two directions are $z_R=(C+A)u$ and $z_T=(C-A)u$. Here $C$ is the mean corner focus displacement relative to the on-axis focus and $2A$ is the separation of the two directional focal surfaces at the corner. Both are in $\mu$m. With the current image plane $z$ held fixed, assume

$$
\sigma_q^2=(1.8\ \mu\mathrm m)^2+[0.08(z-z_q)]^2,
\qquad q\in\{R,T\}.
$$

The coefficient $0.08$ was chosen to illustrate how blur varies with image height. Using mm as the image-plane length unit, the Fourier transform of the normalized Gaussian gives $\mathrm{MTF}_q(\nu)=\exp(-2\pi^2\sigma_q^2\nu^2)$. The analytical PSF and MTF keep the two plots consistent. R and T refer specifically to radial and tangential frequency vectors in this model. Consult the manufacturer before mapping these line styles onto a particular S/M chart.

Select “Field curvature only” and refocus at the corner. The PSF width in both directions can return to the baseline value, while the center moves away from best focus. Select “Add astigmatism” to separate the two focal surfaces. An image plane between them may have the same MTF in both directions while falling short of the best response in either. One plane cannot satisfy both $z=z_R$ and $z=z_T$ when the focal surfaces differ. Close S and T curves can therefore occur in the presence of astigmatism. A single MTF chart cannot uniquely identify the underlying mix of aberrations.

A curved sensor adds a degree of freedom for addressing field curvature. Astigmatism produces two focal surfaces, which a single spherical sensor surface cannot generally match at once.

## 13.4 Distortion and Local Blur

Distortion changes the mapping of image height and can leave the local spot size unchanged. Let $r_0\ge0$ be the radial image height for a specified ideal projection. The actual image height can be expanded as

$$
r=r_0(1+k_1r_0^2+k_2r_0^4+\cdots).                       \tag{13.4}
$$

If $r,r_0$ are in mm, the units of $k_1,k_2$ are mm$^{-2}$ and mm$^{-4}$, respectively. Switching to normalized image heights requires a corresponding conversion of the coefficients. The interactive model below uses dimensionless coordinates.

![Figure 13.3. Grid mapping for barrel and pincushion distortion](figures/numbered/13_distortion_grid.svg)

*Figure 13.3. Distortion changes the position mapping while, in the ideal case, leaving the local PSF size unchanged. Digital inverse mapping resamples the image and changes effective pixel density near the edges. Correcting distortion can therefore affect resolution and field of view.*

$k_1<0$ commonly corresponds to barrel distortion and $k_1>0$ to pincushion distortion. Complex wide-angle lenses can show wave-shaped distortion. Digital correction uses the inverse mapping to resample onto the target geometry. Stretching the edges reduces the native pixel density per unit output angle, and interpolation also changes the MTF. A corrected “24 mm field of view” may differ from the boundaries of the uncorrected RAW image.

Read distortion and MTF separately. Distortion describes how straight lines bend, while MTF describes contrast transfer.

### Grid Position and Local Area Scale

Use the one-term radial model $F(x,y)=(1+kr^2)(x,y)$ in normalized coordinates, with $r^2=x^2+y^2$. The local tangential magnification is $1+kr^2$. Differentiating the radial mapping $r'=r(1+kr^2)$ gives the radial magnification $1+3kr^2$. The area Jacobian is therefore $(1+kr^2)(1+3kr^2)$. It describes a change in local sampling density. Relative illumination and transmission are separate quantities.

Switch from “Barrel” to “No distortion” and track the same grid intersection. Then select “Pincushion” to see the curvature reverse. Finally, move only the radius probe to compare radial, tangential, and area scales. The probe moves the measurement location on a fixed grid. Correcting coordinates alone cannot recover lost detail.

<div data-mb-component="distortion">

![Interactive demonstration of radial distortion grids, inverse mapping, and local area scale](figures/experiments/distortion/fallback.svg)

*Interactive demonstration. The square field is [-1,1]² with k = −0.12. The original and distorted grids share the same coordinate scale. The coefficient range keeps the mapping monotone across the domain. The inverse radius is found by bisection and checked against the generated coordinates at every point.*

</div>

Over the demonstrated range of $|k|\le0.15$ and $r\le\sqrt2$, both local scales are positive and the radial mapping is strictly monotone, so the inverse radius is unique. The inverse mapping can restore geometric coordinates. Acquisition-time integration and aliasing still affect the image. The diagram models grid distortion independently of PSF blur.

## 13.5 Axial and Lateral Chromatic Aberration

The refractive index $n(\lambda)$ varies with wavelength, causing the power of a lens to vary with wavelength as well. Axial chromatic aberration separates the best-focus positions of different colors along the optical axis. It often produces different color fringes on either side of focus. Stopping down can shrink the blur spots, while the material dispersion remains the same.

Lateral chromatic aberration changes transverse magnification with wavelength. Color fringes become more visible farther from the center. When the channel information is free of severe aliasing, per-channel radial scaling after demosaicing can correct the displacement. Axial chromatic aberration causes actual defocus within each channel, and scaling alone cannot recover the lost high frequencies.

**Example 13.1 (Chromatic Displacement and Chromatic Defocus).** Suppose the red and blue images are respectively shifted by $+0.5$ and $-0.5$ pixels relative to green near the edge of the image. A composite black-to-white edge appears fringed. Aligning the channels corrects the displacement. If axial defocus also broadens the blue PSF, fine detail in blue remains weak after alignment. A correction for lateral color alone leaves the axial contribution.

### Best Focus for Different Image-Quality Metrics

For monochromatic light and small aberrations, the planes of maximum on-axis intensity, minimum wavefront RMS, and maximum MTF at a given frequency are often close together. They follow from different criteria. With broadband light and axial chromatic aberration, blue, green, and red have different best focal positions. Evaluate all three spectral lines at the same image-plane position to find the best focus for the chosen metric.

Compare “f/6 · 20 lp/mm target” and “f/6 · 120 lp/mm target.” Keep the spectral focal-plane spacing, image plane, and aperture fixed. Observe how the best focus for MTF changes with frequency while the best focus for the on-axis value stays fixed. Then drag “Selected image plane” to see how both metrics respond.

<div data-mb-component="chromatic-focus">

![Interactive demonstration of combining PSFs and signed OTFs for three spectral lines with axial chromatic aberration](figures/experiments/chromatic-focus/fallback.svg)

*Interactive demonstration. This panel shares the three-line circular-pupil model and static input from Chapter 12. The lower plot separately searches a 2 μm grid for the largest on-axis value and the maximum MTF at the selected frequency. The two maxima can occur at the same position or at different positions.*

</div>

At f/6 with focal planes spaced by 60 μm, compare the 20 and 120 lp/mm targets. The position of maximum on-axis intensity does not change with the probe frequency, but the position of maximum MTF can. These are grid maxima over the stated range. A continuous optimum may lie between grid points. The on-axis ratio uses a common in-focus reference, and the peak Strehl ratio retains the definition given earlier. If measured focus is set by the high-frequency response at the center, retain that condition when reporting low-frequency curves across the field. Report refocused measurements at each image height as a separate set.

## 13.6 Balancing Aberrations and Diffraction by Stopping Down

Suppose a wavefront aberration term grows with the fourth power of physical pupil radius. Keep the lens and image height fixed and shrink the aperture radius by a factor $k<1$. The aberration term at the rim falls by a factor $k^4$, while the Airy scale grows in proportion to the f-number, approximately by a factor $1/k$. The best aperture balances the reduction in aberration against increasing diffraction. It also depends on image height, focus, wavelength, sensor sampling, and output size.

The best aperture may be two stops down in some designs. A high-quality lens with a small maximum aperture may already be nearly diffraction limited wide open, while a very fast lens may need several stops. A high-pixel-density sensor reveals diffraction MTF loss at wider apertures. Even then, greater depth of field from stopping down may bring more of a real scene into acceptable focus.

## 13.7 Bokeh Shape, Intensity Distribution, and Aberrations

The brightness of the rim in a defocused PSF, onion rings, cat's-eye shapes, mechanical vignetting, and axial chromatic aberration all affect bokeh. The sign of spherical aberration can make bokeh differ in front of and behind focus. Machining marks on an asphere can produce rings, and the aperture blades determine the polygonal shape after stopping down. A single in-focus MTF curve at 30 lp/mm cannot predict these features. Lens evaluation should examine in-focus transfer, defocused PSFs, flare, geometry, and mechanical behavior individually.

### Comparing Both Sides of Focus on the Same Scale

Let $r_0$ be the radius of the equal-area circular pupil, with $(u,v)$ the pupil coordinates divided by $r_0$ and $\rho^2=u^2+v^2$. The figure below compares circular, regular hexagonal, regular pentagonal, and square apertures, all with continuous area $\pi r_0^2$. A regular $n$-gon has circumscribed radius $r_0\sqrt{2\pi/[n\sin(2\pi/n)]}$, as you can verify by adding the areas of its $n$ isosceles triangles. Comparing shapes this way holds the geometric light-admitting area fixed, while the physical aperture width can still vary with direction.

Use the same pupil model for each case.

$$
P(u,v)=A(u,v)\exp\!\left\{i2\pi\left[
c\sqrt3(2\rho^2-1)+s\sqrt5(6\rho^4-6\rho^2+1)
\right]\right\}.
$$

The amplitude transmittance $A$ is 1 inside the aperture and 0 outside. $c$ controls defocus and $s$ controls spherical aberration. For the full disk, these are RMS coefficients in wavelengths. For a polygon, use the same polynomial and length units, but interpret the coefficients as amplitudes rather than RMS values over that pupil. To compute the PSF, take the squared magnitude of the Fourier transform of the complex amplitude using the negative sign in the exponent, and normalize to unit integral as in Chapter 12.

Hold the object point fixed and move only the image plane. If the aberration-free nominal focal length is $f$ and the image plane moves to $f+\Delta z$, paraxial Fresnel propagation introduces an additional quadratic phase $\tfrac{k}{2}[1/(f+\Delta z)-1/f]r^2$. Expanding in the regime $|\Delta z|/f\ll1$, comparing with $2\sqrt3c\rho^2$ in the preceding expression, and omitting the constant phase that leaves the intensity unchanged gives

$$
\Delta z\simeq-16\sqrt3\,\lambda N^2c,
\qquad N=\frac{f}{2r_0}.
$$

Here $\Delta z>0$ means the image plane moves away from the pupil, so $c>0$ in the diagram places it in front of the nominal focus. For example, $\lambda=550$ nm, $N=8$, and $c=0.45$ give an equivalent displacement of about $-439.0$ μm. The demonstration holds the nominal $\lambda N$ coordinates fixed and neglects the scale change due to the actual change in propagation distance. With $f=50$ mm as the scale reference, the allowed displacement has magnitude at most 0.586 mm. This small-defocus model describes image-plane displacement at fixed object position. Moving the object requires a separate treatment.

Compare “Pure defocus · symmetric” with “Positive spherical aberration” first, changing only spherical aberration, and observe how the point images on the two sides of focus lose their symmetry. Then select “Negative spherical aberration” to check the relationship. The center scan moves the image plane in the middle panel only. Keep the amount of defocus fixed when comparing aperture shapes. The hexagonal preset also uses greater defocus.

<div data-mb-component="defocus">

![Interactive demonstration of PSFs on opposite sides of focus with equal-area apertures and a common image-plane scale](figures/experiments/defocus/fallback.svg)

*Interactive demonstration. The wavelength is 550 nm and the equal-area f-number is f/8. The aperture is circular, the defocus coefficients are ±0.45, and the spherical aberration coefficient is +0.12. All point images share a common scale and white point. Energy outside the crop is reported separately. The middle panel can scan through both sides of focus.*

</div>

All three point images use 1.1 μm spacing, an 89.1 μm-wide field, and a common white point equal to the aberration-free peak of the equal-area circular aperture. Energy outside the crop window is reported separately, so brightness differences between the defocused images are preserved. Approximating the continuous pupil boundary on a discrete grid introduces an area error. At the default diameter of 128 cells for the circular aperture, the relative area errors of all four apertures are below 1.2%. Direct phasor summation checks the FFT, with continuous polar-coordinate integration and a finer grid as further checks.

With spherical aberration set to zero, the PSFs for opposite defocus signs are identical for the circular, hexagonal, and square apertures. More generally, for a real aperture, reversing both $c,s$ conjugates the complex pupil, so $h_{-c,-s}(x,y)=h_{c,s}(-x,-y)$. A pentagon lacks central symmetry, so the coordinate inversion is essential when comparing the point images on the two sides of focus. With nonzero spherical aberration held fixed, reversing only defocus breaks the conjugacy. The bright rings and energy distributions can then differ on the two sides.

Use the circular-aperture pure-defocus preset to verify through-focus symmetry, then compare positive and negative spherical aberration. Switch to the pentagon to check the central inversion, and play the center panel's focus scan. The shapes follow from the specified apertures and wavefronts. Machining rings, off-axis cat's-eye shapes, and bokeh in real lenses require additional models or measurements. See the [chapter source notes](CHAPTER_SOURCE_NOTES.md#extensions-on-subpixels-ghosting-and-defocus) for the Fourier framework and how its sign conventions relate to the external notes.

### Off-Axis Clipping and Cat's-Eye Bokeh

Defocused highlights near the image edge often take on a cat's-eye shape. Chapter 11 obtained the clear area by tracing clipping at successive apertures. Here we use that area as the complex pupil and calculate the point image. Normalize the stop radius to 1. Project a second circular aperture onto the same pupil plane, where its radius is $r$ and its lateral offset is $d$. The effective pupil is the intersection of the two disks.

$$
P_d(u,v)=\boldsymbol1_{u^2+v^2<1}
\boldsymbol1_{(u-d)^2+v^2<r^2}
\exp[2\pi i c(u^2+v^2)].                              \tag{13.5}
$$

$c$ is the edge-to-center defocus in waves. Clipping removes paths from the clipped side of the defocused bundle. Diffraction also affects the result. Use the scalar Fourier propagation of Chapter 12 and hold incident illumination fixed. With flux through the complete unit circular aperture set to 1, the full image-plane integral of the point image equals the intersection area divided by $\pi$. Plancherel's theorem gives this energy relation. Preserve the reduction in flux when displaying the clipped point images.

Select “On axis,” then “Move to edge.” Observe how the missing portion of the effective aperture, transmitted energy, and defocused point image change together. Then change only the defocus from +2 to −2 to see the point image invert. The common display gain makes faint structure visible. Use the energy ratio to compare transmitted light. With complete obstruction, there is no point image to normalize.

<div data-mb-component="offaxis-bokeh">

![Interactive demonstration of front-aperture projection, the effective pupil, and the defocused PSF under constant illumination](figures/experiments/offaxis-bokeh/fallback.svg)

*Interactive demonstration. The geometry of the front aperture and stop, their circular overlap, and the defocused point image are shown together at 550 nm and f/4. A common white point is used before and after clipping. The front aperture is offset by 0.95 stop radii, its radius is 1.2 times the stop radius, and the defocus coefficient is c = 2.*

</div>

Clipping changes both total energy and the defocused point image. Reversing the sign of defocus conjugates the quadratic phase of the real aperture and inverts the point image about its center. The inverted pattern can differ from the original at the same coordinates. The geometric clipping diagram shows nominal focus. In the wave calculation, defocus enters only through the complex pupil phase. The captions identify these settings. A full prescription can extend the calculation to lens pupil aberration, mechanical contours, and wavefronts. This model isolates clipping and defocus.

## 13.8 Cover Glass in a Converging Beam

The transparent layers in front of a sensor also affect imaging. A plane-parallel plate in the same external medium on both sides preserves the ray direction on exit and changes its lateral position. For a converging beam, this changes where the ray reaches the optical axis. The rearward shift also varies with incidence angle, so moving the sensor alone usually cannot bring rays of every pupil height back to a common focus. The Edmund Optics [discussion of spherical aberration compensation plates](https://www.edmundoptics.com/knowledge-center/application-notes/optics/an-in-depth-look-at-spherical-aberration-compensation-plates/) distinguishes spherical aberration from the parallel substrate in a converging beam from the aspheric compensation term. Here we derive the substrate's effect directly from Snell's law. The aperture scaling formulas for a collimated beam address a different case.

Let $+z$ be the optical-axis direction and use mm for all lengths. Put the reference pupil plane at $z=0$. All rays in the ideal incident beam would converge at $z=L>0$. Let $y_0$ be meridional pupil height, with incident slope $u=-y_0/L$. The front surface of a plane-parallel plate with thickness $t\ge0$ and index $n\ge1$ is at $z=z_p$, where $0<z_p<z_p+t<L$. Interpret $t=0$ as removal of the plate. Take the refractive index of air to be 1, with both surface normals parallel to the optical axis. The model takes the ideal converging beam as a prescribed input independent of any real spherical lens.

For $y_0\ne0$, let the incidence angle magnitude be $i=\arctan|u|$ and the refraction angle magnitude $r=\arcsin(\sin i/n)$. The ray heights at the front and back surfaces of the plate are

$$
y_1=y_0+z_pu,\qquad
y_2=y_1+tu_g,\qquad
u_g=u\frac{\tan r}{\tan i}.
$$

The ray emerges at its original slope $u$ after the second surface and intersects the axis at $z_f=z_p+t-y_2/u$. Use $y_0/u=-L$ to eliminate $y_0,z_p$ and obtain the rearward shift relative to the focus without the plate.

$$
\Delta(i)=z_f-L=t\left(1-\frac{\tan r}{\tan i}\right)
=t\left[1-\frac1{\sqrt{n^2+(n^2-1)u^2}}\right].       \tag{13.6}
$$

The last expression follows from $\sin r=\sin i/n$ and $u^2=\tan^2i$ and is continuous at $u=0$. The paraxial limit is therefore

$$
\Delta_0=t\left(1-\frac1n\right).                     \tag{13.7}
$$

This gives the overall rearward focus shift. Expanding the reciprocal square root for small $|u|$ gives

$$
\Delta(i)-\Delta_0
=\frac{t(n^2-1)}{2n^3}u^2+O(tu^4).                   \tag{13.8}
$$

For $t>0,n>1$, marginal rays focus farther back than paraxial rays. This is longitudinal spherical aberration. After moving the image plane to $L+\delta$, the intersection height is $y=u[\delta-\Delta(i)]$. Its leading residual aberration term still varies cubically with pupil height. The plate position $z_p$ cancels in Eq. (13.6) for this unobstructed on-axis beam and the two parallel surfaces. Moving a filter in a real camera can change clipping, reflections, and other light paths.

### Separating Refocus from Spherical Aberration

The interactive model uses $L=50$ mm and $z_p=42$ mm and defines the incident cone parameter from the half-height of the pupil, $a=L/(2N)$, with parameter $N$. Here $N$ measures the geometry of the specified cone. Relating the nominal f-number of a real lens to the image-side cone requires the appropriate pupil geometry. Take 81 equally spaced, equally weighted meridional rays along $[-a,a]$. Stopping down scales the same normalized pupil heights and leaves the weights fixed. These are meridional samples without the area weighting of a complete circular pupil.

Positive and negative pupil heights give zero mean intersection height. Let $u_j$ denote the ray slopes and let $w_j=1/81$. The squared RMS meridional intersection height is $\sum_jw_ju_j^2[\delta-\Delta(i_j)]^2$. Differentiate with respect to $\delta$ and set the derivative to zero to obtain the plane of minimum meridional RMS for this example.

$$
\delta_{\rm mer}=\frac{\sum_jw_ju_j^2\Delta(i_j)}{\sum_jw_ju_j^2}. \tag{13.9}
$$

The denominator is positive because $a>0$ and the set includes rays away from the axis. This geometric criterion applies to the specified rays and weights. Minimum wavefront RMS, maximum Strehl ratio, and maximum MTF at a selected frequency are defined by their respective criteria.

Compare “2 mm · original image plane” and “Remove plate” to confirm the rearward focus shift. Restore the 2 mm plate, then select “Paraxial refocus” and “Minimum meridional RMS” in turn to compare the overall defocus and residual broadening. The ray-intersection diagrams have fixed limits of ±1000 μm and ±40 μm, respectively. Read each on its own scale. Then compare “1 mm · baseline comparison” and “f/5.6 · baseline comparison” individually with “2 mm · original image plane” to isolate the effects of thickness and cone angle. These presets restore the other baseline inputs. To keep your own settings, drag only the thickness or N control.

<div data-mb-component="cover-glass">

![Interactive demonstration of rearward focus shift, refocusing, and residual meridional ray spread from a plane-parallel plate](figures/experiments/cover-glass/fallback.svg)

*Interactive demonstration. The plate is 2 mm thick, with refractive index 1.52 and incident cone parameter N = 1.4. The original focus is at z = 50 mm. The model refracts 81 equally weighted meridional rays by the exact Snell relation and checks the result with independent direction-vector tracing. The geometric intersection plot omits diffraction, which is needed for a PSF.*

</div>

**Example 13.2 (A 2 mm Plate and Refocusing).** At the default settings above, the marginal incidence angle is $i=\arctan[1/(2\times1.4)]\approx19.65^\circ$. Equation (13.7) gives a paraxial rearward shift of $2(1-1/1.52)=0.68421$ mm. Equation (13.6) gives a marginal rearward shift of about 0.72937 mm, a difference of 45.16 μm. With the image plane fixed, this set of meridional intersections has an RMS of about 148.73 μm. Moving to the paraxial focus reduces it to 6.39 μm. Moving rearward by 0.71237 mm to the plane in Eq. (13.9) reduces it to 2.51 μm, with a total intersection span of about 12.14 μm. Refocusing removes mainly overall defocus, and residual spherical aberration remains visible. Halving only the thickness halves both focus shifts and the minimum RMS. With thickness kept at 2 mm and the cone stopped down to N = 5.6, the minimum meridional RMS is about 0.0415 μm. This value describes geometric rays. To estimate actual point-image width, include diffraction as in Chapter 12.

The layers in front of a real sensor may include protective glass, an infrared-cut layer, a low-pass filter, and adhesives. Include the material dispersion, order, and thicknesses of the layers for the particular design. This calculation treats a single plane-parallel plate with its normals along the optical axis at one wavelength and neglects interface reflections, absorption, and multiple passes. [Nikon's guide to cover glass correction](https://www.microscopyu.com/microscopy-basics/coverslip-correction) illustrates how microscope objectives are designed for a specified medium and thickness. The same mechanism motivates matching a photographic lens to the layer stack in front of the image plane. Equivalence across camera stacks requires case-specific evidence. See [Chapter 18](18_lens_size_accessories_and_focus_drives.md#181-focal-length-f-number-and-physical-aperture) for rear-lens clearance and accessory constraints.

## Exercises

<div data-mb-exercise="ex-13-1">

**Exercise 13.1.** According to Eq. (13.1), what fractions of their original magnitudes do the spherical aberration and coma terms reach when the aperture radius is halved? Keep image height fixed.

</div>

<div data-mb-exercise="ex-13-2">

**Exercise 13.2.** Distortion correction stretches one direction near the image edge by a factor of $1.2$. If the original local Nyquist frequency in that direction is 100 lp/mm, what is the approximate equivalent upper limit in corrected coordinates?

</div>

<div data-mb-exercise="ex-13-3">

**Exercise 13.3.** Design a photographic test that distinguishes field curvature from aberrations intrinsic to the edge of the field. State which variable you must change.

</div>

<div data-mb-exercise="ex-13-4">

**Exercise 13.4.** Use Eq. (13.3) to estimate the on-axis ratio for $\sigma_W=\lambda/20$ and for $\lambda/10$, denoting it by $S_0$. State the conditions for the approximation and the RMS convention. What additional requirement on position lets you interpret the values as the Strehl peak-intensity ratio defined in this book?

</div>

<div data-mb-exercise="ex-13-5">

**Exercise 13.5.** First retain only pure defocus $W/\lambda=c\sqrt3(2\rho^2-1)$ and take $c=0.12$. Calculate $S_0$ using the exact expression in the text, then compare with Eq. (13.3). Set defocus to zero and switch between pure-coma coefficients of $+0.12$ and $-0.12$. Before switching, predict how $S_0$, the MTF in a fixed direction, and the real and imaginary parts of the OTF will change. Then check the point image and readings. Why do these comparisons still leave the peak position unsearched?

</div>

<div data-mb-exercise="ex-13-6">

**Exercise 13.6.** Two circular apertures of unit radius have centers one unit apart. Find the ratio of their intersection area to the area of a full aperture. Under fixed incident illumination, what should the full image-plane integral of the point image be? Why would scaling each point image to the same peak conceal the result?

</div>

<div data-mb-exercise="ex-13-7">

**Exercise 13.7.** An ideal converging beam originally focuses at L = 50 mm, with N = 1.4. Place a normal plane-parallel plate of thickness 2 mm and n = 1.52 in front of the focus. Derive Eq. (13.6) from Snell's law and calculate the rearward focus shifts for paraxial and marginal rays. How do those shifts and the minimum meridional RMS change if you halve only the thickness? If you instead only stop down, why does the paraxial shift stay constant while residual geometric spherical aberration decreases? Specify the sampling conditions needed for “minimum meridional RMS” and explain why it cannot directly give the diffraction PSF or Strehl ratio.

</div>
