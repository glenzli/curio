# Chapter 17. Reading MTF Charts, Testing Lenses, and Analyzing Imaging Systems

Photograph the same test chart with a different focus or sharpening setting and you can get a different MTF50. The response has changed, but did the change come from the lens, the image plane, or digital processing? Before testing, decide whether you are measuring the lens's local optical performance or the output of a particular camera and development workflow. A slanted-edge curve reflects imaging, sampling, and processing together. The focus settings, lens samples, and repeated captures determine which sources of error the test can distinguish.

## 17.1 Reading MTF Charts and Checking Test Conditions

When reading a manufacturer's or laboratory's curves, check the following in order.

1. Whether the horizontal axis is image height, spatial frequency, or defocus.
2. Whether frequency is given in lp/mm, cycles/pixel, or units based on picture height.
3. The aperture and focal length.
4. The object distance.
5. The wavelength and whether the test uses monochromatic light or weighted white light.
6. The definitions of sagittal and tangential.
7. Whether the curve is a design calculation, a diffraction MTF, a measurement of one sample, or a statistic across multiple samples.
8. Whether the curve includes the sensor, optical low-pass filter, and sharpening.

[Figure 12.4](12_diffraction_psf_otf_mtf_and_sampling.md#126-sm-curves-and-orientation) draws the orientation of the bars separately from the frequency direction. Check the directions in the legend before interpreting the S/T or S/M labels, which can otherwise be easy to reverse.

A typical manufacturer chart plots image height from the center to the corner, with S/T curves at 10, 30, or 40 lp/mm. A high curve at 10 lp/mm indicates good contrast in large structures. Higher-frequency curves describe fine detail more directly. Manufacturers can use different frequencies and calculation conditions, so relative curve height alone is insufficient for comparing brands.

Start at a fixed spatial frequency of 30 lp/mm. Move the image-height control alone and read the MTF from the center to the corner. Then choose **Refocus at Current Position**. Compare the fixed-plane and refocused readings against the focal-plane plot. The point where an image-height curve crosses 0.5 is a distance from the center.

<div data-mb-component="field">

![Figure 17.1. How to read a manufacturer's MTF chart plotted against image height](figures/numbered/17_mtf_chart.svg)

*Figure 17.1. With image height on the horizontal axis, each curve corresponds to a specified frequency, direction, aperture, object distance, and calculation condition. The illustration uses a centered, rotationally symmetric system, so the S/T curves for the same frequency coincide on axis and separate off axis. Comparing manufacturers requires matching conditions, and S/T separation alone cannot rate bokeh.*

</div>

### MTF versus Image Height and versus Frequency

The Chapter 12 demonstration holds the image position and imaging conditions fixed while varying spatial frequency. The image-height plot here holds frequency fixed and compares MTF from center to corner. Where an image-height curve falls to $0.5$, the horizontal coordinate gives an image height. MTF50 instead gives the spatial frequency at which the response falls to $0.5$, at a fixed position and under stated conditions. If the frequency curve is nonmonotonic or crosses that level more than once, specify which crossing you use.

For example, at one image height, suppose the MTF is $0.90$ at 10 lp/mm and $0.45$ at 30 lp/mm. In a linear model, input sinusoids with modulation $0.80$ give output modulations of $0.72$ and $0.36$, respectively. Those two points give the transfer at two frequencies. They cannot determine the full response, and interpreting $0.45$ as “45% of the pixels are sharp” misreads the measurement. A frequency of 30 lp/mm means 30 bright-and-dark cycles per millimeter, so $1/30$ mm is the width of a full cycle, including both the black and white portions.

The interactive uses the Gaussian model from Chapter 13. Compare curves at 10 and 30 lp/mm and move the image plane to see whether refocusing restores MTF at the edge. A substantial recovery shows that field curvature strongly affects a fixed-plane test in this model. With astigmatism, also compare the best-focus locations in both directions. In physical measurements, chart tilt, camera pose, and sample variation can change the results and need their own checks.

### MTF and Other Optical Tests

At a fixed image height, focus plane, and set of imaging conditions, the PSF gives the energy distribution of a point image. The OTF retains both magnitude and phase of the frequency response, and the MTF retains only the magnitude. To analyze field curvature, scan focus. Distortion calls for measuring the mapping of positions, and glare calls for observing the background formed by scattered light. These tests complement MTF and help explain why a curve changes.

For a manufacturer example, see [Nikon's guide to MTF charts](https://imaging.nikon.com/imaging/lineup/lens/mtf_chart/). Check the image-height axis, frequencies, and diagrams of the S/M directions before comparing it with the model here. [Edmund Optics' introduction to MTF](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/modulation-transfer-function-mtf-and-mtf-curves/) gives examples of curves plotted against frequency. Check the frequency, direction, and calculation conditions for each chart when comparing them.

**Example 17.1 (One value at different operating points).** “MTF 0.7” measured at the center at 10 lp/mm gives low-frequency modulation transfer there. At the corner with the aperture wide open and the frequency set to 50 lp/mm, it describes fine-detail response under different conditions. If the value comes from a sharpened JPEG, it reflects digital processing as well. To compare lenses, the number must come with frequency, image height, focus position, and processing state.

## 17.2 Estimating MTF by the Slanted-Edge Method

An ISO 12233-style slanted-edge test uses four main steps.

1. Photograph a slightly slanted edge of known contrast with neither side clipped.
2. Use the different subpixel crossings in successive rows to oversample the edge spread function (ESF).
3. Differentiate the ESF to obtain the line spread function (LSF).
4. Fourier transform and normalize the LSF to obtain the one-dimensional MTF.

For a geometric example of the second step, suppose the edge shifts right by $1/8$ of a pixel pitch from one row to the next. The horizontal intersections of eight consecutive rows cover subpixel phases $0,1/8,\ldots,7/8$. If the response is constant along the edge, project the samples by their distances to the fitted edge and combine them into one edge profile. The slant provides denser samples of that profile. Reconstructing an arbitrary two-dimensional image requires the additional conditions in Chapter 8.

Take $x$ perpendicular to the edge and $y$ along it. For a locally shift-invariant two-dimensional PSF $h(x,y)$, integrating along the edge gives the line spread function.

$$
\ell(x)=\int_{-\infty}^{\infty}h(x,y)\,dy.
$$

An ideal edge is constant along $y$, so performing the $y$ integration in the two-dimensional convolution reduces the edge response to a one-dimensional convolution.

$$
\mathrm{ESF}=u*\ell.
$$

In the sense of distributions, $u'=\delta$. Therefore

$$
\frac d{dx}\mathrm{ESF}
=\delta*\ell=\ell=\mathrm{LSF}.                           \tag{17.1}
$$

Taking the one-dimensional Fourier transform gives $\widehat\ell(\nu)=\iint h(x,y)e^{-2\pi i\nu x}\,dx\,dy=H(\nu,0)$, a slice of the two-dimensional OTF in the direction perpendicular to the edge. The LSF thus integrates the PSF along lines parallel to the edge, a different operation from taking a central slice of the PSF. Any finite transition width in the chart itself contributes to the measured response.

Differentiation amplifies noise. Practical algorithms use windowing, fitting, sampling-phase correction, and finite-difference correction. When the camera output has undergone content-adaptive processing, edges of different contrast can yield different curves. The result is better described as the edge spatial frequency response (e-SFR) under those conditions. A global linear optical MTF requires a linear system.

Start with **Book Example · σ = 0.85 px** and step through the fitted line, normal projection, ESF binning, LSF, and MTF. Then choose **Vertical Edge and Empty Bins** and check the empty bins as well as the final curve. Return to the starting conditions, add noise, and compare the estimated-edge and ground-truth-edge results. Selecting a row only changes which projection is shown.

<div data-mb-component="edge">

![Figure 17.2. From ESF to LSF to MTF in the slanted-edge method](figures/numbered/17_slanted_edge_pipeline.svg)

*Figure 17.2. A slanted edge gives different pixel rows different subpixel phases, producing an oversampled one-dimensional ESF. The measured response combines the chart, lens, sensor sampling, and specified RAW decoding. The curves use the same normalized $\sigma=1$ Gaussian model and are related by differentiation and the Fourier transform.*

</div>

The demonstration starts with a synthetic slanted edge of known effective blur. It estimates the edge centroid in each row from the image samples and fits a straight line. The angle, center, and analytical MTF used to generate the image are retained independently for comparison. Step through edge fitting, normal projection of pixel centers, binning for the ESF, differentiation for the LSF, and the discrete Fourier magnitude. The sample count in every bin is shown separately. With a vertical edge, many subpixel bins receive no observations. The interpolated curve then serves only as an illustration, and the demonstration stops reporting MTF50. After adding noise and windowing, compare results for the fitted geometry, the known geometry, and the system that generated the edge.

The first step fits $u=a(v-v_c)+b$ in the original column and row coordinates $(u,v)$. Here $v_c$ is the middle row of the ROI, and $a,b$ are the slope and edge crossing at that row. A pixel's signed perpendicular distance to the line is $d=[u-a(v-v_c)-b]/\sqrt{1+a^2}$. The denominator converts a horizontal offset to a true normal distance in pixels. The fit uses contrast and noise estimated from the left and right plateaus, rowwise difference centroids, and ordinary least squares. The generating geometry is withheld from the fit. If the plateaus lack contrast, too few rows are usable, or the line residual is too large, the measurement stops. Both geometry paths use identical observations and plateau normalization, so they reveal the effect of estimating geometry on the resulting MTF. The RMS row-centroid residual measures the fit residual. Confidence intervals for angle or MTF50 would require a separate analysis.

A reproducible numerical procedure is as follows.

1. Fit the edge to linearized, black-level-corrected monochrome data or to a channel of linear RGB produced by a fixed pipeline. To measure CFA data directly, use only samples of the same filter type and retain their original sensor coordinates. Red and blue samples are spaced $2p$ apart along the rows and columns. Packing them onto a grid of pitch $p$ would give the wrong scale. For unit normal $\boldsymbol n=(\cos\theta,\sin\theta)$, the signed distance from pixel center $\boldsymbol r_i$ to the reference point $\boldsymbol r_0$ on the edge is

   $$
   d_i=(\boldsymbol r_i-\boldsymbol r_0)\cdot\boldsymbol n.               \tag{17.1a}
   $$

2. Sort pixel values by $d_i$ into bins, for example of width $p/4$, and estimate each bin's mean and sample count. Exclude saturation, defective pixels, and visibly uneven lighting, then normalize the dark and bright plateaus to obtain the ESF. Record the bin width, the interpolation used for empty bins, and the edge angle.
3. Compute the central difference $\mathrm{LSF}_j=(E_{j+1}-E_{j-1})/(2h)$, remove the LSF baseline, and apply a specified window. The frequency response ratio of the central difference to the continuous derivative is

   $$
   D_h(\nu)=\frac{\sin(2\pi\nu h)}{2\pi\nu h}.             \tag{17.1b}
   $$

   In the band where $|D_h|$ stays away from zero and noise is manageable, divide by $D_h$ to correct the finite difference. Deconvolving near a zero can amplify noise without bound.
4. Take the discrete Fourier transform of the windowed LSF, normalize by its nonzero DC magnitude, and take the magnitude. With $N_b$ bins of width $h$ in mm, frequency bin $k$ is $\nu_k=k/(N_bh)$ cycles/mm. If $h$ is measured in original pixel pitches, the frequency is in cycles/pixel. Divide by $p$ to convert to lp/mm. Binning at $p/4$ makes a finer estimation grid for the ESF. The sensor's Nyquist frequency stays the same, and aliasing, edge angle, and CFA geometry still limit the interpretable band.

**Example 17.2 (Checking the numerical scale with an analytical ESF).** Suppose the oversampled ESF of a linear system is fitted by

$$
E(x)=\frac12\left[1+\operatorname{erf}
\left(\frac{x}{\sqrt2\sigma}\right)\right].
$$

Its LSF is Gaussian with standard deviation $\sigma$, and its normalized MTF is $\exp(-2\pi^2\sigma^2\nu^2)$. Therefore

$$
\nu_{50}=\frac{\sqrt{\ln2}}{\sqrt2\pi\sigma}.
$$

If $\sigma=0.85$ pixel, then $\nu_{50}=0.2205$ cycles/pixel. At a pixel pitch of 0.004 mm, this is $55.1$ lp/mm. The value describes the MTF50 of the full linear system that produced the ESF. Isolating the lens MTF50 would require known OTFs for the target, pixel aperture, and decoder, together with stable deconvolution.

In-camera sharpening can produce overshoot and undershoot in the ESF, raising the MTF at some frequencies, possibly above $1$. To measure the optical pipeline, use linear RAW, disable or document sharpening and noise reduction, and keep the treatment of CFA demosaicing consistent.

### Measuring the Response Gain from Sharpening

A simple horizontal sharpening kernel makes sharpness, halos, and noise visible at once. For an acquired discrete image $X$, use an integer radius $r\ge1$ and a strength $a\ge0$ and define

$$
Y(x)=(1+a)X(x)-\frac a2[X(x-r)+X(x+r)].                 \tag{17.1c}
$$

Substituting $X(x)=e^{2\pi i\nu x}$ gives the frequency gain $G(\nu)=1+a[1-\cos(2\pi\nu r)]$. The weights sum to one, preserving the mean in uniform regions. Negative weights produce overshoot near edges. If the kernel's input samples have independent noise with common variance $\sigma_n^2$, the output variance is $\sigma_n^2[(1+a)^2+a^2/2]$. For already correlated input noise, use the full covariance in place of a sum of squared weights.

Compare **Keep Original Observation** with **Moderate Sharpening**. Both use the same noise realization. Watch overshoot, the channel error image, and output noise change together. Then change only the sharpening radius and measure the halo width. The **MTF Above 1** preset also reduces the blur. To isolate strength, vary it with the blur held fixed.

<div data-mb-component="sharpening">

![Interactive illustration of image appearance, overshoot, noise, and transfer function after horizontal sharpening of the same observation](figures/experiments/sharpening/fallback.svg)

*Interactive illustration with an effective discrete Gaussian blur of σ = 1.2 px, followed by independent noise. Sharpening radius is 1 px and strength is 0.8. The kernel DTFT and the response computed by differencing a noiseless step are shown together. The images share a fixed white point.*

</div>

Increase sharpening strength on the same noisy observation and compare the edge, texture, and error images. **Effective Blur** names the discrete linear kernel applied before sharpening. Separate curves show the original and sharpened responses. Statistics retain negative and above-white floating-point values, and only the display clips to 0–1. Clipping before calculating MTF makes the processing nonlinear, so a single transfer function can no longer account for every input. In actual photographs, record adaptive processing such as local sharpening, noise reduction, and tone curves to explain why the measured JPEG response can exceed the RAW response.

## 17.3 Focus Error and Variation between Samples

At wide apertures, high-frequency MTF is very sensitive to defocus. Bracket focus at each focal length, aperture, and field position and report both best-focus measurements and measurements at the same focal plane. A single autofocus acquisition can make AF error look like a lens aberration.

Decentering or tilt often appears as asymmetry across the four corners. Opposite corners can have different best-focus positions, and the S/T response can be unusual. First rotate the camera and lens together relative to the chart and see whether the anomaly stays with the chart or rotates with the imaging system. This helps diagnose chart problems. With the lens and body still attached, lens decentering remains confounded with sensor or mount tilt. To identify the cause, cross-test other bodies and lenses, or use an optical bench that permits rotating the test object independently. When measuring several lenses, report the median and spread across samples as well as any individual results.

### Checking the Focus Measurement with a Known Focal Surface

Chapter 6 used this experiment to examine sensor curvature. Here we use the same experiment to check the measurement process. Set a common focus, report the center and four corners, and then scan each point to report the optimum for each direction separately. The two reports answer different questions. Keep a record of which focusing rule was used for each comparison.

Start without noise or tilt and compare flat and curved sensors. Check the known focal surfaces against the peaks found in the scans. Then select **Add Tilt**, **Remount**, and **Add Observation Noise** in sequence. Each adds just one condition. Compare the spread across corners and the peak error. A single mounting cannot establish the variation between individual lenses.

<div data-mb-component="focus-survey">

![Interactive illustration of focal surfaces in two directions, sensor curvature, and focus bracketing at all four corners](figures/experiments/focus-survey/fallback.svg)

*Interactive illustration with the specified Gaussian field model from Chapter 6. Each focus bracket samples at 5 μm intervals, with fixed-seed measurement error added to the MTF readings. The focus positions used to generate the data are reserved for comparison and never enter the search for the observed maximum.*

</div>

With no observation noise, a scan wide enough to cover a single Gaussian peak places the highest grid point within half a step of the true optimum. Measurement noise can move the observed maximum outside that bound. The deterministic error bound no longer applies, and a fit residual alone cannot quantify confidence in the focus location. Keep small positive and negative observed values without first clipping to $[0,1]$, since clipping before computing statistics would introduce bias.

The **Remount** preset changes one tilt term by a specified amount. With only one measurement, corner differences caused by mounting can be mistaken for lens decentering. A physical experiment also has to control chart tilt, camera flange geometry, illumination, and focus repeatability. The synthetic example checks how results are reported. Identifying a defect in a real lens requires the corresponding measurements.

## 17.4 From Lens MTF to System MTF

A 45 MP full-frame sensor with 8256 pixels across has pixel pitch approximately

$$
p=36/8256\approx0.00436\ \mathrm{mm},
$$

and a Nyquist frequency of about $114.7$ lp/mm. Suppose the lens MTF is $0.40$ at this Nyquist frequency, a rectangular pixel with full fill has MTF $0.637$ there, and there is no OLPF. The linear presampling approximation is

$$
\mathrm{MTF}_\mathrm{pre}\approx0.40\times0.637=0.255.
$$

This calculation omits the CFA, demosaicing, aliasing, and sharpening. Lens response at Nyquist can be useful, while energy above Nyquist can fold back as false texture. A higher pixel count sets a higher Nyquist frequency in lp/mm. Denser sampling also reduces aliasing and can record the lens's lower-frequency information more completely.

**Proposition 17.3 (A cascade cannot exceed any of its low-pass stages when all stage gains are at most one).** If all stages have MTF in $[0,1]$ at a given frequency and the product model applies, the system MTF is at most the MTF of any stage.

**Proof.** For any $j$, $\prod_i m_i=m_j\prod_{i\ne j} m_i\le m_j$ because all the other factors are at most $1$. $\square$

Digital deconvolution and sharpening can produce gains above $1$ at some frequencies, with increases in noise, ringing, and model error. Those gains fall outside the proposition's assumption about the stages.

## 17.5 Converting Resolution Measurements between Units

If the sensor-plane MTF50 is $\nu_{50}$ lp/mm and the image height is $h$ mm, convert it to line widths per picture height by

$$
\mathrm{LW/PH}=2\nu_{50}h,                               \tag{17.2}
$$

One line pair contains two line widths, one black and one white. Check the definition in any report using lp/ph or LW/PH, since the factor of two is often confused.

When comparing formats, give both lp/mm in the sensor plane and a measure per picture height. The former describes local spatial frequency and the demands it places on the lens. The latter more closely reflects image detail at the same framing. A lens for a smaller format can have higher lp/mm yet deliver fewer line pairs across the height of the smaller frame.

## 17.6 A Repeatable Lens Testing Protocol

For an indoor test with a flat target, use the following procedure.

1. Use a large enough slanted-edge chart with a known edge transition. Confirm that its response is sufficiently close to one in the band of interest, or account for the chart's finite response.
2. Set the camera parallel to the chart. Use a level and check the distances or focus consistency at the four corners.
3. Use fixed, even, flicker-free illumination, and avoid reflections and shutter vibration.
4. Record RAW at fixed white balance and exposure, leaving every channel unclipped.
5. Bracket focus at each aperture, then determine the best and common focus planes for the center and the four corners.
6. Keep the same RAW decoding settings. Disable content-adaptive sharpening or document the settings.
7. Report MTF50 and several fixed-frequency measurements, along with distortion, vignetting, and lateral chromatic aberration.
8. Repeat mounting, rotation, and capture to estimate repeatability. Measure multiple lens samples when possible.

![Figure 17.3. Sources of error to distinguish in a lens test](figures/numbered/17_test_protocol.svg)

*Figure 17.3. The target, geometry, focus, lens sample, and processing all affect the final curve. Holding other factors fixed while changing one helps locate the source of a difference.*

An infinity landscape test can reveal distant-focus field curvature and atmospheric turbulence and show the response to real textures, though the input MTF is difficult to establish. A nearby flat chart offers quantitative measurements and may represent neither infinity focus nor a three-dimensional scene. The tests complement each other.

### 17.6.1 Repeatability, Sample Variation, and Uncertainty

At each operating point, distinguish at least three levels of variation. These are repeated captures with focus and mounting fixed, refocusing or remounting, and variation between lens samples. A random-effects model is

$$
y_{\ell,a,r}=\mu+\alpha_\ell+\beta_{\ell,a}+\varepsilon_{\ell,a,r},
$$

Here $\alpha_\ell$ is the sample effect of lens $\ell$, $\beta_{\ell,a}$ is the effect of mounting or focus setting $a$ for that lens, and $\varepsilon_{\ell,a,r}$ describes capture-to-capture and estimation noise. Even without fitting a full variance-components model, report the sample standard deviation at each level. Dozens of frames from one mounting still represent just one lens.

Taking the largest measured MTF from a focus bracket introduces selection bias. The expected maximum increases with measurement noise or the number of candidate focus positions. Estimate the peak with a specified curve model, then check stability with an independent remeasurement or repeated focus bracketing. For a confidence interval, document the statistical model and how the interval is constructed. Smoothing alone does not remove selection bias, and results from the common focus plane should be retained. If testing several image heights and frequencies, specify the main metrics before collecting data to avoid presenting only the corner and frequency that happened to give the best result.

### Repeated Captures, Remounting, and Sample Variation

Consider a balanced experiment under the preceding model. Draw $L\ge2$ lens samples, mount each sample independently $A\ge2$ times, and make $R\ge2$ captures per mounting. Assume the random terms in each level are independent and identically distributed, independent across levels, and centered at zero, with variances $\sigma_\alpha^2,\sigma_\beta^2,\sigma_\varepsilon^2$, respectively. Expand the grand mean as

$$
\bar y=\mu+\frac1L\sum_\ell\alpha_\ell
+\frac1{LA}\sum_{\ell,a}\beta_{\ell,a}
+\frac1{LAR}\sum_{\ell,a,r}\varepsilon_{\ell,a,r}.
$$

Independence gives zero covariance between the sums. Weight each variance by the square of its coefficient to obtain

$$
\operatorname{Var}(\bar y)=
\frac{\sigma_\alpha^2}{L}+\frac{\sigma_\beta^2}{LA}
+\frac{\sigma_\varepsilon^2}{LAR}.                         \tag{17.3}
$$

Two observations from the same mounting share $\alpha_\ell$ and $\beta_{\ell,a}$ and have covariance $\sigma_\alpha^2+\sigma_\beta^2$. Observations from different mountings of the same lens share only $\alpha_\ell$ and have covariance $\sigma_\alpha^2$. Increasing $R$ therefore reduces only the final term in Eq. (17.3). The first two terms depend on the number of lenses and mountings. The demonstration uses Gaussian terms at all three levels to check the measurement design. It keeps noisy MTF readings outside $[0,1]$ so that truncation does not change the additive model.

The starting conditions include sample, mounting, and capture variance. Choose **Mostly Capture Noise** and increase captures per mounting. Then choose **Mounting Variation Persists** and repeat the change. Compare uncertainty in the grand mean. The number of focus candidates below belongs to a separate experiment. Switch only between 9, 17, and 33 points and look at the difference between the observed maximum and the independent repeat measurement.

<div data-mb-component="repeatability">

![Interactive illustration of sample, mounting, and repeat-capture variance components and peak selection bias](figures/experiments/repeatability/fallback.svg)

*Interactive illustration with four lens samples, three mountings per lens, and five captures per mounting. The three standard deviations are 0.040, 0.025, and 0.015, respectively. The point plot reveals groups in order, and the statistics always use all the observations. The histogram comes from 256 independent runs of the complete synthetic acquisition.*

</div>

The panel contains two simulations. Sample, mounting, and capture counts change the grouped observations above. **Number of Focus Candidates** switches only the lower focus bracket between grids of 9, 17, and 33 points. To show where a high reading comes from, the lower plot subtracts the generating peak from the observed maximum, the ground-truth value at the selected position, and the independent remeasurement. With zero capture noise, all three grids include the true peak and give the same result.

The estimates from observations use balanced nested analysis of variance (ANOVA). Let $\bar y_{\ell,a}$ be the mean for one mounting, $\bar y_\ell$ the mean for one lens sample, and $\bar y$ the grand sample mean. Define the three mean squares as

$$
\begin{aligned}
M_\varepsilon&=\frac{\sum_{\ell,a,r}(y_{\ell,a,r}-\bar y_{\ell,a})^2}{LA(R-1)},\\
M_\beta&=\frac{R\sum_{\ell,a}(\bar y_{\ell,a}-\bar y_\ell)^2}{L(A-1)},\\
M_\alpha&=\frac{AR\sum_\ell(\bar y_\ell-\bar y)^2}{L-1}.
\end{aligned}                                             \tag{17.4}
$$

Within a mounting, subtracting the mean cancels all terms except the capture errors, so $E[M_\varepsilon]=\sigma_\varepsilon^2$. Conditional on $\alpha_\ell$, the mounting means for one lens are independent with variance $\sigma_\beta^2+\sigma_\varepsilon^2/R$. Multiplying the expectation of the unbiased sample variance by $R$ gives $E[M_\beta]=R\sigma_\beta^2+\sigma_\varepsilon^2$. Lens means are independent and have variance $\sigma_\alpha^2+\sigma_\beta^2/A+\sigma_\varepsilon^2/(AR)$. Scaling the corresponding sample variance by $AR$ gives $E[M_\alpha]=AR\sigma_\alpha^2+R\sigma_\beta^2+\sigma_\varepsilon^2$. Solving the three equations gives the unconstrained method-of-moments estimates.

$$
\widehat\sigma_\varepsilon^2=M_\varepsilon,\qquad
\widehat\sigma_\beta^2=\frac{M_\beta-M_\varepsilon}{R},\qquad
\widehat\sigma_\alpha^2=\frac{M_\alpha-M_\beta}{AR}.           \tag{17.5}
$$

With finite samples, the difference of two mean squares can be negative. Retain the negative estimates for the last two components as raw moment estimates. Physical variances are nonnegative. The [NIST guide to nested ANOVA](https://itl.nist.gov/div898/handbook/ppc/section2/ppc233.htm) describes the model and decomposition of sums of squares. The [NIST guide to variance components](https://itl.nist.gov/div898/handbook/prc/section4/prc44.htm) discusses negative moment estimates and constrained alternatives. This example computes the raw moment estimates only and leaves REML and confidence intervals outside the calculation.

At the defaults $L=4,A=3,R=5$ with standard deviations $0.040,0.025,0.015$, Eq. (17.3) gives the standard deviation of the grand mean of all 60 observations.

$$
\sqrt{\frac{0.040^2}{4}+\frac{0.025^2}{12}+\frac{0.015^2}{60}}
\approx0.02135.
$$

Ignoring the shared lens and mounting effects, then dividing the sum of the three variances by 60 and taking the square root, would underestimate it as $\sqrt{(0.040^2+0.025^2+0.015^2)/60}\approx0.00639$. The panel also gives a grouped standard error $\sqrt{M_\alpha/(LAR)}$ for the current data. It equals the sample standard deviation of the lens means divided by $\sqrt L$, as can be checked by canceling $AR$ in Eq. (17.4). This statistic is estimated from the observed sample. The variance budget above is calculated from known input variances, and constructing a confidence interval takes a further step.

The focus simulation below uses nested grids of 9, 17, or 33 points over $-80\ldots80\ \mu\mathrm m$, all containing the true best focus. Each run selects the greatest value from the noisy scan and remeasures independently at that position. The plot also reports the generating response there and the true peak of the whole curve. Refining the grid retains the same noise at positions already present. The selected maximum therefore cannot decrease, even though the generating peak stays fixed. The independent repeat avoids carrying over the particular noise that initially made the selected reading high.

## 17.7 Imaging Tests beyond MTF

A broader evaluation of a lens also includes at least the following.

- Transmittance and its spectral dependence.
- Vignetting and exit pupil shape.
- Distortion and the effective angle of view after correction.
- Longitudinal and lateral chromatic aberration.
- Ghosting in backlight and veiling glare.
- Focusing speed, repeatability, focus breathing, and close-range image quality.
- The distribution of stabilization success rates.
- Defocused PSF, aperture shape, and mechanical quality.

Copying a flat document calls for uniform response across the field and accurate geometry. Night-sky photography also depends on off-axis point images. Handheld portraits depend on autofocus and stabilization success. Relating test conditions to those tasks shows when a measured performance difference matters in use.

## 17.8 Documenting Tests and Reporting Error

Keep enough information with a result for another reader to reproduce the calculation or interpret the difference.

1. **Measurement subject.** Does the result describe the lens, sensor RAW, camera JPEG, or display?
2. **Controlled variables.** Were angle of view, exposure, depth of field, output size, and processing matched?
3. **Units.** Are electrons, DN, bits, stops, dB, and lp/mm kept distinct?
4. **Statistics.** Does the result describe one pixel or the full image, one sample or a distribution for the model?
5. **Causality.** Does the named design feature imply the claimed performance?
6. **Limits.** How were motion, saturation, aliasing, temperature, and software correction handled?
7. **Reproduction.** Are the data sufficient to repeat the calculation or capture?

A report might state, “At a 2 m object distance and $f/4$, with focus fixed at the central best-focus plane and the same linear development settings, this sample's four corner MTF50 readings had a specified median and a specified standard deviation across repeated focusing.” Include the RAW files, ROI, and processing settings so a subsequent measurement can distinguish a change in the sample from a change in conditions.

### Running Example of an Imaging System Test Report

We can now bring together the results for the [model camera from the preface](00_preface_scope_and_measurement.md). This sample report uses a synthetic model. All values come from the preceding calculations, with neither hardware measurements nor a slanted-edge estimate.

> Use a narrow band at 550 nm, image-plane exposure $10^{-4}\ \mathrm{J/m^2}$, fully filled 4 μm monochrome pixels, and QE 0.70. The mean per pixel is about 4430.02 incident photons and 3101.02 signal electrons. With zero dark current and PRNU, and read noise of 4 e⁻ RMS, the temporal SNR before quantization is about 55.54. A mean-signal calculation with full well 32,000 e⁻, unity gain, zero black level, and a 14-bit white point of 16,383 gives 1588 DN. Post-decode monitoring gain can clip the preview. Report this separately from record clipping caused by gain before the ADC.
>
> For spatial response, use distant focus and an aberration-free circular pupil in air at $f/8$, with no motion or OLPF. The local linear presampling MTF is about 0.7448 at 40 lp/mm and 0.2144 at 125 lp/mm. The latter is also the Nyquist frequency for this pixel pitch. The result includes diffraction and integration over the pixel area. CFA sampling, demosaicing, aliasing, and sharpening are outside this model. The SNR comes from repeated exposures of a uniform region and the MTF from the small-signal spatial response. Together they describe the system, with neither value sufficient to predict the visibility of every texture.

For a measurement report, replace the synthetic inputs with capture records and document RAW processing, frequency direction, image height, focus position, and repeated-mounting results. Each calculation can then be traced to its observations.

## Exercises

<div data-mb-exercise="ex-17-1">

**Exercise 17.1.** A 36 mm-wide image is 6000 pixels across. Find the Nyquist frequency in lp/mm. At that frequency, a lens has MTF 0.3 and the pixel aperture has MTF 0.637. Use the product model to find the presampling system MTF.

</div>

<div data-mb-exercise="ex-17-2">

**Exercise 17.2.** A measured MTF50 is 45 lp/mm, and the picture height is 24 mm. Convert to lp/ph and to LW/PH and explain the factor of two.

</div>

<div data-mb-exercise="ex-17-3">

**Exercise 17.3.** A review shows a single slanted-edge MTF curve measured at the center of an in-camera sharpened JPEG and claims that the lens “resolves 100 MP.” List at least five missing conditions.

</div>

<div data-mb-exercise="ex-17-4">

**Exercise 17.4.** A linear slanted edge has a Gaussian LSF with standard deviation $0.70$ pixel, and the pixel pitch is $3.76\ \mu\mathrm m$. Use Example 17.2 to calculate MTF50 in cycles/pixel and lp/mm. Explain why this value characterizes the system as a whole.

</div>

<div data-mb-exercise="ex-17-5">

**Exercise 17.5.** Write a test record for the running example, with values, units, and conditions. Give at least the mean electron count, prequantization SNR, unity-gain code in the mean-signal calculation, presampling MTF at 40 lp/mm, and the output modulation for input modulation 0.20. Predict what happens when actual exposure is halved and the decoded linear signal is simply doubled. The preview mean can approach the original, but what happens to SNR? Finally, identify the observations and processing records needed to report the result as a measurement of a particular lens.

</div>

<div data-mb-exercise="ex-17-6">

**Exercise 17.6.** Use the three-tap sharpening kernel with a = 0.8, r = 1 px, and independent input noise with an RMS of 0.015. Calculate the gain at 0.25 cycles/pixel and the output noise RMS. Explain why the linear model's MTF and noise should still be checked against unclipped values when the displayed image is clipped.

</div>
