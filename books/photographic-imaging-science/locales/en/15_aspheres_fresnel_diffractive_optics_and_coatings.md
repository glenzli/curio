# Chapter 15. Aspheres, Fresnel Lenses, PF and DO Elements, and Coatings

Marginal rays through a large positive lens can focus at a different position from paraxial rays. Adjusting higher-order terms in the surface shape can reduce this spherical aberration. A diffractive element can help reduce the weight of a long-focus lens by providing dispersion opposite to that of ordinary glass. An asphere works through a continuous change in surface shape, while a diffractive element uses a phase structure to distribute energy among diffraction orders. Transmission and performance with bright light in or near the frame also depend on reflections at interfaces, which brings us to coatings.

## 15.1 Aspheric Surface Shape and Design Freedom

Take a plane through the lens vertex perpendicular to the optical axis. At a radial distance $r$ from the axis, the axial distance $z(r)$ from this plane to the surface is the sag. The sag of a rotationally symmetric asphere can be written as

$$
z(r)=\frac{cr^2}{1+\sqrt{1-(1+k)c^2r^2}}
+A_4r^4+A_6r^6+A_8r^8+\cdots,                            \tag{15.1}
$$

![Figure 15.1. Sag difference between spherical and aspheric surfaces](figures/numbered/15_asphere_profile.svg)

*Figure 15.1. The sag departure of a real asphere from its reference sphere may be much smaller than shown. The difference is exaggerated to illustrate how a higher-order term changes the slope near the edge. In normalized coordinates, the blue curve uses $c=0.7,k=0$ in Eq. (15.1) with all higher-order terms set to zero. The red curve adds the term with $A_4=-0.11$ to the same base sphere. The optical effect also depends on the ray height at the surface.*

Here $c=1/R$ is the vertex curvature, $k$ is the conic constant, and $A_{2m}$ are the higher-order coefficients. When $k=0$ and all higher-order coefficients vanish, the surface is spherical. Other values of $k$ can describe portions of ellipsoidal, parabolic, or hyperbolic surfaces.

With $r,z,R$ expressed in the same length unit, $c$ has inverse-length units and $A_{2m}$ has units of length$^{1-2m}$, so each term is a sag. The domain also requires $1-(1+k)c^2r^2\ge0$ and is bounded by the clear aperture. Using higher-order coefficients from a millimeter-based prescription directly with coordinates in meters would produce large surface errors.

A spherical surface has one curvature parameter. An asphere gives additional control over the refraction of marginal rays and can correct spherical aberration, coma, and distortion, sometimes with fewer elements. The choice of coefficients comes from optimizing the entire lens. The effect on each aberration depends on the resulting design.

Manufacturing methods include grinding and polishing, precision glass molding, resin injection molding, and replication of a resin layer on a glass substrate. Mold texture or machining marks can produce concentric “onion rings” in defocused highlights even when in-focus MTF is high.

### Sag and Slope Departures at the Edge

Retain the conic term and $A_4r^4$ in Eq. (15.1) and differentiate directly to obtain

$$
\frac{dz}{dr}=\frac{cr}{\sqrt{1-(1+k)c^2r^2}}+4A_4r^3.
$$

One approach is to rationalize the conic term to $[1-\sqrt{1-(1+k)c^2r^2}]/[(1+k)c]$ before differentiating. At $k=-1$ use the continuous limit $z=cr^2/2$, whose derivative is again $cr$. If the radicand is zero, the sag may remain finite while the slope is singular. The panel therefore accepts only clear apertures within the region where the radicand is strictly positive. The reference spherical sag can be checked independently with the circle equation $z=R-\sqrt{R^2-r^2}$.

Compare “Reference sphere” with “Paraboloid” and examine the differences in sag and slope at the edge. Then select “Add fourth-order term” to change only A₄. Finally, reduce only the clear semi-aperture to see how the departure decreases within the region actually used. The comparison is between surface profiles. Aberrations of the assembled lens also depend on how rays pass through it.

<div data-mb-component="asphere">

![Interactive comparison of aspheric sag departure, units, and edge slope](figures/experiments/asphere/fallback.svg)

*Interactive demonstration. R = 50 mm, k = −1, A₄ = −10⁻⁶ mm⁻³, and the clear semi-aperture is 12 mm. The panel displays the departure in μm from a sphere with the same vertex curvature. An independent finite difference checks the analytical slope.*

</div>

Sag departure changes optical path length, and slope departure changes the local surface normal. Both effects depend on the height at which the ray reaches the surface. To determine the aberration correction at each image height, trace rays through the complete prescription.

## 15.2 Fresnel Phase Wrapping

A traditional refractive Fresnel lens divides the surface of a thick lens into concentric annuli and removes material while retaining the local slopes. This reduces thickness and weight. The steps between annuli introduce scattering and diffraction, so the requirements for a Fresnel lens used in illumination differ from those of a high-quality imaging element.

A phase Fresnel (PF) or diffractive optical element wraps optical path in phase increments of $2\pi$. If the target phase $\varphi(r)$ exceeds $2\pi$, the manufactured structure can implement

$$
\varphi_\mathrm{wrap}(r)=\varphi(r)\bmod2\pi.             \tag{15.2}
$$

At the design wavelength, regions whose phases differ by an integer multiple of $2\pi$ give the same complex amplitude. This allows a much shallower surface relief. In broadband light, phase delay varies with wavelength and energy is distributed among diffraction orders.

## 15.3 Chromatic Correction with Diffractive Elements

The zone radii approximately satisfy

$$
r_m^2\approx m\lambda_0f_0.
$$

For a fixed structure, the first-order focal length at wavelength $\lambda$ is

$$
f(\lambda)\approx\frac{\lambda_0}{\lambda}f_0.            \tag{15.3}
$$

The diffractive power $1/f$ therefore increases with wavelength, shortening the focal length for red light. A conventional positive refractive lens normally has a higher refractive index and a shorter focal length for blue light. These dispersion trends have opposite signs. Combining a PF element with refractive elements can correct chromatic aberration in a long-focus lens with fewer and lighter elements.

At 550 nm and a depth multiplier of 1, compare two, four, and eight phase levels. See how the energy is distributed between the main order and the other orders. Keep the eight-level structure and select “Same structure, blue light,” changing only the wavelength. In “Zero-phase reference,” the energy should return to the zeroth order. Compare it with the energy in the main order for eight levels.

<div data-mb-component="pf">

![Figure 15.2. Opposite dispersion of refractive and PF elements](figures/numbered/15_pf_dispersion.svg)

*Figure 15.2. Combining refraction and diffraction can partially cancel axial chromatic aberration. A PF element supplies controllable dispersion of the opposite sign.*

</div>

**Example 15.1.** A PF element has a focal length of 500 mm at $\lambda_0=550$ nm. Equation (15.3) gives about $566$ mm at 486 nm and about $419$ mm at 656 nm. The trend is opposite to that of an ordinary positive glass lens. The numbers also show the substantial axial chromatic aberration of a single ideal diffractive element in broadband light and the need to pair it with other elements.

Diffraction efficiency also depends on the number of quantization levels in the phase profile. Over a period $\Lambda$, quantize the ideal $2\pi x/\Lambda$ blaze phase into $N$ steps of equal width.

$$
t_N(x)=e^{2\pi i k/N},
\qquad \frac{k\Lambda}{N}\le x<\frac{(k+1)\Lambda}{N}.
$$

The Fourier coefficient for the desired first order is

$$
\begin{aligned}
c_1
&=\frac1\Lambda\int_0^\Lambda
t_N(x)e^{-2\pi ix/\Lambda}\,dx\\
&=e^{-i\pi/N}\frac{\sin(\pi/N)}{\pi/N},
\end{aligned}
$$

At the design wavelength, in the scalar, lossless, local-grating approximation, the upper limit of first-order efficiency is

$$
\eta_1=|c_1|^2
=\left[\frac{\sin(\pi/N)}{\pi/N}\right]^2.               \tag{15.3a}
$$

For $N=2,4,8$, the efficiencies are about $40.5\%,81.1\%,95.0\%$, respectively. The continuous blaze limit is $100\%$. A real PF element has a period that varies radially. Its performance also depends on material dispersion, surface reflections, step errors, incidence angle, and deviation from the design wavelength. Equation (15.3a) gives an ideal efficiency ceiling for the mechanism. Actual element transmission requires those additional effects.

The interactive model fixes the design wavelength at $\lambda_0=550$ nm and varies the number of levels, wavelength, and relief depth multiplier $a$. Assume for now that the index difference between the material and its surroundings is constant. The phase depth multiplier is $\alpha=a\lambda_0/\lambda$, and the transmitted phase of step $k$ becomes $2\pi\alpha k/N$. Integrating the steps separately gives the complex coefficient for any integer diffraction order $m$.

$$
c_m=\operatorname{sinc}\!\left(\frac mN\right)e^{-i\pi m/N}
\frac1N\sum_{k=0}^{N-1}e^{2\pi i(\alpha-m)k/N},
\qquad \operatorname{sinc}(v)=\frac{\sin\pi v}{\pi v}.     \tag{15.3b}
$$

Take $\operatorname{sinc}(0)=1$ by continuity. At $\alpha=1$, the sum is nonzero only in orders $m=1+qN$. Taking $m=1$ recovers Eq. (15.3a). With the same phase depth, a continuous unquantized blaze gives $\eta_m=\operatorname{sinc}^2(\alpha-m)$, so it too can send energy outside the first order away from the design wavelength. The interactive model checks the complex first-order coefficient by numerical integration using 128 midpoint samples per level. After a wavelength change, the design-condition ground truth remains visible and is marked as a reference.

For a lossless phase screen with unit amplitude, $\sum_{m\in\mathbb Z}|c_m|^2=1$. The plot shows orders $-8$ through $8$ only and reports the remaining energy separately. The visible bars retain their absolute normalization. Energy in omitted higher orders remains transmitted. This local periodic model describes quantization and phase mismatch. A focal spot or flare pattern for an actual radial PF element requires a different calculation.

The ring-shaped microstructure of a PF element can produce ring flare around a bright point source, and its diffraction efficiency varies with wavelength and incidence angle. Nikon's public material describes PF flare as an effect that can be controlled with software. Multilayer diffractive optics, such as Canon DO, use multiple structures to improve broadband diffraction efficiency. Manufacturing precision and ghost images still require attention.

## 15.4 Fresnel Reflection at a Single Interface

Fresnel reflection describes reflection at an interface. It shares a name with the Fresnel lens, which is a different optical concept. At normal incidence between nonabsorbing media of refractive indices $n_1,n_2$, the intensity reflectance is

$$
R=\left(\frac{n_1-n_2}{n_1+n_2}\right)^2.                \tag{15.4}
$$

For an air interface with $n=1.52$ glass,

$$
R=\left(\frac{1-1.52}{1+1.52}\right)^2\approx0.0426,
$$

Each uncoated surface reflects about $4.3\%$. A 20-element lens has many air–glass interfaces, so leaving them uncoated would substantially reduce transmission and increase ghosting. Cemented interfaces reflect less when the refractive indices are close.

## 15.5 Quarter-Wave Antireflection Coatings

Between air of index $n_0$ and a glass substrate of index $n_s$, place a film of index $n_c$ and optical thickness one-quarter wavelength.

$$
n_c d=\frac{\lambda_0}{4}.                               \tag{15.5}
$$

The rays reflected from the front and back surfaces of the film acquire an extra half-wave phase difference. If

$$
n_c=\sqrt{n_0n_s},                                       \tag{15.6}
$$

then the total reflected amplitude is zero at the design wavelength and normal incidence, after interface transmission and multiple internal reflections are included. Available materials may lack the exact $n_c$, and photographic lenses require performance over a wide spectral range and at large incidence angles. Multilayer coatings let the designer balance reflections from multiple interfaces.

The characteristic-matrix method provides an exact calculation for multilayer coatings within the stated model. At normal incidence without absorption, the phase thickness and matrix of layer $j$ are

$$
\delta_j=\frac{2\pi n_j d_j}{\lambda},\qquad
M_j=
\begin{pmatrix}
\cos\delta_j&i\sin\delta_j/n_j\\
i n_j\sin\delta_j&\cos\delta_j
\end{pmatrix}.                                           \tag{15.7}
$$

Number the layers from the incident medium toward the substrate. Let $M=M_1M_2\cdots M_J$ be the total matrix and define $B=M_{11}+n_s M_{12}$ and $C=M_{21}+n_s M_{22}$. The reflection coefficient for the incident-side amplitude is

$$
r=\frac{n_0B-C}{n_0B+C},\qquad R=|r|^2.                  \tag{15.8}
$$

For one layer, let $r_{ab}=(n_a-n_b)/(n_a+n_b)$ and $\delta=2\pi n_cd/\lambda$. Substitute the single-layer matrix of Eq. (15.7) into Eq. (15.8), expand using $\cos\delta=(e^{i\delta}+e^{-i\delta})/2$ and $i\sin\delta=(e^{i\delta}-e^{-i\delta})/2$, and cancel the common factors to obtain

$$
r=\frac{r_{0c}+r_{cs}e^{-2i\delta}}
        {1+r_{0c}r_{cs}e^{-2i\delta}}.                  \tag{15.8a}
$$

The phase sign follows Eq. (15.7). The right panel of Fig. 15.3 compares the two numerator terms. At the design wavelength, $e^{-2i\delta}=-1$. With matched refractive indices, $r_{0c}=r_{cs}$, so the terms cancel. The denominator accounts for multiple reflections within the film. The two waveforms on the right show the relative phase of the two equivalent terms.

Substituting the single-layer quarter-wave condition into Eqs. (15.7)–(15.8) recovers the zero-reflection condition in Eq. (15.6). At oblique incidence, s and p polarizations have different optical admittances and must be calculated separately. A single normal-incidence reflectance therefore cannot fully describe the coating of a wide-angle lens.

The result also follows by direct calculation. A quarter-wave layer has $\cos\delta=0$ and $\sin\delta=1$, so $B=i n_s/n_c$ and $C=i n_c$. Substituting in Eq. (15.8) gives

$$
r=\frac{n_0n_s-n_c^2}{n_0n_s+n_c^2}.                     \tag{15.9}
$$

Setting the numerator to zero yields Eq. (15.6). For air and $n_s=1.52$ glass, the ideal film index is about 1.233. If the available material has $n_c=1.38$, the design-wavelength reflectance drops from the uncoated 4.26% to about 1.26%. The film is about 99.6 nm thick at a design wavelength of 550 nm. Away from 550 nm, calculate reflectance separately at each wavelength.

On the single-layer tab, select “n꜀ = 1.38 example,” then reduce the thickness to zero to compare the coated and bare interfaces. Restore the thickness and select “Ideal matching” to see why cancellation requires equal amplitudes as well as opposite phases. Before changing wavelength, fix the thickness so that automatic thickness adjustment does not cancel the spectral differences.

On the multilayer tab, start with “Two layers L → H” and reverse only the layer order. Check that both calculations show the same change in the reflection spectrum. Restore the original order and select “Last layer +25% thickness” to compare the effect of a thickness error. “Repeat to six layers” shows how adding layers changes the full spectrum. Reflectance can increase or decrease as the matching changes.

<div data-mb-component="coating">

![Figure 15.3. Reflection cancellation by a quarter-wave antireflection coating](figures/numbered/15_ar_coating.svg)

*Figure 15.3. The left shows representative paths for reflection at the top of the film and return from its bottom. Colors distinguish the reflection locations. The right shows the two equivalent terms in the numerator of Eq. (15.8a), normalized by a common amplitude for phase comparison. At the design wavelength with ideal index matching, the two terms have equal magnitudes and opposite phases. Film thickness is schematic.*

</div>

The interactive model combines reflection from the upper interface and light returning from inside the film into two complex amplitudes and adds their vectors tip to tail. The internal return includes the full multiple-reflection series. The reflected intensity is the squared magnitude of the resulting amplitude. First set the film to quarter-wave thickness at the current wavelength. Then vary the film's refractive index to distinguish the phase condition from amplitude matching. Change wavelength at fixed thickness to see why cancellation covers only part of the spectrum. The model assumes nondispersive refractive indices and no absorption, and checks energy conservation with $R+T=1$. Reflection from the rear face of the substrate is excluded.

Switch to the “Multilayer coating” tab to compare two, four, and six alternating layers and vary their order, the thicknesses of all layers, and the thickness deviation of the last layer. The characteristic matrix computes the full reflectance spectrum. An independent calculation recurses from the substrate through each layer using the Fresnel reflection and transmission amplitudes. The plot shows recursion results as points and matrix results as curves. Both calculations include all round trips in the layers and obtain transmittance independently from amplitudes, so it is not assumed to equal $1-R$.

For ideal quarter-wave layers $L,H$, Eq. (15.7) gives $M_LM_H=\operatorname{diag}(-n_H/n_L,-n_L/n_H)$. With $p$ pairs of $L,H$ layers in that order from the air side, the incident-side admittance and reflectance at the design wavelength are

$$
Y=n_s\left(\frac{n_L}{n_H}\right)^{2p},\qquad
R=\left(\frac{n_0-Y}{n_0+Y}\right)^2.                  \tag{15.9a}
$$

Take $n_0=1,n_s=1.52,n_L=1.38,n_H=1.70$. A single pair gives about 0.000066% reflectance at 550 nm. Reversing the order to $H,L$ raises reflectance to about 15.6%. Repeating the original pair to make six layers also raises it, to about 15.5%. Additional layers change the admittance match and can make antireflection performance worse. The interface recursion always uses the current thicknesses. Equation (15.9a) supplies analytical ground truth under ideal quarter-wave conditions only.

Multilayer design must also account for thickness tolerances, angle, polarization, environmental durability, and color balance. Nanoporous or subwavelength structures can form layers with low effective refractive indices, improving index matching where conventional materials fall short. Controlling flare in the complete lens also requires addressing reflection paths and mechanical baffling.

### Separate s and p Calculations at Oblique Incidence

Take the plane of incidence to contain the optical axis $z$ and the incident ray. The s-polarized electric field is perpendicular to that plane, and the p-polarized field lies within it. In parallel, isotropic, nonmagnetic, nonabsorbing layers, the tangential wave-vector component is conserved, and Snell's law determines the refraction angles. When each layer supports a propagating wave, choose the positive $\cos\theta_j$ and write

$$
\kappa=n_0\sin\theta_0=n_j\sin\theta_j,\qquad
Y_j^{(s)}=n_j\cos\theta_j,\qquad
Y_j^{(p)}=\frac{n_j}{\cos\theta_j},\qquad
\delta_j=\frac{2\pi n_jd_j\cos\theta_j}{\lambda}.        \tag{15.9b}
$$

Here $Y$ is the tangential-field admittance normalized to the vacuum admittance. For a forward wave along $+z$, Maxwell's field relations give the ratio of tangential magnetic field to tangential electric field as $n\cos\theta/Z_0$ for s and $n/(Z_0\cos\theta)$ for p, where $Z_0$ is the vacuum wave impedance. The p amplitude here is defined using the tangential electric field, so its admittance differs from the Fresnel form based on the full electric field. The normal phase is set by $k_zd=(2\pi/\lambda)nd\cos\theta$. The optical path length along the ray, $nd/\cos\theta$, is a different quantity.

Retain the time convention $e^{+i\omega t}$ and forward propagation phase $e^{-ik_zz}$ used in Eq. (15.7). For $\sigma=s,p$ separately,

$$
M_j^{(\sigma)}=
\begin{pmatrix}
\cos\delta_j&i\sin\delta_j/Y_j^{(\sigma)}\\
iY_j^{(\sigma)}\sin\delta_j&\cos\delta_j
\end{pmatrix},\qquad
T_\sigma=\frac{Y_s^{(\sigma)}}{Y_0^{(\sigma)}}|t_\sigma|^2. \tag{15.9c}
$$

The subscript $s$ in $Y_s$ denotes the substrate. The parenthesized superscript denotes polarization. In Eq. (15.8), replace $n_0,n_s$ with the admittances on the two sides. With $B=M_{11}+Y_sM_{12}$ and $C=M_{21}+Y_sM_{22}$, the coefficients are $r=(Y_0B-C)/(Y_0B+C)$ and $t=2Y_0/(Y_0B+C)$. The admittance factor in transmittance follows from the normal average power flux $Y|E_{\mathrm{tan}}|^2/(2Z_0)$. Using $|t|^2$ alone would omit the effects of media and angle on both sides. Calculate $R_\sigma=|r_\sigma|^2$ and $T_\sigma$ separately, then use $R_\sigma+T_\sigma=1$ to check lossless energy conservation.

Without a downstream analyzer, the orthogonal s and p power fluxes add. Let $w_p$ be the p-polarized fraction of the incident power flux. Then

$$
R=(1-w_p)R_s+w_pR_p,\qquad
T=(1-w_p)T_s+w_pT_p.                                    \tag{15.9d}
$$

$w_p=1/2$ describes equal power flux in the two polarizations, including unpolarized input. The mixed result follows from adding weighted fluxes. At a bare interface, the Brewster angle satisfies $\theta_B=\arctan(n_s/n_0)$ and $R_p=0$ there. A coating generally leaves nonzero reflectance at that angle. If the single-layer thickness is fixed at $d=550\ \mathrm{nm}/(4n_c)$, at oblique incidence the phase condition $\delta=\pi/2$ occurs at $550\cos\theta_c$ nm. This locates the quarter-wave phase condition. Whether it minimizes reflectance still depends on the s or p interface amplitudes.

Begin with one layer, 45° incidence, and equal s and p fractions. Change only the angle and see how the two reflectance curves separate. Then hold the angle and vary the p fraction. The mixed power flux changes while Rs and Rp stay fixed. Finally, select “Bare interface · Brewster angle” to check the zero in p reflectance, then return to the coated case for comparison.

<div data-mb-component="oblique-coating">

![Interactive demonstration of Snell angles, reflectance spectra, and power flux for s and p coating calculations at oblique incidence](figures/experiments/oblique-coating/fallback.svg)

*Interactive demonstration. The incident medium is air and the substrate index is 1.52. The single layer has index 1.38, with thickness fixed to the 550 nm quarter-wave condition at normal incidence. At 45° incidence, the panel shows separate s and p angle plots and reflectance spectra. Discrete points on the matrix curves come from independent Fresnel recursion. Layer thicknesses are schematic.*

</div>

Playback sweeps from normal incidence to the selected angle, recalculating Snell angles, phase, and power flux at each step. Presets include ideal matching at normal incidence, the bare-interface Brewster angle, zero film thickness, and reversed layer order. The alternative algorithm starts at the substrate and sums multiple returns using full-electric-field Fresnel coefficients at the interfaces. Convert the reflected p amplitude's sign according to its basis direction and multiply the transmitted p amplitude by $\cos\theta_s/\cos\theta_0$ to compare with the matrix calculation's tangential electric-field amplitudes. See Byrnes §§2–4 and Appendix A for sign and time conventions. Different conventions can change the complex amplitude expressions without changing reflected power.

This example uses real constant refractive indices, a semi-infinite substrate, and illumination from air, with propagating waves in every layer. The calculation excludes total internal reflection, evanescent waves, absorption, material dispersion, and the back face of the substrate. More general cases require complex angles and admittances and the corresponding choice of branch for power flow.

## 15.6 Ghost Images and Veiling Flare

Reflection at two interfaces can produce a structured ghost image. Barrel scattering, surface roughness, and multiple weak reflections can raise the background locally or across a broad area, producing veiling flare (also called veiling glare). It reduces scene modulation and can leave MTF50 from a normalized slanted edge largely unchanged. For a backlight test, keep the source angle, brightness, hood, and exposure fixed. Comparing the apparent clarity of differently framed images changes the test conditions.

Coatings, blackened lens edges, internal stops, and mechanical baffling all help control stray light. The coating color seen on the front element reflects the spectrum at a particular viewing angle. Inferring the number of layers or the transmittance requires more information.

### Distinguishing Ghost Images, Veiling Flare, and Diffraction Spikes

Bright spots, washed-out regions, and starbursts may occur together in one photograph. The diagnostic checks depend on the mechanism.

| Image feature | Principal mechanism | Diagnostic check |
|---|---|---|
| Defined spot, polygon, or aperture-shaped ghost | Interface reflections form an additional imaging path, with shape depending on focus position, the stop, and source position | Move the source and change the aperture. Compare with reflection paths and stop clipping. |
| Gray veil that lifts dark areas | Bright out-of-field light, scattering from surfaces or the barrel, or multiple weak reflections add background | Hold framing and exposure fixed. Change the hood or block the source outside the field and compare dark regions and local contrast. |
| Diffraction spikes around a point source | Diffraction from aperture edges and obstructions | Use the complex-pupil and PSF methods of Chapter 12 to check the aperture shape. Rule out saturation and sensor crosstalk separately. |
| Red or purple fringes, tails, or halos | Chromatic aberration, spherical aberration, coma, defocus, scattering, or saturation may contribute | Check for exposure clipping first, then vary wavelength, image height, and focus separately. |

![Figure 15.4. Ghost images, veiling flare, and diffraction spikes](figures/numbered/15_flare_forms.svg)

*Figure 15.4. The three forms illustrate an additional reflected image, a uniform background elevation, and aperture diffraction. The sketches do not quantify energy fractions for a real lens. Surface reflection tracing, scattering models, and wave propagation calculate different quantities.*

The calculation is especially simple over a small region where the stray-light background is approximately uniform. Let $\mu_H>\mu_L\ge0$ be the original mean electron counts in the bright and dark regions and $b\ge0$ the independent mean stray-light contribution per pixel. The Michelson contrasts are

$$
C_0=\frac{\mu_H-\mu_L}{\mu_H+\mu_L},\qquad
C_b=\frac{\mu_H-\mu_L}{\mu_H+\mu_L+2b}.                  \tag{15.10}
$$

The numerator stays fixed while the denominator increases, so contrast falls. With bright and dark signals of 1000 and 100 e⁻ and a 300 e⁻ background, $C$ drops from about 0.818 to 0.529. The shot variance due to stray light remains even if its mean of 300 e⁻ is known and subtracted exactly. With a 4 e⁻ read noise, the dark-region variance is $100+300+4^2=416$ e⁻², up from 116 e⁻². Subtracting the background restores the relation between the mean signals. The counting fluctuations from the additional photons remain.

Compare “No flare” and “Add 300 e⁻” at the same original bright and dark signals. Check Michelson contrast, the total electron count in the dark region, and the difference between the signals. After ideal subtraction of the mean veil, observe the remaining shot noise due to stray light. The next section treats localized ghost images formed by double reflections.

<div data-mb-component="veiling-flare">

![Interactive demonstration of uniform stray light, Michelson contrast, and shot noise after mean subtraction](figures/experiments/veiling-flare/fallback.svg)

*Interactive demonstration. The original, the image with added uniform background, and the image after ideal mean subtraction share a display white point of 2000 e⁻. The images show expected values. Noise is reported separately from the Poisson and read-noise variances. The mean-subtracted image retains the added noise even though its displayed mean matches the original.*

</div>

A hood prevents some out-of-field light from entering. Blackening and flocking suppress reflections inside the barrel, and coatings reduce interface reflections at particular wavelengths and angles. These methods complement one another. Estimating the stray-light background in postproduction can correct some mean differences, while suppressing that light at capture also avoids its shot noise. A filter introduces additional interfaces. Record whether one was installed when comparing backlit images.

### Tracing a Double-Reflection Path to the Image Plane

The location of a ghost image depends on the full path, including refraction between the two reflections and after them. Consider two spherical lens elements. **Element 1 is bounded by S1 and S2 and has index 1.52. Element 2 is bounded by S3 and S4 and has index 1.60.** Their axial thicknesses are 4 mm and 3 mm, respectively, with an 8 mm air gap. Use monochromatic light, neglect material absorption, and take all surfaces to be uncoated.

Use coordinates $(z,y)$ in mm, with light incident from the left. $R>0$ places the center of curvature to the right of the surface vertex. Each of the four surfaces has a clear semi-aperture of 7 mm. The S1–S4 labels in the table correspond to the surfaces in the figure, where light shading identifies the glass.

| Surface | Vertex $z$/mm | $R$/mm | Refractive index on left | Refractive index on right |
| --- | --- | --- | --- | --- |
| S1 · Element 1 front | 0 | +40 | 1 | 1.52 |
| S2 · Element 1 rear | 4 | −40 | 1.52 | 1 |
| S3 · Element 2 front | 12 | −60 | 1 | 1.60 |
| S4 · Element 2 rear | 15 | +60 | 1.60 | 1 |

The adjustable-radius stop is in air at $z=8$ mm. At $z=-8$ mm, launch 41 rays at evenly spaced heights, all in the same direction and with equal incident power. The intersection plot indexes the 41 meridional rays by incident height. Report power relative to their total incident power. A two-dimensional PSF or image-plane irradiance would also require sampling over pupil area and accounting for propagation.

A spherical surface satisfies $(z-z_s-R)^2+y^2=R^2$. For each encounter, use a positive-distance intersection along the current ray direction and check that it lies on the spherical cap near the vertex and within the clear aperture. Use Snell's law for the refracted direction and $\boldsymbol d'=\boldsymbol d-2(\boldsymbol d\cdot\boldsymbol n)\boldsymbol n$ for the reflected direction, with unit direction $\boldsymbol d$ and unit normal $\boldsymbol n$. For each segment, check whether the ray must pass through the stop. A ray outside the clear opening terminates at the obstruction and contributes no image-plane power.

The default path is

$$
\mathrm{S1:T}\to\mathrm{S2:T}\to\mathrm{S3:R}\to
\mathrm{S2:R}\to\mathrm{S3:T}\to\mathrm{S4:T}\to\text{image plane},
$$

T denotes transmission and R reflection. The ray turns back toward the left at S3, turns toward the right again at S2, and passes three times through the stop in air. The labels ① and ② mark the two reflections. The step panel lists every intervening transmission. S4→S1 and S4→S2 are also available. The preset name, surface labels, and step table all follow the selected pair.

Begin with the S3→S2 path traced to the image plane. Play it segment by segment and match the four interfaces and two reflection points to the table. Keep that path and reduce only the stop radius in air to see which rays are blocked. Switching to S4→S1 selects a different full path, so shifts between different ghost images can come from both the path and its interaction with the stop.

<div data-mb-component="ghost">

![Interactive demonstration of double-reflection paths, aperture clipping, ray intersections, and Fresnel power in a two-element lens model](figures/experiments/ghost/fallback.svg)

*Interactive demonstration. S1 and S2 bound element 1, and S3 and S4 bound element 2. At the default settings, the incidence angle is 2°, the reflections are at ① S3 and ② S2, the stop radius is 3 mm, and the image plane is at z = 83 mm. Thin solid blue, thick dashed, and dark solid lines identify the forward path, return path, and forward path after the second reflection, respectively. Thin dashed gray indicates the main path. Power is reported separately.*

</div>

Without absorption, the power transmittances at each interface are $T_s=1-R_s$ and $T_p=1-R_p$. Split the incident unpolarized light into equal s and p powers, multiply the factors separately along the complete meridional path, and add the two resulting powers at the end. Preserve the polarization balance from each step for the next. The three line styles show different propagation directions for the same monochromatic light. Filled points mark reflections and open points mark transmitted refractions. Power loss is shown by the readings below.

For normal incidence on axis without clipping, let $R_a=[(1.52-1)/(1.52+1)]^2$ and $R_b=[(1.60-1)/(1.60+1)]^2$. The main-path power is $(1-R_a)^2(1-R_b)^2$. Multiply by $R_aR_b$ for the default double-reflection path, giving about 0.186309% of the incident power. This agrees with on-axis surface-by-surface tracing. An independent paraxial matrix gives a main-path focus at $z\simeq83.234911$ mm and a real focus for the default ghost at $z\simeq15.850440$ mm. For another path, the backward extensions of emerging rays may meet before S4. Mark such an intersection as virtual. These foci are axial limits. Trace each ray for off-axis sources and finite beams with spherical aberration.

Play “S3 → S2 · adjacent surfaces” and follow the step panel and highlighted surfaces to check both reversals. Move the image plane to about 16 mm and observe the ghost beam converge. When you reduce the stop radius, compare the number of surviving rays for the two paths. Returning light can cross the stop at different heights from the main beam. This calculation retains refraction, obstruction, and Fresnel losses along the double-reflection path. A stray-light analysis of the complete lens must also consider other reflection pairs, coatings, scattered background, diffraction, and sensor reflections.

## Exercises

<div data-mb-exercise="ex-15-1">

**Exercise 15.1.** Calculate the uncoated normal-incidence reflectance at the interface between air and glass with $n=1.8$.

</div>

<div data-mb-exercise="ex-15-2">

**Exercise 15.2.** For a design wavelength of 550 nm and a film refractive index of $1.38$, find the physical thickness of a quarter-wave film.

</div>

<div data-mb-exercise="ex-15-3">

**Exercise 15.3.** Use Eq. (15.3) to explain why a positive diffractive element has axial chromatic aberration of the opposite sign to an ordinary positive refractive lens.

</div>

<div data-mb-exercise="ex-15-4">

**Exercise 15.4.** Use Eq. (15.3a) to calculate first-order diffraction efficiency at the ideal design wavelength for four- and eight-level phase-quantized blazes. Give at least two factors that can lower the efficiency of a real PF element.

</div>

<div data-mb-exercise="ex-15-5">

**Exercise 15.5.** In the asphere experiment take $R=50$ mm, $k=-1$, and $A_4=-10^{-6}$ mm⁻³, and evaluate the edge at $r=12$ mm. Calculate the sag and slope, then the sag departure from a sphere with the same vertex curvature. Set only $A_4$ to zero, predict the changes in sag and slope, and check against the finite-difference reading. Explain why these surface departures are insufficient to determine the spherical aberration or MTF of the complete lens.

</div>
