# Chapter 7. Color Filter Arrays, Sampling, Demosaicing, and Color Matrices

A piece of gray cloth looks nearly neutral in daylight. Photograph it under a warm lamp, and the RAW data before white balance will often have a stronger red channel and a weaker blue channel. Boosting blue restores a neutral appearance and makes that channel's noise more visible. If the cloth also has fine stripes, the photograph may show colored ripples absent from the fabric. The first effect depends on how each pixel weights the spectrum. The second depends on where the different color samples lie. Understanding both takes two complementary models.

## 7.1 Camera Channels Integrate the Spectrum

Let $H_\lambda(\lambda)$ be the spectral exposure at an image point and $s_k(\lambda)$ the total spectral response of the $k$th type of color-filtered pixel. A model for the mean electron count is

$$
c_k=\int_0^\infty H_\lambda(\lambda)s_k(\lambda)\,d\lambda. \tag{7.1}
$$

The response $s_k$ includes the pixel area, conversion from energy to photon count, the color filter, and collection efficiency. Here $H_\lambda$ is the spectral exposure that has already reached the image-plane reference surface. Include the lens's spectral transmittance if you start with the scene spectrum in front of the lens. In particular, for pixel area $A_p$ and overall quantum efficiency $\eta_k(\lambda)$ from the reference surface to collected electrons, we can take $s_k=A_p\eta_k\lambda/(hc)$. The efficiency $\eta_k$ already accounts for losses from the color filter and effective collection area. With wavelength measured in meters, $H_\lambda$ is measured in J·m$^{-2}$·m$^{-1}$, and the integral gives the expected electron count. When using spectral density per nanometer, keep the length conversions consistent both in the integration variable and in $\lambda/(hc)$. Equal amounts of energy need not represent equal photon counts. Equation (7.1) therefore calls for a response per unit energy, with quantum efficiency as one factor. In what follows, restrict wavelengths to the operating interval $\Lambda=[\lambda_{\min},\lambda_{\max}]$, with $0<\lambda_{\min}<\lambda_{\max}<\infty$. Take the response functions to be bounded, measurable, and real-valued, and spectral exposures to be nonnegative and integrable. Responses vanish outside the interval.

**Proposition 7.1 (Existence of camera metamers).** For any three linearly independent response functions $s_R,s_G,s_B$, there exists a nonzero spectral perturbation $q(\lambda)$ such that

$$
\int q(\lambda)s_k(\lambda)\,d\lambda=0,
\qquad k\in\{R,G,B\}.
$$

**Proof.** Choose four disjoint subintervals of positive length in $\Lambda$ and let their indicator functions span $V$. They remain linearly independent when functions equal almost everywhere are identified, so $\dim V=4$. The linear map

$$
T:V\longrightarrow\mathbb R^3,\qquad
T(q)=(\langle q,s_R\rangle,\langle q,s_G\rangle,\langle q,s_B\rangle)
$$

has rank at most $3$. By the rank–nullity theorem, $\dim\ker T\ge1$, so there is a bounded, compactly supported $q\ne0$ for which all three integrals vanish. Moreover, $q$ is nonzero on a set of positive measure. Choose $\varepsilon>0$, let $K$ contain the support of $q$, and set $H_0=M\mathbf1_K$ with $M>\varepsilon\lVert q\rVert_\infty$. Then $H_0$ and $H_0+\varepsilon q$ are distinct nonnegative spectra with the same integrals in all three camera channels. $\square$

Three camera responses thus leave the spectrum underdetermined. Matching human color perception is a separate question from recovering the full spectrum. Whether two spectra that match in the camera also match for a human observer depends on how the two sets of response functions are related. Section 7.5 gives the condition for exact linear colorimetric conversion.

![Figure 7.1. Overlapping spectral responses of camera RGB channels](figures/numbered/07_spectral_channels.svg)

*Figure 7.1. The curves illustrate how camera channels respond to light. Each RAW channel integrates the incident spectrum against its own response function. A finite set of integrals leaves the spectrum ambiguous. Whether the camera can match human colorimetry depends on more than the overlap between the curves. The curves are illustrative and come from no sensor calibration.*

Writing the null direction from Proposition 7.1 as four band values makes this ambiguity tangible. Divide 400–700 nm into four bands, each 75 nm wide, and set the response outside that range to zero. Use the following response matrix for a model camera.

$$
S_0=\begin{pmatrix}0&0&1&1\\0&1&1&0\\1&1&0&0\end{pmatrix},
\qquad \boldsymbol q=(1,-1,1,-1)^{\mathsf T},\qquad S_0\boldsymbol q=0.
                                                               \tag{7.1a}
$$

The rows are R, G, and B, and the columns run from shortest to longest wavelength. Each effective energy response $s_k$ is constant within a band. Its value represents the combined response per unit energy, including the effects of filter transmittance and quantum efficiency. Consider two nonemitting, nonfluorescent materials with piecewise constant reflectances $\boldsymbol\varrho_A=\tfrac12\boldsymbol1+a\boldsymbol q$ and $\boldsymbol\varrho_B=\tfrac12\boldsymbol1-a\boldsymbol q$, where $0\le a\le\tfrac12$. All entries therefore lie in $[0,1]$. With illumination and geometric factors held fixed, relative spectral exposure density at the image plane is proportional to reflectance. Write $\boldsymbol e$ for the relative spectral exposure density of the illumination in the four bands and divide each channel integral by 75 nm. Then

$$
\boldsymbol c_A=S_0\operatorname{diag}(\boldsymbol e)\boldsymbol\varrho_A,
\qquad
\boldsymbol c_A-\boldsymbol c_B
=2aS_0\operatorname{diag}(\boldsymbol e)\boldsymbol q.             \tag{7.1b}
$$

The matrix product follows directly from integrating piecewise constant functions over intervals of equal width. When $\boldsymbol e=\boldsymbol1$, both materials have the relative linear response $(1,1,1)^{\mathsf T}$, even though their reflectances differ for $a>0$. Under spectrally uneven illumination, $S_0\boldsymbol q=0$ generally no longer implies $S_0\operatorname{diag}(\boldsymbol e)\boldsymbol q=0$. Changing the camera's response can break the match as well. For identical inputs, white balance or a fixed color matrix produces identical outputs. Neither can distinguish the spectra once that information has been lost.

At the starting settings, the two reflectances differ and all three camera channels match. Choose **Change Illumination** and see which channels begin to differ. Return to **Reference · Matching Responses**, then choose **Change Camera Response** by itself. These comparisons vary two different factors in Eq. (7.1b), the illumination and the response functions.

<div data-mb-component="metamerism">

![Interactive illustration of four-band camera metamerism and the response difference under changed illumination](figures/experiments/metamerism/fallback.svg)

*Interactive illustration of four-band camera metamerism and the response difference under changed illumination. Under the reference light, the two reflectances integrate to the same values in all three camera channels. A change in the shape of the illuminant spectrum or in the short-wavelength response of the R channel can break the match. The plot shows relative camera responses. Display RGB and human-perceived color differences are outside this calculation.*

</div>

Playback accumulates the integral wavelength by wavelength, with bar outlines showing the full result throughout. This illustrates the sum. A real camera does not expose one band at a time. An independent wavelength integral and a matrix dot product cross-check the readouts, and third-order minors check the null direction. For example, take $a=0.35$ and change the illumination to $(0.4,0.8,1.2,1.6)$. The sum remains 4, but the camera response difference becomes $(-0.28,0.28,-0.28)$. The redistribution across wavelengths produces the difference even though the total is fixed. These differences use the coordinates of this particular camera. Calculating a perceptual color difference also requires human color matching functions and an appropriate color space.

## 7.2 The Bayer Array and Spatial Sampling

A common Bayer cell is

```text
R G
G B
```

The higher density of green samples reflects an engineering tradeoff involving human luminance perception and the spectra common in natural scenes. Each site still measures a single channel. For pixel pitch $p$, the full photosite grid has a one-dimensional sampling frequency of $1/p$ and a Nyquist frequency of $1/(2p)$. Red and blue each have samples spaced $2p$ apart along rows and columns, so their axial Nyquist frequency is $1/(4p)$. The two green sites together form a staggered lattice. Its frequency support varies with direction and cannot be modeled as a smaller square pixel grid. In a gray texture, the three channels often share structure that an algorithm can use to estimate higher-frequency luminance detail. Fine colored textures can violate this assumption and produce false color.

Start with **Axial 0.30** and locate the input frequency outside the R-channel boundary. Switch between R and G to compare their frequency lattices. Then choose **R Boundary and Phase** and vary phase alone. Watch the sample modulation and interpolation artifacts. The dot on the boundary stays fixed because a phase change leaves the frequency unchanged.

<div data-mb-component="bayer">

![Figure 7.2. Spatial sampling by a Bayer color filter array](figures/numbered/07_bayer_sampling.svg)

*Figure 7.2. Each cell stores a sample from one filter channel. Demosaicing estimates RGB at each pixel from nearby samples. The output pixel count therefore differs from the number of independent measurements available for each channel.*

</div>

Before sampling, the lens PSF, integration over the pixel aperture, and any optical low-pass filter (OLPF) act on the continuous image. With $I(x,y)$ denoting the continuous image and $a(x,y)$ the pixel aperture, the ideal samples are

$$
y[m,n]=\iint I(x,y)a(x-mp,y-np)\,dx\,dy.                 \tag{7.2}
$$

The pixel integrates light over a finite area. A rectangular aperture contributes a sinc factor to the MTF. Microlenses and charge diffusion can further modify the effective aperture.

One-dimensional stripes illustrate the ambiguity of sampling. Spatial frequency counts bright-to-dark cycles per unit length. At 0.20 cycles/pixel, the pattern repeats every five pixel pitches. The frequency vector points along the direction in which the intensity alternates, so vertical stripes have a horizontal frequency vector.

**Example 7.2 (Stripes above Nyquist).** Sample the one-dimensional sinusoid $I(x)=1+\cos(2\pi\nu x)$ at $x=np$. For any integer $k$, the frequency $\nu'=\nu+k/p$ gives

$$
\cos(2\pi\nu'np)
=\cos(2\pi\nu np+2\pi kn)
=\cos(2\pi\nu np).
$$

Several continuous frequencies can therefore produce exactly the same samples. When high frequencies fold back to lower ones, the result is aliasing. In an image this can show up as moiré. An OLPF reduces aliasing by attenuating high frequencies before sampling, at the cost of raw sharpness.
The [beam-splitting low-pass model in Chapter 12](12_diffraction_psf_otf_mtf_and_sampling.md#how-a-birefringent-low-pass-filter-splits-a-point-image) computes birefringent splitting, pixel integration, and sampling as separate steps. The Gaussian kernel later in this chapter isolates the effect of varying smoothing strength and uses a different model from the beam-splitting filter.

Switch between **Low Frequency 0.20** and **High Frequency 0.80**. The continuous curves differ, but the sample points coincide. Then choose the Nyquist preset and see how a quarter-cycle phase places every sample at the mean. Finally, return to 0.80 and increase the integration width. The amplitude falls and the sampling frequency stays fixed.

<div data-mb-component="sampling">

![Figure 7.3. Two continuous frequencies give identical discrete samples](figures/numbered/07_aliasing.svg)

*Figure 7.3. Identical samples leave the original continuous frequency undetermined. Sharpening acts on both real high-frequency detail and spurious detail folded into lower frequencies. Preventing aliasing requires an intervention before sampling or additional observations.*

</div>

Taking the pixel pitch as the unit of length gives frequencies in cycles/pixel. The experiment starts at 0.80 cycles/pixel, where the samples match those of a low-frequency stripe pattern at 0.20 cycles/pixel. Set the frequency to 0.50 and the phase to a quarter cycle. Every point now falls at the mean intensity. Thus even exactly two samples per cycle can lose all modulation at certain phases.

The integration width in the experiment is $a$ pixel pitches, with $0<a\le1$. Take a continuous sinusoid with mean $0.5$ and modulation depth $0.8$, and average it over a box of that width. For $\eta=\nu p$ cycles per pixel pitch, the amplitude is multiplied by $\sin(\pi a\eta)/(\pi a\eta)$. The continuous limit at $a=0$ gives point sampling. Direct integration of the cosine gives this signed factor, with a negative value indicating a phase reversal. Integration attenuates some high frequencies while leaving the grid's Nyquist frequency at 0.50 cycles/pixel. This demonstration treats one-dimensional, single-channel sampling. Analyzing a Bayer array requires the actual coordinates of each channel's lattice.

### From One-Dimensional Stripes to Two-Dimensional Color Lattices

Use the original pixel pitch as the unit of length, so $(f_x,f_y)$ is measured in cycles/pixel. Assume each channel is band-limited to its central frequency cell. The cell for red and blue comes first below, followed by the cell for green.

$$
|f_x|<\tfrac14,\quad |f_y|<\tfrac14;
\qquad
\text{green:}\quad |f_x+f_y|<\tfrac12,\quad |f_x-f_y|<\tfrac12.       \tag{7.2a}
$$

Along the coordinate axes, the boundaries are $0.25$ for red and blue and $0.50$ for green. At $45^\circ$, all three channels have the same limiting frequency magnitude, $1/(2\sqrt2)\approx0.354$. Assume that the two green sites have the same response. The staggered green lattice has basis vectors $(1,1)$ and $(1,-1)$, and its reciprocal lattice has basis vectors $(1/2,1/2)$ and $(1/2,-1/2)$. The red and blue reciprocal lattices instead have spacing $1/2$ along both axes. These lattices give the diamond and square in Eq. (7.2a). The twofold increase in green samples does not double resolution in every direction. The inequalities are strict, and particular phases can still eliminate modulation at the boundary.

The interactive rotates the frequency vector, which is perpendicular to the stripes. Let a channel's sites be $r=r_0+\ell$, where $\ell$ runs over its sampling lattice. If $k$ is a reciprocal lattice vector, $k\cdot\ell$ is an integer. Changing the continuous sinusoid's frequency from $f$ to $f-k$ and its phase from $\phi$ to $\phi+k\cdot r_0$ then leaves every sample unchanged for that channel. Suitable origins for R, G, and B are $(0,0)$, $(1,0)$, and $(1,1)$, respectively. Omitting the phase correction for the origin gives the wrong equivalent stripes for green or blue. The plot constructs the baseband sinusoid directly from the known input. The bilinear interpolator uses only the CFA samples. It has no access to the input frequency or the fact that all three channels are identical in the source pattern. Practical demosaicing can use cross-channel correlation as prior information, so these per-channel boundaries do not give a universal resolution limit for every algorithm.

### A Texture with Multiple Frequencies

A single sinusoid makes alias frequency and phase easy to check. Real textures often contain several orientations at once. Keep the same RGGB lattice and use three known components to construct a grayscale pattern with equal values in all three channels.

$$
I(x,y)=0.5+\sum_{\ell=1}^{3}a_\ell
\cos[2\pi(f_{x,\ell}x+f_{y,\ell}y+\phi_\ell)].
$$

Coordinates are in px, frequencies in cycles/px, and phase $\phi_\ell$ in cycles. The base frequency vectors are $(0.12,0)$, $(0,0.18)$, and $(0.22,0.14)$, with amplitudes 0.14, 0.12, and 0.12 and initial phases 0, 0.17, and −0.13. The sum stays within the linear intensity range 0.12–0.88. The frequency multiplier scales all vectors and rotation turns them together. Translating the texture horizontally by $d$ changes each phase to $\phi_\ell-f_{x,\ell}d$ while the sample sites stay fixed.

The Gaussian optical low-pass filter has standard deviation $\sigma_o$ px, and the square pixel has integration width $w$ px. In this linear shift-invariant model, the amplitude multiplier for component $\ell$ is

$$
H_\ell=\exp[-2\pi^2\sigma_o^2(f_{x,\ell}^2+f_{y,\ell}^2)]
\operatorname{sinc}(w f_{x,\ell})\operatorname{sinc}(w f_{y,\ell}),
\qquad \operatorname{sinc}(u)=\frac{\sin(\pi u)}{\pi u}.
$$

At $w=0$, use the point-sampling limit. Apply these responses before taking CFA samples. The panel labeled **Known Ground Truth after Imaging** shows this effective continuous image. Bilinear interpolation has access only to the mosaic and CFA layout. Now fold each component back according to the reciprocal lattice of each color channel to construct an equivalent RGB image after optical imaging but before discrete sampling. By the sample identity above and linear superposition, it gives exactly the same observations at every CFA site, while the unobserved colors can differ. This counterexample is constructed from the known pattern, independently of the interpolator. The equivalent image is allowed to contain color.

First compare **Low-Frequency Texture** and **Multifrequency Aliasing**, checking the frequency locations and RGB error. Then switch from **Multifrequency Aliasing** to **Add Optical Low-Pass Filtering**. The frequency multiplier stays at 1.6, so blur is the only variable. Compare panels 2, 4, and 6, and confirm that panel 5 and the original still give the same CFA observations. Panel 5 shows the constructed counterexample.

<div data-mb-component="bayer-texture">

![Interactive illustration of a multifrequency grayscale texture, Bayer observations, interpolation, and an equivalent baseband pattern](figures/experiments/bayer-texture/fallback.svg)

*Interactive illustration showing the pattern before integration, the ground truth after imaging, the RGGB observations, the bilinear reconstruction, and an equivalent RGB image. The colors serve as visual guides without real-camera colorimetric calibration. The sixth panel shows channel differences on their own, and the frequency plot marks the three components and their folded positions. As the texture shifts slowly, the false color varies with phase. The sample lattice and frequency boundaries stay fixed.*

</div>

In the low-frequency preset, every component lies inside the central frequency cells of all three colors. The constructed equivalent image coincides with the ground truth, yet bilinear interpolation still introduces filtering error, including small channel differences. A colored fringe alone cannot establish that aliasing accounts for all of it. Optical low-pass filtering reduces high-frequency amplitude, and pixel integration attenuates some frequencies as well. Both leave the sampling boundaries in place.

All linear errors are calculated in the same 46×46 interior region, excluding a one-pixel border. Display gamma is excluded from RMSE. At the default settings, the largest difference between the equivalent image and the original across all 2304 CFA sites is at the scale of floating-point rounding, yet the interior RGB RMSE is approximately 0.124. The sample values for the individual channels thus fail to determine a unique image. Adding a joint prior that all three channels are identical changes the set of admissible images, so the counterexample does not rule out algorithms that exploit cross-channel correlation.

## 7.3 Estimating Missing Samples by Demosaicing

Demosaicing estimates the two missing channels at each site from neighboring samples. The simplest bilinear method estimates green at a red site by averaging the four adjacent green samples, and blue by averaging the four diagonal blue samples. For example,

$$
\widehat G_{m,n}
=\frac14(G_{m-1,n}+G_{m+1,n}+G_{m,n-1}+G_{m,n+1}).        \tag{7.3}
$$

Equation (7.3) works where color varies smoothly. At a high-contrast edge, it mixes values from both sides and can produce color fringes or zipper artifacts. Modern algorithms estimate edge orientation or channel correlations, or use learned priors. A single set of aliased samples remains compatible with multiple originals.

### Interpolation Changes the Spatial Noise Statistics

Consider a row of same-color samples spaced two pixels apart. Let the original noise terms $X_j$ be independent, with mean zero and variance $\sigma^2$. With fixed linear interpolation, $Y_{2j}=X_j$ and $Y_{2j+1}=(X_j+X_{j+1})/2$. The odd sites have half the variance, while $\operatorname{Cov}(Y_{2j},Y_{2j+1})=\sigma^2/2$ and the covariance of neighboring odd sites is $\sigma^2/4$. These results follow by expanding the products and using independence and zero means.

For a window mean $\bar Y=N^{-1}\sum_iY_i$, keep all the covariance terms.

$$
\operatorname{Var}(\bar Y)=\frac1{N^2}\sum_{i,j}
\operatorname{Cov}(Y_i,Y_j).
$$

To cross-check, write $\bar Y$ as a weighted sum of the independent original samples $X_j$ and sum the squares of the effective weights. For the average of $Y_0,Y_1,Y_2,Y_3$, the original samples have weights $3/8,1/2,1/8$, yielding a variance of $13\sigma^2/32$. Treating the four outputs as independent would give only $3\sigma^2/16$.

The starting window contains four interpolated outputs. Raise the noise standard deviation from 3 to 6 DN. The predicted variance quadruples. Restore 3 DN and switch to a 16-point window. Compare **Actual Window Standard Deviation** with **Assuming Independence** to see why the number of output pixels alone cannot predict the benefit of averaging over an area.

<div data-mb-component="demosaic-noise">

![Interactive illustration of spatial covariance and averaging after linear interpolation of same-color samples](figures/experiments/demosaic-noise/fallback.svg)

*Interactive illustration of fixed linear interpolation along a one-dimensional, same-color row. The original standard deviation is 3 DN, with 8192 independent repetitions and an average over the first four outputs. The full covariance, effective weights on the original samples, and sample variance provide three ways to check the result.*

</div>

Lower noise in one demosaiced pixel and the noise reduction achieved by averaging a region are two different quantities. Real algorithms can pick interpolation directions based on edges, making the weights depend on the noisy observations themselves. In that case, the analysis must account for how the algorithm chooses the weights before using any covariance formula.

## 7.4 How White Balance Affects Signal and Noise

Under a particular illuminant, a neutral object might have the following camera-channel mean ratios. These are linearized RAW signals after per-channel black-level subtraction, with all channels normalized on the same scale.

$$
(R,G,B)=(0.45,1.00,0.30).
$$

Taking green as the reference gives the white balance gains

$$
(w_R,w_G,w_B)=(2.22,1,3.33).
$$

With these gains fixed, a neutral object has three channel values of approximately $(1,1,1)$, and the blue-channel noise standard deviation also increases by a factor of 3.33. Multiplying the mean and standard deviation of an unclipped channel by the same gain leaves its SNR unchanged. Once the object is rendered neutral, however, the weaker blue channel contributes more visibly to the noise in the image. For example, if blue has an input mean of 100 e⁻ and a noise standard deviation of 12 e⁻, tripling the signal on an input-referred electron scale gives 300 and 36, respectively. The SNR is still 8.33. Clipping afterward can discard highlight information. RAW development therefore typically uses floating-point intermediates and postpones display clipping.

## 7.5 From Camera RGB to a Standard Color Space

White-balanced camera RGB still uses device-dependent coordinates. For a given illuminant and set of calibration conditions, a $3\times3$ matrix can approximate the mapping to CIE XYZ.

$$
\boldsymbol X
=M\operatorname{diag}(w_R,w_G,w_B)\boldsymbol c_\mathrm{cam}. \tag{7.4}
$$

Here $\boldsymbol X$ denotes the CIE XYZ tristimulus values normalized to a specified scale, and the white balance matrix is $W_b=\operatorname{diag}(w_R,w_G,w_B)$. Write the CIE color matching functions as a vector $\boldsymbol t(\lambda)$ and the camera responses as $\boldsymbol s(\lambda)$. This makes it possible to state exactly when a color matrix can be exact. Absorb the common exposure and normalization constants into $\boldsymbol t$ so that $\boldsymbol X=\int_\Lambda H_\lambda(\lambda)\boldsymbol t(\lambda)\,d\lambda$. Assume that $\boldsymbol t$ is bounded and measurable as above.

**Proposition 7.3 (A linear colorimetric map valid for all spectra).** Under the integrability assumptions of this section, let $M_0\in\mathbb R^{3\times3}$. Then $\boldsymbol X=M_0\boldsymbol c_\mathrm{cam}$ for every nonnegative integrable spectrum $H_\lambda$ if and only if

$$
\boldsymbol t(\lambda)=M_0\boldsymbol s(\lambda)
\quad\text{for almost every }\lambda\in\Lambda.              \tag{7.5}
$$

**Proof.** For sufficiency, multiply Eq. (7.5) by $H_\lambda$ and integrate. Conversely, for one row of the matrix, let $d(\lambda)$ be the difference between the color matching function and the corresponding linear combination of responses. Assume $\int H_\lambda d=0$ for every nonnegative integrable spectrum. If $d>0$ on a set of positive measure, then some set $\{d\ge1/n\}$ also has positive measure. Choosing its indicator function as $H_\lambda$ gives a strictly positive integral, a contradiction. Applying the same argument to $-d$ gives $d=0$ almost everywhere. Applying it row by row proves necessity. $\square$

When the three camera responses are linearly independent, this is the Luther condition. The camera responses and CIE color matching functions span the same three-dimensional space. For background, see Zhu and Finlayson's [study of colorimetric cameras](https://arxiv.org/abs/2005.06421). Three human tristimulus values likewise leave the full spectrum undetermined. Colorimetric matching can therefore succeed without spectral reconstruction. A real camera that fails to satisfy Eq. (7.5) can only fit an approximate matrix for a selected set of color samples and illuminants.

Arrange the white-balanced camera values for the calibration patches in a matrix $C\in\mathbb R^{3\times n}$ and the reference XYZ values in $X\in\mathbb R^{3\times n}$. To minimize $\|X-MC\|_F^2$, set the derivative with respect to $M$ to zero, giving $MCC^T=XC^T$. If $CC^T$ is invertible, the solution is

$$
M=XC^T(CC^T)^{-1}.                                      \tag{7.6}
$$

This minimizes squared XYZ error on the chosen samples. Perceptual weights, other light sources, or different color patches give a different fit. A dual-illuminant profile interpolates between calibrations, and still needs testing under illuminants outside the calibration set, such as narrowband LEDs.

Color mixing propagates noise as well. If camera RGB has noise covariance $\Sigma_\mathrm{cam}$, the linear transformation gives the following result by $\operatorname{Cov}(AZ)=A\operatorname{Cov}(Z)A^T$.

$$
\Sigma_{XYZ}=MW_b\Sigma_\mathrm{cam}W_b^TM^T.              \tag{7.7}
$$

Even when the input channels have uncorrelated noise, the output XYZ channels are usually correlated. Large coefficients in the matrix can also amplify certain noise components. Evaluating color processing calls for assessing color error and noise together.

### Mean, Variance, and Correlation after White Balance and Color Mixing

In a spatially uniform region, take the three channel means to be $\boldsymbol\mu=e(800,1600,640)$ e$^-$, where $e>0$ is the actual exposure multiplier. To isolate noise propagation, use a Gaussian approximation for high counts below saturation.

$$
X_j=\mu_j+\sqrt{\mu_j+4^2}\,Z_j+\sigma_cZ_c,\qquad
\Sigma_{ij}=\mathbf1_{i=j}(\mu_j+16)+\sigma_c^2.        \tag{7.7a}
$$

The four variables $Z_R,Z_G,Z_B,Z_c$ are mutually independent standard normal variables. Both $4$ and $\sigma_c$ are in e$^-$ RMS. The independent terms combine high-count shot variance with four-electron read noise. The common term adds the same perturbation to all three channels. The Gaussian approximation describes noise on a continuous electron scale. The earlier interpolation experiment addresses the spatial correlations from the CFA and demosaicing.

Use white balance $W=\operatorname{diag}(w_R,1,w_B)$. For positive gains, the mean and standard deviation of channel $j$ both scale by $w_j$, so their ratio, the SNR, stays fixed. For the correlation between two channels, numerator and denominator both scale by $w_iw_j$, and the ratio is again unchanged. Color mixing changes the cross-covariances. The demonstration uses

$$
K=\begin{pmatrix}1.4&-0.3&-0.1\\-0.15&1.3&-0.15\\-0.1&-0.4&1.5\end{pmatrix},
\qquad M_\beta=(1-\beta)I+\beta K,\quad0\le\beta\le1.   \tag{7.7b}
$$

Each row of $K$ sums to 1, so it preserves the white-balanced neutral axis $(v,v,v)$. This is a model matrix with output coordinates $Y_1,Y_2,Y_3$, independent of any calibrated XYZ space or display RGB space. Let $A=M_\beta W$. We can check the matrix product in Eq. (7.7) by summing over independent noise sources. The $i,j$ entry is $\sum_k A_{ik}A_{jk}(\mu_k+16)+\sigma_c^2(\sum_kA_{ik})(\sum_kA_{jk})$. Substitute Eq. (7.7a), expand, and drop the cross expectations between independent zero-mean variables to obtain this expression.

Choose **Channel Gains Only** and compare the mean, standard deviation, and SNR of the same channel before and after white balance. Then select **Independent Inputs, Correlated Outputs** to see the color matrix rotate the noise ellipse. Capturing two stops less light changes the input observations and is a separate comparison from multiplying by a gain.

<div data-mb-component="white-balance">

![Interactive illustration of noise covariance before and after white balance and matrix mixing](figures/experiments/white-balance/fallback.svg)

*Interactive illustration at reference exposure, with white balance gains $(2,1,2.5)$, common noise of 8 e$^-$ RMS, and mixing set to 1. The three panels share the same deviation coordinates and plot 128 samples from one batch along with the analytical 1σ ellipse. The full statistics use 4096 samples and covariance with divisor $N-1$. The white-balanced values are on the input-referred electron scale e_ref. The multiplication adds no physical electrons.*

</div>

With the common input term switched off, mixing can still correlate the outputs. With mixing switched off, white balance only rescales them. Playback highlights these two steps in sequence using the same observations. All intermediates stay in floating point and unclipped, so the linear covariance formula holds exactly within the model. The 1σ ellipse describes the spread of observations. It has probability $1-e^{-1/2}\approx39.3\%$ under the two-dimensional Gaussian, since the standardized squared radius follows a $\chi^2$ distribution with two degrees of freedom. Integrating the radial density $r e^{-r^2/2}$ from 0 to 1 gives the stated probability. A confidence region for the mean would describe a different quantity.

After color conversion, choose a working gamut, a tone curve, and a display transform. A gamut such as S-Gamut3, ACEScg, or Rec.2020 specifies the primaries and coordinates. A transfer curve such as S-Log3 or LogC4 specifies how values encode light and dark tones.

## Exercises

<div data-mb-exercise="ex-7-1">

**Exercise 7.1.** The pixel pitch is $3.76\ \mu\mathrm m$. Calculate the one-dimensional Nyquist frequency in the sensor plane, in lp/mm.

</div>

<div data-mb-exercise="ex-7-2">

**Exercise 7.2.** A neutral gray patch has linear RAW channel means of $(800,1600,640)$ DN after black-level subtraction, with the same code-value scale for all three channels. Find the white balance gains using green as the reference. The channel RMS noise after black-level subtraction is $(20,30,18)$ DN. Calculate the noise after white balance, treating the gains as fixed and ignoring uncertainty in their estimation.

</div>

<div data-mb-exercise="ex-7-3">

**Exercise 7.3.** With a sampling frequency of $100$ cycles/mm, use the frequency equivalence relation to find the frequency in $[0,50]$ cycles/mm to which a $70$ cycles/mm sinusoid aliases.

</div>

<div data-mb-exercise="ex-7-4">

**Exercise 7.4.** Independent original samples from a single color channel have a noise standard deviation of 3 DN. Apply the fixed linear interpolation from §7.3 and average $Y_0,Y_1,Y_2,Y_3$. First find the three effective weights on the original $X_j$ and calculate the variance of the average. Then calculate the result obtained by treating the four interpolated outputs as independent. Predict which answer is closer to the demonstration's repeated trials and compare both with the 8192 observations. How do the two variances change if the input standard deviation rises to 6 DN?

</div>
