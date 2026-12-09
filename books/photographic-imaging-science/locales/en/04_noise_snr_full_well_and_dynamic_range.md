# Chapter 4. Noise, SNR, Full Well, and Dynamic Range

Point a camera at a uniform gray surface and take a series of RAW photographs. The
value of any given pixel fluctuates from frame to frame. Some pixels also read
consistently brighter or darker than their neighbors. The first effect is temporal noise.
The second includes fixed spatial differences. A longer exposure raises the mean signal
and can also make individual fluctuations larger while reducing them as a fraction of
the signal. Calculating the means and variances separately helps explain the behavior
of shadows, midtones, and long exposures.

## 4.1 A Temporal Noise Model for One Pixel

For one exposure, let the signal electron count be
$S\sim\operatorname{Poisson}(\mu_s)$, the dark electron count be
$D\sim\operatorname{Poisson}(\mu_d)$, and the read noise $R$ have mean zero and variance
$\sigma_r^2$. Assume the three are independent. After black-level subtraction and
conversion to electrons, the signal estimate is

$$
X=S+D-\mu_d+R.
$$

Its mean and variance are

$$
\mathbb E[X]=\mu_s,\qquad
\operatorname{Var}(X)=\mu_s+\mu_d+\sigma_r^2.              \tag{4.1}
$$

**Definition 4.1 (Single-pixel temporal SNR).** In this model, for $\mu_s>0$ define

$$
\mathrm{SNR}(\mu_s)
=\frac{\mu_s}{\sqrt{\mu_s+\mu_d+\sigma_r^2}}.             \tag{4.2}
$$

To express the ratio in decibels, use $20\log_{10}\mathrm{SNR}$. Equation (4.2) describes
temporal fluctuations for the same pixel over repeated exposures. For comparisons
across the population of pixels in a uniform flat field, add a separate term for spatial
nonuniformity, including PRNU.

After selecting **Reset parameters**, each panel shows one 1 s frame, and the two images
have the same mean gray level. Change only the number of independent frames averaged to
4 and watch the SNR double. Reset the parameters again and lengthen the exposure to
4 s. Compare the electron count per frame and the SNR. The demonstration normalizes
display brightness by the expected signal, so equally bright images can represent
different numbers of electrons.

<div data-mb-component="noise">

![Figure 4.1 The noise budget across signal levels](figures/numbered/04_noise_budget.svg)

*Figure 4.1. Read noise dominates at low signal. Shot noise grows with the square root
of the signal, and the spatial standard deviation due to PRNU grows approximately
in proportion to the signal. The three curves use the stated parameters. Their
intersections move when the read noise or PRNU changes.*

</div>

**Proposition 4.2 (Two limiting regimes).** When $\mu_s\ll\mu_d+\sigma_r^2$,
$\mathrm{SNR}\approx\mu_s/\sqrt{\mu_d+\sigma_r^2}$. When
$\mu_s\gg\mu_d+\sigma_r^2$, $\mathrm{SNR}\approx\sqrt{\mu_s}$.

**Proof.** In each limit, drop the asymptotically smaller contribution to the denominator
of Equation (4.2). $\square$

In the first regime, suppose the background variance stays fixed. For example, brighten
the illumination while read noise dominates. The noise remains nearly constant as the
signal rises, so the SNR is approximately proportional to signal. A longer exposure also
adds dark electrons. If dark current dominates, its shot noise grows with the square
root of time, giving an exposure-dependent noise floor. In the second regime, the signal
and its own Poisson standard deviation grow together, and SNR grows with the square
root of the signal.

### Worked Example. SNR Including Read Noise

For the [same exposure](00_preface_scope_and_measurement.md), take $\mu_s=3101.02$ e⁻,
$\mu_d=0$, and $\sigma_r=4$ e⁻. Equations (4.1) and (4.2) give

$$
\sigma_X=\sqrt{3101.02+16}\approx55.83\ e^-,\qquad
\mathrm{SNR}\approx3101.02/55.83\approx55.54.
$$

This compares temporal fluctuations for repeated exposures of one pixel and initially
neglects quantization. Including the high-resolution quantization approximation from
Chapter 3 gives an SNR of about 55.541, a small change. Halving the actual exposure
brings the mean electron count to 1,550.51 and the SNR to about 39.17. Brightening the
display by one stop then multiplies the signal and noise equally, leaving the ratio at
39.17.

## 4.2 Dark Current, Temperature, and Long Exposures

Dark current is a flow of electrons generated in the absence of light by processes
including thermal excitation. If the mean dark current rate is $i_d\ [e^-\mathrm{/s}]$
and the exposure time is $t$, then

$$
\mu_d=i_d t,\qquad \sigma_d=\sqrt{i_d t}.                \tag{4.3}
$$

Subtracting an average dark frame can remove the mean offset and some fixed-pattern
structure. Poisson fluctuations from dark current in the current exposure remain.
Raising the sensor temperature typically increases $i_d$ substantially. How many
degrees it takes to double the rate depends on the device.

Equation (4.1) subtracts the known mean dark signal. In practice, a calibration value
averaged from $M$ independent dark frames has noise of its own. If the dark and target
frames have the same temperature, exposure time, and readout mode, the mean of the
independent dark frames has variance $(\mu_d+\sigma_r^2)/M$. Treat both the target
exposure and the acquisition of the calibration darks as random. The total error
variance for the corrected signal relative to the true signal mean is then

$$
\operatorname{Var}(X_\mathrm{cal})
=\mu_s+\mu_d+\sigma_r^2+\frac{\mu_d+\sigma_r^2}{M}.        \tag{4.3a}
$$

The variances add because the variables are independent. Subtracting a single dark
frame of equal duration introduces a second dose of dark noise and read noise.
Averaging many dark frames reduces this calibration cost. Subtraction can still remove
a hot pixel's mean offset and stable patterns, so evaluate a long-exposure dark
correction by considering both the reduction in fixed error and the increase in
random noise.

Reusing the same averaged dark frame shares its calibration error across images.
Let $\epsilon_d$ be that dark frame's error at the pixel under study. Every corrected
target frame contains $-\epsilon_d$. Conditional on a fixed master dark, the error
is a fixed offset and the fluctuations between target frames are unchanged. If the
experiment also repeats acquisition of the dark frames, the total errors of two
different target frames have covariance $(\mu_d+\sigma_r^2)/M$. For an average of
$L$ independent target exposures, the error variance is therefore

$$
\operatorname{Var}(\bar X_\mathrm{cal})
=\frac{\mu_s+\mu_d+\sigma_r^2}{L}
+\frac{\mu_d+\sigma_r^2}{M}.                             \tag{4.3b}
$$

This is the variance of the averaged target image minus the shared master dark.
Only the first term falls as the number of target images increases. Subtracting
pairs of target frames cancels the shared dark-frame error, while averaging more
target frames can leave a calibration residual.

The **Correlated noise and dark frames** tab of the flat-field demonstration lets you
keep the target frames fixed and vary the number of calibration frames, or keep the
dark frames fixed and recapture the targets. The error map for the first trial and
the variance over many independent trials show two aspects of the same experiment.
With one fixed master dark, the targets share a residual pattern. Recapturing the dark
frames turns that error into a random contribution across trials. The ideal reference
uses the known mean dark image from the simulation. In a real experiment, the
corresponding mean must be estimated from data.

**Example 4.3 (Short and long exposures).** Suppose the read noise is $\sigma_r=2\ e^-$,
the dark current rate is $0.1\ e^-\mathrm{/s}$, and the signal rate is
$20\ e^-\mathrm{/s}$.

For a $1$ s exposure, $\mu_s=20$ and $\mu_d=0.1$.

$$
\mathrm{SNR}=\frac{20}{\sqrt{20+0.1+4}}\approx4.07.
$$

For a $100$ s exposure, $\mu_s=2000$ and $\mu_d=10$.

$$
\mathrm{SNR}=\frac{2000}{\sqrt{2000+10+4}}\approx44.6.
$$

Increasing the exposure time a hundredfold improves the SNR by roughly a factor
of ten, putting the long exposure in the shot-noise-dominated regime. Dark current
increases too, but signal shot noise still dominates in this example.

### Hot Pixels and Master Darks in a Sequence of Exposures

A hot pixel has a higher dark electron generation rate. Subtracting a matching
master dark can remove the bright spot on average, while the current exposure
retains its dark current shot noise. The following demonstration uses a fixed 64 × 40
pixel map of electron rates. It generates the electron count in each pixel from a
Poisson distribution and adds independent read noise. The marked hot pixel has a dark
current rate 80 times that of an ordinary pixel. Exposure time changes the mean
signal and dark charge, and each readout still adds its own read noise.

Initially, the demonstration averages 8 target frames and 16 dark frames, with the
probe on the hot pixel. Select **One dark frame** and then **Average more target
frames**. The residual approaches a fixed offset. Keep the target frame count fixed
and select **Average 64 dark frames** to compare the floor again. Selecting an ordinary
pixel moves the probe. Select **Recapture the full sequence** to draw a new random
realization.

<div data-mb-component="dark-sequence">

![Interactive comparison of hot pixels, independent target exposures, a finite master dark, and a known dark mean](figures/experiments/dark-sequence/fallback.svg)

*Interactive diagram. Each frame is a 10 s exposure. Ordinary pixels have 0.1 e⁻/s of
dark current, and read noise is 3 e⁻ rms. There are 8 target frames and 16 frames in the
master dark. The images share a white level and are displayed in e⁻/s. The blue-orange
error map uses a fixed scale for positive and negative values.*

</div>

When you add target frames, the demonstration uses a longer prefix of the same
target sequence and keeps the master dark fixed. Subtracting the reference result
obtained with the known mean dark image gives exactly the negative of the master
dark's error. That error remains in every target average. Adding dark frames
uses a longer prefix of the dark sequence and changes the calibration. Moving
either slider reuses the samples already present in that sequence.

The images display rates in electrons per second, whereas Equation (4.3b) uses
electron counts per frame. To express the variance in rate units, divide by $t^2$.
With a fixed master dark, the blue-orange map shows a particular realized error.
Repeatedly acquiring the full set of dark frames gives this error the calibration
variance in the equation. Compare an ordinary pixel with the hot pixel to see the
benefit of a longer exposure for the signal and the cost in dark noise.
Temperature mismatch, dark current drift, and random telegraph noise require
separate measurements.

## 4.3 Spatial Noise and PRNU

In a uniform flat field, let pixel $i$ have response $(1+\delta_i)\mu_s$, with
$\mathbb E[\delta_i]=0$ and $\operatorname{Var}(\delta_i)=\sigma_\mathrm{PRNU}^2$.
The variance across the pixel population is approximately

$$
\sigma_\mathrm{total}^2
=\mu_s+\mu_d+\sigma_r^2
+\sigma_\mathrm{PRNU}^2\mu_s^2.                           \tag{4.4}
$$

The last term grows with the square of the signal and can dominate at high exposure.
Flat-field correction can estimate and remove stable response differences. Calibration
noise, temperature drift, lens vignetting, and nonlinearity limit its accuracy.

In Equation (4.4), the response differences affect the rate of photoelectron
collection. Conditional on each pixel's response, its signal electron count is
Poisson with mean $(1+\delta_i)\mu_s$. Averaging each pixel's temporal variance over
the pixel population gives $\mu_s$. The spatial variance of the pixel means is
$\operatorname{Var}[(1+\delta_i)\mu_s]=\sigma_\mathrm{PRNU}^2\mu_s^2$. Their sum accounts
for shot noise and fixed response variation. If the variation instead comes from pixel
conversion gains, include the corresponding gain in each local variance calculation.

The pixel standard deviation in a single uniform image therefore combines read noise,
shot noise, and fixed pattern. Subtract pairs of flat fields to eliminate stable
spatial structure.

Dark signal nonuniformity (DSNU) is the spatial standard deviation of the mean
dark output of each pixel under light shielding, at fixed temperature and exposure
time. Photo response nonuniformity (PRNU) is usually reported as the relative
spatial standard deviation of the flat-field response. For both, average multiple
frames to suppress temporal noise. Average $M$ calibration frames to obtain a mean
$\bar Y_i$ at each pixel. The measured spatial variance includes the true fixed
variation and residual temporal variance of about $\sigma_t^2/M$. Reporting DSNU
or PRNU from one frame systematically overestimates the fixed pattern.

## 4.4 The Photon Transfer Curve

Suppose the digital output after subtraction of the mean dark signal under matching
conditions is

$$
Y=gS+R_Y,\qquad [g]=\mathrm{DN}/e^-.
$$

$R_Y$ has mean zero and includes read noise, quantization, and dark current
fluctuations left after subtracting the mean.

If the response is linear, the added noise is independent of the signal, and
its variance is constant over the measurement interval, then

$$
\mathbb E[Y]=g\mu_s,\qquad
\operatorname{Var}(Y)=g^2\mu_s+\sigma_{R_Y}^2
=g\mathbb E[Y]+\sigma_{R_Y}^2.                            \tag{4.5}
$$

The variance plotted against the mean has slope $g$ in the linear region.
The photon transfer method uses this slope to estimate system gain.

On the **Gain fit** tab, compare **Uniform pixels** with **Fixed response variation**.
Subtracting the two frames should cancel stable PRNU, while single-frame spatial
variance rises. Then select **Illumination drift**, which adds a difference in
illumination between the frames at the same PRNU. Observe how the difference-based
estimate begins to depart from the true gain.

On the **Correlated noise and dark frames** tab, compare **Independent noise only**
with **Correlated row and column noise**, and inspect the variance of the region of
interest (ROI) means. Then select **Reuse one dark frame**, followed by **Add more
dark frames**. The first step holds a larger number of target frames fixed. The next
step increases only the number of calibration frames, addressing a different term in
the variance.

<div data-mb-component="flatfield">

![Figure 4.2 Mean–variance relationship of the photon transfer curve](figures/numbered/04_photon_transfer_curve.svg)

*Figure 4.2. Estimate $g$ from the linear region after black-level subtraction and
outside the quantization-dominated region at the bottom and the nonlinear region
at the top. The intercept is the dark output variance in DN$^2$, including dark
noise and quantization under the current conditions. Near saturation, clipping
compresses the distribution and reduces the measured variance.*

</div>

**Proposition 4.4 (Difference of a flat-field pair).** Take two independent flat-field
frames at the same exposure, $Y_1=F+N_1$ and $Y_2=F+N_2$. Let the fixed pattern $F$
be the same in both and each random noise term have variance $\sigma^2$. Then

$$
\frac12\operatorname{Var}(Y_1-Y_2)=\sigma^2.
$$

**Proof.** Subtraction cancels $F$. By independence,
$\operatorname{Var}(N_1-N_2)=\sigma^2+\sigma^2=2\sigma^2$. Divide by $2$. $\square$

For example, pixels in an ROI can have different fixed offsets. If illumination is
the same in both frames, the difference cancels those offsets. If the lamp changes
brightness between frames, the difference retains structure tied to the pixel
responses. Spatial correlation in row or column noise also reduces the effective
number of independent samples below the number of pixels. Keep the residual maps
along with the fitted slope. The procedure below uses only the linear mean–variance
model from [EMVA 1288 Release 4.0 Linear](https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf).

Here $\langle\cdot\rangle_R$ denotes the spatial mean in a fixed ROI and
$\operatorname{Var}_R$ the sample variance in that ROI. To measure a photon
transfer curve (PTC), follow these steps.

1. Hold temperature, readout mode, bit depth, gain, black-level processing, and
   illumination spectrum fixed. Disable noise reduction that varies between frames
   and turn off autoexposure.
2. Prefer a fixed exposure time and vary the irradiance from a uniform source.
   At each signal level $k$, capture at least one independent flat-field pair
   $F_{k,1},F_{k,2}$ and obtain dark frames under matching conditions. Illumination
   must stay stable between the two frames. A gradual spatial gradient can cancel
   in the difference and still contaminate measurements of PRNU. For color RAW,
   select one color filter array (CFA) channel at a time so the R, G, and B responses
   are kept separate from spatial noise.
3. Use the dark-frame mean $b_k$ to correct the mean signal.

   $$
   m_k=\left\langle\frac{F_{k,1}+F_{k,2}}2\right\rangle_R-b_k,             \tag{4.5a}
   $$

   Then estimate the single-frame temporal variance from the pairwise difference.

   $$
   v_k=\frac12\operatorname{Var}_R(F_{k,1}-F_{k,2}).                       \tag{4.5b}
   $$

4. Fit $v_k=a m_k+c$ over the linear, unsaturated range where quantization does
   not dominate. If $m,v$ are in DN and DN$^2$, respectively, then
   $g=a\ [\mathrm{DN}/e^-]$. A fixed exposure time keeps the dark current
   variance constant. The intercept $c$ includes read noise, dark current shot
   noise, and quantization. If dark current is negligible, $\sqrt c/g$ gives the
   input-referred read noise including quantization. To estimate analog read
   noise alone, also subtract the quantization variance where that model is valid.
   Treat a negative intercept as evidence to check the fit range, correlations,
   or model before taking a square root.
5. Convert to electrons using $m_k/g$. Find the signal at which the mean departs
   from the extrapolated low-exposure response by a preset threshold, such as
   $1\%$, and report it as the linear full-well capacity. Report the digital
   clipping white level separately.
6. Change the ROI, repeat the acquisition, and keep the residual maps. Include
   the slope confidence interval, illumination and temperature drift, spatial
   correlation, and the rules for excluding defective pixels in the uncertainty
   statement.

If you increase exposure time to change the signal level, dark current accumulates
too. Subtracting a mean dark frame leaves the dark current shot noise, which
can enter the fitted slope and bias the gain. At each exposure time, take a
matched dark pair $D_{k,1},D_{k,2}$ and form

$$
v_{d,k}=\tfrac12\operatorname{Var}_R(D_{k,1}-D_{k,2}),\qquad
v_k-v_{d,k}\approx g m_k.                                \tag{4.5c}
$$

Estimate the light and dark variances separately and subtract them to remove
the equal contributions from dark noise and read noise under matching
conditions. Subtracting the images before computing the variance would instead
add the dark frame's noise. Estimate the statistical uncertainty in the
variance difference from repeat measurements. Estimate read noise separately using
short-exposure dark frames or the zero-exposure intercept of a fit to dark
variance as a function of exposure time.

For example, with negligible dark current, a fit of $v=0.20m+4.0$ gives a system
gain of $0.20\ \mathrm{DN}/e^-$ and a read noise of about $\sqrt4/0.20=10\ e^-$.
A mean signal of 1,000 DN corresponds to $1000/0.20=5000$ electrons. Multiplying
the shot noise variance of 5,000 by the square of the gain gives
$5000\times0.20^2=200$ DN$^2$. Adding the intercept of 4 gives a single-frame
variance of 204 DN$^2$. The mean scales with the gain and the variance with
the gain squared. Their ratio leaves one factor of $g$, which is why the PTC
slope has units of DN/e⁻.

The demonstration simulates multiple flat-field pairs per signal level, computes
single-frame spatial variances and pairwise-difference variances, and fits gain to
the observations in the linear range. The gain and noise used to generate the
images serve only as references. Changing the selected level or fit range reuses
the same images. Resampling preserves the fixed response pattern and redraws the
counts and read noise. Begin by adding PRNU and watch the single-frame spatial
variance depart from a straight line. Then give the two frames different
illumination, or include the saturation region in the fit.

We can calculate the fixed term from illumination drift directly. Let the two
illumination levels relative to their mean be $1-\epsilon/2$ and $1+\epsilon/2$,
and retain pixel response $1+\delta_i$. In the unsaturated model, with a mean
signal $\mu_s$ across the two frames, subtracting the ROI mean from their
difference leaves $-g\mu_s\epsilon(\delta_i-\bar\delta_R)$, where $\bar\delta_R$
is the mean response error in the ROI. By the variance scaling law, this contributes
$\tfrac12(g\mu_s\epsilon)^2\operatorname{Var}_R(\delta)$ to the paired variance
estimate, in DN$^2$. The demonstration normalizes the response errors within the
ROI to a sample variance of $\sigma_\mathrm{PRNU}^2$, making this contribution
$\tfrac12(g\mu_s\epsilon\sigma_\mathrm{PRNU})^2$. Removing the overall mean
difference between frames still leaves a spatial term in the presence of illumination
drift.

To estimate PRNU, average many flat fields, remove the illumination gradient and
dark signal, and subtract the residual temporal variance from the remaining spatial
variance. Divide the standard deviation corresponding to the corrected variance by
the mean signal to obtain the relative PRNU. The result is sensitive to the detrending
model, so report the residual maps before and after correction along with the percentage.

### Variation in Gain Estimates Across Repeated Acquisitions

One PTC fit gives one estimate of gain. A finite ROI and a finite number of
flat-field pairs make that estimate vary from one acquisition to another. Hold the
true gain at $g=0.2\ \mathrm{DN}/e^-$, read noise at $10\ e^-$, and full well at
$12\,000\ e^-$, and repeat the entire PTC acquisition $K=24$ times. Each acquisition
has 16 signal levels, with two pairs of 16 × 16 pixel flat fields per level by
default. Compute the means and variances from the observations as before. All
24 acquisitions share the fixed response pattern. Photon counts and read noise
are drawn anew each time. The spread is therefore conditional on this ROI. Changing
devices or moving to another ROI would also change the fixed pattern.

Let $\widehat g_k$ be the slope of the $k$th valid fit. Display the mean and the
sample standard deviation.

$$
\overline g=\frac1K\sum_{k=1}^{K}\widehat g_k,\qquad
s_g=\sqrt{\frac1{K-1}\sum_{k=1}^{K}(\widehat g_k-\overline g)^2}.
$$

Both have units of $\mathrm{DN}/e^-$. $s_g$ measures how parameter estimates vary
across acquisitions. Temporal noise in a single frame and the confidence interval of
a single fit measure different quantities. If some fits fail, report the valid
count and use it in the formulas. Estimate read noise from the dark-frame difference
variance and fitted gain in the same acquisition, after approximately subtracting
$1/12\ \mathrm{DN}^2$ of quantization variance. Report a read noise value only when
the conditions support that estimate. Ground truth is plotted for reference. The
fit uses only the observed moments and known white level.

The initial view shows the spread of slopes from 24 acquisitions. Increase only
the ROI, then increase the number of flat-field pairs per level and compare how
the spread changes. **Larger ROI and more flat fields** combines the two. **Stable
PRNU** and **PRNU with illumination drift** have the same PRNU. The two presets
for the saturation region both use a fit limit of 105%.

<div data-mb-component="ptc-repeat">

![Interactive diagram of gain and read noise estimates and ground truth for 24 independent PTC acquisitions](figures/experiments/ptc-repeat/fallback.svg)

*Interactive diagram. The same observations are fitted using pairwise differences
and single-frame spatial variances. By default, the 24 gain estimates from differences
have a mean of about 0.20166 DN/e⁻ and a sample standard deviation of about
0.01008 DN/e⁻. The read noise estimate is 9.987 ± 0.685 e⁻. Playback reveals one
estimate at a time on the same axes used for the full set of 24.*

</div>

Increase the ROI and the number of pairs per level and compare the spread across a
few random batches. A particular finite batch can show a larger spread by chance.
Next add stable PRNU. The spatial variance fit shifts away from the true gain,
while subtracting pairs still cancels the fixed term. Then introduce illumination
differences between frames, or include saturation in the fit, and check the
predicted systematic biases. Repeating the acquisition makes the mean estimate more
precise, while the slope biases from drift and saturation persist.

Changing the upper fit limit or the selected acquisition keeps the observations
fixed. Changing the ROI generates new acquisitions with the selected dimensions.
The demonstration uses ordinary least squares. The estimated means on the
horizontal axis have errors of their own, so the slope can be biased. For actual
measurements, record the stability of the source, temperature, and readout mode,
and use the observed correlations to estimate uncertainty.

## 4.5 Choosing the Lower Limit of Dynamic Range

One common engineering definition uses the linear full-well capacity
$Q_\mathrm{FW}$ as the upper limit and the single-read rms noise $\sigma_r$ as the
lower limit. For $Q_\mathrm{FW}>0$ and $\sigma_r>0$, it gives

$$
\mathrm{DR}_{\mathrm{stop}}
=\log_2\frac{Q_\mathrm{FW}}{\sigma_r},
\qquad
\mathrm{DR}_{\mathrm{dB}}
=20\log_{10}\frac{Q_\mathrm{FW}}{\sigma_r}.               \tag{4.6}
$$

![Figure 4.3 The upper limit of dynamic range and several criteria for the lower limit](figures/numbered/04_dynamic_range.svg)

*Figure 4.3. The upper limit can be set by linear full well, a specified
point of nonlinearity, or digital clipping. The lower limit can be one rms read
noise level, a specified SNR, or a threshold of visual usability. Comparing
dynamic range in stops requires specifying both endpoints.*

One stop is about $6.0206$ dB.

**Example 4.5.** With $Q_\mathrm{FW}=50\,000\ e^-$ and $\sigma_r=2.5\ e^-$,

$$
\mathrm{DR}=\log_2(20\,000)\approx14.29\ \text{stops}
$$

or $86.0$ dB. If the lowest usable signal must reach $\mathrm{SNR}=2$ and dark
current is negligible, then

$$
\frac\mu{\sqrt{\mu+\sigma_r^2}}=2
$$

gives $\mu^2-4\mu-4\sigma_r^2=0$. Its positive root is

$$
\mu_{\min}=2+2\sqrt{1+\sigma_r^2}\approx7.39\ e^-.
$$

The usable dynamic range is then $\log_2(50\,000/7.39)\approx12.72$ stops. The
choice of lower limit changes the reported value by more than a stop and a half
for the same sensor. More generally, to require an SNR of at least $k>0$, let
$b=\mu_d+\sigma_r^2$. Solving $\mu^2=k^2(\mu+b)$ gives

$$
\mu_{\min}(k)=\frac{k^2+\sqrt{k^4+4k^2b}}2.                \tag{4.6a}
$$

Even the signal for an SNR of one includes its own shot noise, so its value can
differ from the rms read noise. Equation (4.6) expresses the usual capacity-to-noise
ratio. Equation (4.6a) gives the minimum signal for a specified SNR. State which
criterion is used. If the ADC can clip before full well, take the smaller of
full-well capacity and the electron count at digital clipping as the upper limit.

### Calibration Drift and the Error Floor in Frame Averaging

Let a master dark be the average of $M$ independent dark frames of variance $v_c$
per frame. The science frames have variance $v_s$ per frame. Average $N$ science
frames and use the same master dark for all of them. If the mean has changed by $\delta$ between calibration
and imaging, the error is $e=\delta+\bar\epsilon_s-\bar\epsilon_c$.
Across repeated trials that each acquire the calibration and science frames anew,
independence gives

$$
\mathbb E[e]=\delta,\qquad
\operatorname{Var}(e)=\frac{v_s}{N}+\frac{v_c}{M},\qquad
\mathbb E[e^2]=\delta^2+\frac{v_s}{N}+\frac{v_c}{M}.
$$

Root mean square error (RMSE) is $\sqrt{\mathbb E[e^2]}$ and includes both fixed bias
and random fluctuations. The last equality follows from
$\mathbb E[e^2]=\operatorname{Var}(e)+(\mathbb E[e])^2$. Increasing $N$ reduces
only $v_s/N$. The master-dark error and drift persist as more science frames are
averaged. If a particular master dark is held fixed, its realized error goes into
the conditional bias. The variance across independent master-dark acquisitions
describes variation between calibrations.

Select **Matched calibration**, then **Drift of 3 e⁻ after calibration**, then
**Average more frames after drift**. These steps first add drift and then increase
the target frame count. Compare the bias, random standard deviation, and total
RMSE. Finally, raise only the SNR requirement. Watch the minimum signal change
while the calibration observations above stay the same.

<div data-mb-component="calibration-drift">

![Interactive diagram of master-dark reuse, offset drift, and an SNR criterion for the lower limit](figures/experiments/calibration-drift/fallback.svg)

*Interactive diagram. There are 16 dark frames and 8 target frames with no incident
light signal. Read noise is 3 e⁻, mean dark charge is 4 e⁻, and the offset drifts by a
further 3 e⁻. The error budget is checked against 8,192 independent full simulated
acquisitions. Bias and random standard deviation are listed separately.*

</div>

The calibration residual demonstration fixes the light signal at zero and adds
only dark current and read noise. If the target has a light signal, include its
shot noise in $v_s$. The **Signal at the SNR threshold** readout uses the target SNR $k$ and background
term $b$ from Equation (4.6a). For $b=0$, the minimum signal reduces to
$\mu_{\min}=k^2$. Here the background term is a noise variance, and drift $\delta$
enters the budget as a bias. If the lower limit exceeds the specified upper limit,
there is no usable interval under that criterion. In an actual sensor, temperature
drift may also alter dark current, defective pixels, and spatial response. Those
effects belong in their respective models in addition to any shift in the mean.

## 4.6 SNR Across Pixels and After Downsampling

Suppose $n$ pixels see the same uniform signal, each with mean $\mu$ and independent
noise of variance $\sigma^2$. Summing gives signal $n\mu$ and noise $\sqrt n\sigma$,
so the SNR improves by a factor of $\sqrt n$. Averaging gives the same improvement.
The signal remains $\mu$ and the noise becomes $\sigma/\sqrt n$.

If the covariance between any two pixels is $\rho\sigma^2$, the variance of the
mean is as follows, for $n\ge2$ with a feasible common correlation coefficient
$-1/(n-1)\le\rho\le1$.

$$
\operatorname{Var}(\bar X)
=\frac{\sigma^2}{n}[1+(n-1)\rho].                         \tag{4.7}
$$

When $\rho>0$, the improvement from adding pixels is limited. Fixed patterns,
row or column banding, demosaicing, and noise reduction can all introduce spatial
correlation. The $\sqrt n$ improvement requires independent noise of equal
variance. When correlations are present, use the covariance sum to compute the
benefit of downsampling.

A more specific model separates row and column noise from independent pixel noise.
Let the side of a square ROI be $h$ pixels, so the total number of pixels is $h^2$.
For frame $t$, row $r$, and column $c$, write
$N_{t,rc}=P_{t,rc}+A_{t,r}+B_{t,c}$. All three components have zero mean and
are mutually independent. Within each component, the terms are independent across
their respective indices and across frames, with variances $v_p,v_r,v_c$.
Pixels in the same row share $A_{t,r}$, and pixels in the same column share
$B_{t,c}$. Expanding the ROI mean gives

$$
V_{\rm ROI}=\frac{v_p}{h^2}+\frac{v_r}{h}+\frac{v_c}{h},
\qquad V_{\rm pixel}=v_p+v_r+v_c.                       \tag{4.7a}
$$

Both variances are in $(e^-)^2$. The first term averages $h^2$ independent quantities,
while each of the other two averages only $h$ independent offsets. Here the row and
column patterns arise anew in each frame. A fixed pattern would persist across frames.
If the variances of the corresponding ROI means in target and dark frames are
$V_T,V_D$, Equation (4.3b) becomes $V_T/L+V_D/M$. For two corrected target frames
using the same averaged dark, the covariance across independent full acquisitions is
$V_D/M$. Subtracting the target frames cancels the shared dark, which makes this
calibration error invisible to the PTC difference.

Under the model, flat-field pairs also allow estimation of the components. Let
$q_{rc}=(F_{1,rc}-F_{2,rc})/\sqrt2$. Write the row, column, and overall ROI means as
$\bar q_{r\cdot},\bar q_{\cdot c},\bar q$. The independent pixel variance and the
row and column components are estimated by

$$
\widehat v_p=\frac{\sum_{r,c}(q_{rc}-\bar q_{r\cdot}-\bar q_{\cdot c}+\bar q)^2}
{(h-1)^2},\qquad
\widehat v_r=s^2(\bar q_{r\cdot})-\frac{\widehat v_p}{h},\quad
\widehat v_c=s^2(\bar q_{\cdot c})-\frac{\widehat v_p}{h}.             \tag{4.7b}
$$

Here $s^2$ uses denominator $h-1$. After removing the row and column means, the
independent residuals have $(h-1)^2$ degrees of freedom. The expected sample
variance of the row means is $v_r+v_p/h$, with the analogous result for the column
means. This gives Equation (4.7b). With finite data, the estimated row or column
components can come out negative. Interpret these values in light of estimation
uncertainty. Negative physical variances are impossible, and truncating the
estimates at zero changes their statistical properties.

The demonstration uses a Gaussian approximation in electrons. In the target
frames, $v_p=\mu_s+\mu_d+\sigma_p^2$. In the dark frames it is
$\mu_d+\sigma_p^2$. Here $\sigma_p$ denotes only the independent pixel read noise.
This tab stays linear and omits quantization and clipping. Use a Poisson
distribution at low counts. Each displayed point comes from 64 independent sets
of target and dark-frame acquisitions. The target frames in a set share one
master dark, so the variance across sets includes calibration variability that is
absent from the temporal variance conditional on a fixed dark. The **Gain fit**
tab retains the original Poisson, PRNU, and quantization model.

## Exercises

<div data-mb-exercise="ex-4-1">

**Exercise 4.1.** Let $\mu_s=100\ e^-$, $\mu_d=4\ e^-$, and $\sigma_r=3\ e^-$.
Calculate the SNR from Equation (4.2) and express it in dB.

</div>

<div data-mb-exercise="ex-4-2">

**Exercise 4.2.** Flat-field data taken at a fixed exposure time with negligible
dark current give the variance–mean fit $s_Y^2=0.5\bar Y+9$. The means are in DN
and the variances in DN$^2$. Find the system gain in DN/e$^-$ and the
input-referred read noise including quantization.

</div>

<div data-mb-exercise="ex-4-3">

**Exercise 4.3.** A sensor has full well $32\,000\ e^-$ and read noise $1.6\ e^-$.
Calculate the dynamic range with lower limits at SNR $1$ and $2$, respectively.
Neglect dark current.

</div>

<div data-mb-exercise="ex-4-4">

**Exercise 4.4.** A set of flat-field pairs acquired at fixed exposure time with
negligible dark current gives the fit $v=0.20m+4.0$ using Equations (4.5a) and (4.5b).
Here $m$ is in DN and $v$ in DN$^2$. Find the system gain and the input-referred
read noise. If the response departs from linearity at 12,000 DN, estimate the
linear full-well capacity.

</div>

<div data-mb-exercise="ex-4-5">

**Exercise 4.5.** In the experiment with an older master dark, suppose a target frame
with no light signal and one calibration dark frame each have variance 13 e⁻². The
master dark averages $M=16$ frames, the target average uses $N=8$, and a fixed
offset drift of $\delta=3$ e⁻ occurs after calibration. Calculate the bias, random
standard deviation, and RMSE over repeat acquisitions of the full sequence. Then
change only $N$ to 32. Predict the RMSE floor as $N\to\infty$ and check it using
the demonstration or equations. Finally, explain which part of that error floor
can still fluctuate between target frames if you hold one previously acquired
master dark fixed.

</div>

<div data-mb-exercise="ex-4-6">

**Exercise 4.6.** A hot pixel averages 40 e⁻ of signal and 80 e⁻ of dark charge per
frame, with 3 e⁻ rms read noise. Average four target frames and use a master dark
formed from eight dark frames. Find the variance of the correction error, the
covariance between results for two independent target acquisitions that share the
master dark, and the limiting standard deviation as only the target frame count
increases. Describe the residual when a single realized master dark is held fixed.

</div>
