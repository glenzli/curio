# Chapter 14. Glass, Resin, Fluorite, and Low-Dispersion Materials

A positive lens can focus green light on the sensor while red and blue light come to focus in front of or behind it. Changing the material changes the separation between these focal positions. Adding a negative element can cancel some of the chromatic aberration because its optical power varies in the opposite direction. Glass, fluorite, and optical resins differ in refractive index, dispersion, and the surface shapes they can be made into. Weight, thermal properties, and manufacturing processes also constrain the choice of material.

## 14.1 Refractive Index and Abbe Number

Write the refractive index of a material as $n(\lambda)$. Common Fraunhofer reference wavelengths are $\lambda_F=486.13$ nm, $\lambda_d=587.56$ nm, and $\lambda_C=656.27$ nm. The Abbe number is defined by

$$
V_d=\frac{n_d-1}{n_F-n_C}.                               \tag{14.1}
$$

A larger $V_d$ indicates lower relative dispersion across these three wavelengths. It reduces the full $n(\lambda)$ curve to a single number, leaving anomalous partial dispersion and behavior in the infrared or ultraviolet unspecified.

One definition of a relative partial dispersion is

$$
P_{gF}=\frac{n_g-n_F}{n_F-n_C}.                           \tag{14.2}
$$

The $g$ line is at about 435.83 nm. Two materials with similar $n_d$ and $V_d$ can still have different refractive indices at this shorter wavelength, leading to different residual chromatic aberrations in the blue-violet region.

For ordinary optical glasses, $P_{gF}$ and $V_d$ approximately follow an empirical trend on a glass map. Materials that depart from that trend can help correct the secondary spectrum. ED, UD, and Super ED are manufacturers' material categories with manufacturer-specific criteria. Consult the glass map and consider the material's role in the particular design.

Catalogs often give refractive index as a function of wavelength using an empirical Sellmeier equation

$$
n^2(\lambda)
=1+\sum_{j=1}^{J}\frac{B_j \lambda^2}{\lambda^2-C_j}.   \tag{14.2a}
$$

The coefficients $B_j,C_j$ are fitted for each material, and the units of $\lambda$ must agree with the convention for $C_j$. The equation fits measurements over the wavelength and temperature range specified in the catalog. Extrapolation across an absorption edge or far outside the fit range is unreliable. Optical design software uses the full $n(\lambda)$ curve in addition to $n_d,V_d$, since materials with similar Abbe numbers can have different partial dispersions.

![Figure 14.1. Glass map of refractive index versus Abbe number](figures/numbered/14_glass_map.svg)

*Figure 14.1. The horizontal axis gives Abbe number and the vertical axis gives refractive index. The points illustrate the range of combinations available in different materials. Material selection also requires the manufacturer's melt data, partial dispersion, transmission, and thermal data.*

## 14.2 Conditions for a Cemented Achromatic Doublet

For two thin lenses in contact with optical powers $\Phi_1,\Phi_2$, the total optical power is

$$
\Phi=\Phi_1+\Phi_2.                                      \tag{14.3}
$$

To first order, the axial chromatic aberration is approximately proportional to $\Phi_i/V_i$. To bring the $F,C$ lines to a common focus, the powers must satisfy the achromatization condition

$$
\frac{\Phi_1}{V_1}+\frac{\Phi_2}{V_2}=0.                 \tag{14.4}
$$

Solving the two equations gives

$$
\Phi_1=\Phi\frac{V_1}{V_1-V_2},
\qquad
\Phi_2=-\Phi\frac{V_2}{V_1-V_2}.                         \tag{14.5}
$$

If $V_1>V_2$ and the total power is positive, the lower-dispersion crown element has the stronger positive power and the higher-dispersion flint element has negative power.

**Example 14.1 (Choosing the Powers and Checking Chromatic Correction).** The target total power is $\Phi=0.01\ \mathrm{mm}^{-1}$, corresponding to a 100 mm focal length. Take $V_1=60,V_2=30$. Equation (14.5) gives the positive element a power of $0.01\times60/(60-30)=0.02\ \mathrm{mm}^{-1}$ and the negative element a power of $-0.01\times30/(60-30)=-0.01\ \mathrm{mm}^{-1}$. Their focal lengths are 50 mm and $-100$ mm, respectively. Now check the total power and the chromatic correction separately.

$$
0.02-0.01=0.01\ \mathrm{mm}^{-1},\qquad
\frac{0.02}{60}-\frac{0.01}{30}=0.
$$

The difference between the positive and negative power magnitudes leaves the desired converging power, while the dispersion contributions cancel exactly. The magnitude of each element's power is at least as large as the total power, so the design still needs to be checked for curvature, manufacturing errors, and other aberrations.

Select “Single-element baseline,” then “N-BK7 + N-F2.” Keep the total d-line focal length at 100 mm and compare the separation between the F and C foci. Next, change only the power split and watch the two foci separate again. The same-glass preset lets you test whether a positive and negative element made of the same glass can independently correct chromatic aberration at a fixed total focal length.

<div data-mb-component="achromat">

![Figure 14.2. A positive low-dispersion element and a negative high-dispersion element form an achromatic doublet](figures/numbered/14_achromat.svg)

*Figure 14.2. Catalog dispersion data for N-BK7 and N-F2 are used to calculate a contact thin doublet. With a total d-line focal length of 100 mm and the powers set by Eq. (14.5), the F and C lines share a focus at about 100.051 mm. Their common focus is still slightly displaced from the d-line focus. The solid blue and dashed red lines coincide, representing the F and C lines, respectively. The thin-group arrow marks the positive power of the combined doublet. The glass curvatures and thicknesses require a separate design.*

</div>

The example uses round Abbe numbers to make the arithmetic easy. The interactive model uses the catalog Sellmeier coefficients for SCHOTT N-BK7 and N-F2 to calculate refractive indices from 435.83 to 700 nm and finds the foci with the contact thin-lens model. Holding the total d-line focal length fixed, increasing the positive element's power requires increasing the magnitude of the negative element's power. “Auto F/C power split” solves Eq. (14.5). With two elements of the same glass, this solution is unavailable at nonzero total power. Moving the image plane lets you compare geometric defocus spots for different spectral lines. The spots exclude diffraction, element thickness, and other aberrations. A complete prescription for a cemented doublet requires more than the catalog material data.

If the chosen materials have $V_1=V_2=V$, Eq. (14.4) becomes $(\Phi_1+\Phi_2)/V=\Phi/V=0$. In this contact thin-lens model, bringing the F and C lines to a common focus then requires zero total power. Using materials with different dispersions supplies the additional degree of freedom.

First-order achromatization leaves residual color at other wavelengths. Let the shape factor of element $i$ be $K_i$, so that its thin-lens power is $\Phi_i(\lambda)=K_i[n_i(\lambda)-1]$. Definition (14.1) gives

$$
\Phi_{i,F}-\Phi_{i,C}=\frac{\Phi_{i,d}}{V_i}.             \tag{14.5a}
$$

Using Definition (14.2) gives

$$
\Phi_{i,g}-\Phi_{i,F}
=\frac{\Phi_{i,d}}{V_i}P_{gF,i}.                         \tag{14.5b}
$$

For a two-element system satisfying Eq. (14.4), $\Phi_{2,d}/V_2=-\Phi_{1,d}/V_1$, so the residual $g-F$ power difference is

$$
\Delta\Phi_{gF}
=\frac{\Phi_{1,d}}{V_1}(P_{gF,1}-P_{gF,2}).              \tag{14.5c}
$$

When the F–C chromatic difference cancels, Eq. (14.5c) still contains the difference between the relative partial dispersions of the two materials. Choosing a material with anomalous partial dispersion allows the designer to adjust this difference. Abbe numbers alone leave the remaining blue-violet focal positions undetermined.

## 14.3 Optical Glass

Optical glasses are a family of amorphous materials made with controlled composition, annealing, and homogeneity. Glass catalogs list properties that include the following.

- $n_d,V_d$ and Sellmeier coefficients for wavelength-dependent refractive index
- Anomalous partial dispersion
- Internal transmission and bubble and striae grades
- Density, hardness, thermal expansion, transition temperature, and chemical durability
- Melt-to-melt index tolerances and stress birefringence

A higher refractive index allows the same optical power at lower curvature, which can help thin an element or change the lens layout. It often comes with greater dispersion, density, or reflection. Low-dispersion materials provide flexibility in chromatic correction. The optical power assigned to such a material depends on the curvature, thickness, aperture, and other aberrations.

## 14.4 Dispersion and Material Properties of Fluorite

Photographic fluorite elements are usually made from artificially grown calcium fluoride crystals, CaF$_2$. Fluorite has a low refractive index, very low dispersion, anomalous partial dispersion useful for reducing residual color, and broad spectral transmission. Combining a convex fluorite element with a concave high-dispersion glass element can suppress the secondary spectrum more effectively than a conventional crown/flint combination, which is especially useful in long-focus lenses.

Fluorite is a crystal. Large, high-purity crystals are difficult to grow, anneal, and polish. The material is relatively soft and has different thermal properties from glass. Canon's technical material documents the manufacturing requirements for synthetic fluorite, from crystal growth through specialized polishing.

The distribution of optical power determines how effectively a lens makes use of fluorite's dispersion properties. Surface errors, decentering, focus, and other aberrations also affect the finished lens. Modern low-dispersion glasses can provide similar chromatic correction in some designs and have different manufacturing requirements.

## 14.5 Resin Elements and Hybrid Aspheres

Common resins and plastics in photographic optics include PMMA, PC, COP, and COC. Their engineering advantages over glass include the following.

- Low density
- The ability to injection mold complex two-sided aspheres, locating features, and arrays in a single operation
- Low per-unit cost at high production volumes
- Low moisture absorption, low birefringence, and good visible-light transmission in some COP and COC materials

Constraints include a narrower range of refractive index and dispersion, greater thermal expansion, lower elastic modulus, changes in shape or refractive index with temperature and humidity, and residual molding stress and birefringence. Resin formulations vary widely, so any numerical specification applies to a particular material.

Phone camera lenses make extensive use of injection-molded resin aspheres. The advantages in surface complexity, weight, and mass production outweigh the narrower choice of materials. Large interchangeable lenses sometimes use a replicated resin asphere on a glass substrate or a specialized resin in a PF element. Optical applications also require control of material purity, molding shrinkage, surface accuracy, and residual stress.

## 14.6 Temperature, Homogeneity, and Image Quality

Changes in focal length with temperature arise from thermal changes in surface curvature and element spacing, as well as $dn/dT$. Long-focus, large-aperture, and high-precision lenses can use different materials and barrel designs for passive thermal compensation or compensate through focus control. Resins generally show greater temperature sensitivity. Short optical paths and software calibration can help manage it in compact systems.

For a thin lens that expands uniformly, the lensmaker's equation gives an estimate of the effect. Let $\alpha_T$ be the coefficient of linear expansion. Take the refractive index of air to be approximately constant and scale both radii of curvature by $1+\alpha_T\Delta T$. Taking the logarithmic temperature derivative of the optical power $\Phi=(n-1)(1/R_1-1/R_2)$ gives

$$
\frac1f\frac{df}{dT}
\approx\alpha_T-\frac1{n-1}\frac{dn}{dT}.                \tag{14.6}
$$

For illustrative values $n=1.50$, $\alpha_T=8\times10^{-6}\ \mathrm K^{-1}$, and $dn/dT=2\times10^{-6}\ \mathrm K^{-1}$, the fractional rate of change in focal length is $4\times10^{-6}\ \mathrm K^{-1}$. A 100 mm thin lens warmed by 20 K gains about $8\ \mu\mathrm m$ in focal length. A prediction of the focus shift of an assembled lens also requires the expansion of the barrel and changes in group spacing and sensor position. This estimate shows why thermal compensation depends on both materials and structure.

Refractive-index inhomogeneity, stress birefringence, bubbles, and striae introduce wavefront errors beyond those predicted from the ideal surface shapes. Manufacturing and environmental factors therefore affect the wavefront and MTF of the finished lens. Inspect actual samples as well as the catalog data.

### Separating Focal Length Drift from Barrel Expansion

Let $a=\alpha_T$ and $b=dn/dT$, and assume linear material laws over the given temperature range, with $n(T)=n_0+b\Delta T$ and $R_i(T)=R_{i0}(1+a\Delta T)$. The thin-lens form of the lensmaker's equation gives

$$
f(T)=f_0\frac{(1+a\Delta T)(n_0-1)}{n_0-1+b\Delta T}.
$$

If the barrel positions the sensor relative to the thin lens, with initial length $f_0$ and a linear expansion coefficient $a_b$, the sensor position is $z_s(T)=f_0(1+a_b\Delta T)$ and the residual defocus is $f(T)-z_s(T)$. The first-order expansion is $f_0[a-b/(n_0-1)-a_b]\Delta T$. The difference can have either sign even if both the focal point and the barrel move rearward.

Select “Free thin lens,” “Barrel expansion,” and “First-order thermal compensation” in turn. Keep the temperature change at 20 K. Compare the displacement of the lens focus with that of the sensor plane, then compare their difference across the presets. Finally, change only the sign of the temperature change to check the direction. Thermal compensation aims to reduce the relative defocus between the focal point and the sensor plane.

<div data-mb-component="thermal-focus">

![Interactive demonstration of the separate effects of thermal index drift, glass expansion, and barrel expansion](figures/experiments/thermal-focus/fallback.svg)

*Interactive demonstration of a 100 mm thin lens with the illustrative thermal parameters from the text and a barrel expansion coefficient of 12 ppm/K. Use the glass thermal parameters specified in this section to compare the finite-temperature-change equation with the first-order derivative.*

</div>

For a 20 K increase, the lens focal length increases by about 8 μm. A barrel with a coefficient of 12 ppm/K moves the sensor rearward by 24 μm, leaving about −16 μm of defocus. First-order thermal compensation requires matching the change in focal length to the sensor displacement. The page also checks the residual partial dispersion of the two catalog glasses used earlier. The g line can focus elsewhere even when F and C share a focus. The catalog dispersion data and the thermal parameters specified here are separate inputs. The example uses illustrative thermal properties in place of those of the two catalog glasses.

## Exercises

<div data-mb-exercise="ex-14-1">

**Exercise 14.1.** A material has $n_d=1.60,n_F=1.615,n_C=1.593$. Calculate $V_d$.

</div>

<div data-mb-exercise="ex-14-2">

**Exercise 14.2.** A contact doublet has a total focal length of 200 mm and uses materials with $V_1=70,V_2=35$. Use Eq. (14.5) to find the optical power and focal length of each element.

</div>

<div data-mb-exercise="ex-14-3">

**Exercise 14.3.** State one optical or manufacturing advantage of resin lens elements over glass and one trade-off in environmental stability. Explain why the material category alone does not predict a low MTF.

</div>

<div data-mb-exercise="ex-14-4">

**Exercise 14.4.** At the d line, an achromatic doublet has $\Phi_1=0.020\ \mathrm{mm}^{-1},V_1=60,P_{gF,1}=0.64$ and $\Phi_2=-0.010\ \mathrm{mm}^{-1},V_2=30,P_{gF,2}=0.61$. Verify the first-order achromatization condition and find the residual $g-F$ power difference using Eq. (14.5c).

</div>

<div data-mb-exercise="ex-14-5">

**Exercise 14.5.** Use the 100 mm thin lens from the text, with $n_0=1.50$, a glass expansion coefficient of 8 ppm/K, and $dn/dT=2$ ppm/K. Increase the temperature by 20 K. First predict the change in focal length and the sensor displacement for a 12 ppm/K barrel. Then change only the barrel coefficient to its first-order compensation value. Compare the finite-temperature-change equation with the first-order derivative. Does first-order compensation leave exactly zero residual defocus? All thermal parameters are illustrative inputs.

</div>
