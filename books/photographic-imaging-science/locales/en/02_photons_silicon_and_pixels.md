# Chapter 2. From Photons to Electrons in Silicon Pixels

In Chapter 1, a $4\ \mu\mathrm m$ square pixel received about 4,430 photons on average under
a specified exposure to green light. If 70% of those photons each contribute one signal electron,
the pixel collects about 3,100 electrons on average. Repeat the exposure under the same
conditions and the count will fluctuate around that mean. Absorption in silicon, charge
collection in the electric field, and fluctuations in the incident photon count together set
the mean signal and how much it varies.

## 2.1 Absorption and Quantum Efficiency

Silicon is a semiconductor with a band gap. A photon with enough energy can excite an
electron across that gap. Over the visible spectrum, the absorption depth changes
substantially with wavelength. Shorter wavelengths are typically absorbed near the illuminated
surface. Red and near-infrared light can penetrate farther. Values of the absorption coefficient
come from measurements of the material and serve as inputs to the device model.

For monochromatic, collimated light in a uniform material with absorption coefficient
$\alpha(\lambda)$, let $I(z)$ denote the light intensity. Neglect scattering and handle
reflection at the interface separately. Then

$$
\frac{dI}{dz}=-\alpha I,
\qquad I(z)=I(0)e^{-\alpha z}.                            \tag{2.1}
$$

The fraction absorbed in a layer of thickness $d$ is therefore $1-e^{-\alpha d}$. This gives
the probability of absorption in silicon. Once generated, a carrier may recombine, diffuse
into a neighboring pixel, or escape collection by the electric field. Conceptually, external
quantum efficiency combines transmission through the interface, the efficiencies of the
color filter and microlens, the probability of absorption in silicon, and the probability of
carrier collection. In a real device these factors can be coupled, so a product of
independent scalar factors may only be an approximation.

**Definition 2.1 (External quantum efficiency).** For wavelength $\lambda$, external quantum
efficiency $\eta(\lambda)$ is the ratio of the mean number of electrons ultimately read out as
signal to the mean number of photons incident on the specified pixel. Take the incident
reference plane above the pixel and use the area of the entire pixel cell. If the specified QE
already accounts for the color filter, microlens, and fill efficiency, include those losses only
once.

$$
\eta(\lambda)=\frac{\mathbb E[N_e\mid\lambda]}
{\mathbb E[N_\gamma\mid\lambda]}.
$$

We consider conventional silicon pixels for visible-light imaging, with no avalanche or other
carrier multiplication, so $0\le\eta\le1$. Reflection, absorption in the color filter, metal
obstructions, and recombination in the silicon reduce the collection efficiency. Crosstalk can
shift part of the signal to neighboring pixels and change the spatial response. If a source
reports QE at the bare silicon surface or over just the photosensitive region, match the
reference plane and area before using Equation (2.2).

Substituting the spectral radiant exposure from Chapter 1 gives the mean number of signal
electrons collected by the pixel.

$$
\mu_e
=\frac{A_p}{hc}\int_0^\infty
\eta(\lambda)\lambda H_{e,\lambda}(\lambda)\,d\lambda.     \tag{2.2}
$$

For a color sensor, include the color filter transmittance in $\eta$. The same incident
spectrum then gives different electron counts in red, green, and blue pixels.

**Definition 2.2 (Photoresponsivity).** If incident monochromatic power $P_\lambda$ produces a
mean photocurrent $I_e$, the responsivity is $\mathcal R(\lambda)=I_e/P_\lambda$,
measured in A/W. Using $I_e=q\eta\dot N_\gamma$ and
$P_\lambda=(hc/\lambda)\dot N_\gamma$ gives

$$
\mathcal R(\lambda)=\eta(\lambda)\frac{q\lambda}{hc}.     \tag{2.3}
$$

Responsivity is normalized per watt and quantum efficiency per photon. To compare them
directly, specify the wavelength.

![Figure 2.1 Signal chain from photons to RAW values](figures/numbered/02_photon_electron_chain.svg)

*Figure 2.1. Incident photons pass through a filter, are absorbed, and can yield collected
signal electrons. Voltage conversion and quantization turn the electron signal into RAW
values. Downstream gain rescales the voltage or digital values after the electrons have
already been collected.*

### Absorption Depth and Collection Depth

In the uniform model of Equation (2.1), let $R$ be the fraction reflected at the illuminated
surface. The probability density of absorption at depth $z$ per incident photon is
$(1-R)\alpha e^{-\alpha z}$. Suppose the entrance has a dead layer of thickness $z_0$.
Take the collection probability to be zero in that layer and $c(z)=e^{-(z-z_0)/L_c}$ beyond it.
$L_c$ is the decay length for this simplified collection law. The actual collection probability
of a device has to be measured separately. For $d>z_0$, integration gives

$$
\eta=(1-R)e^{-\alpha z_0}
\frac{\alpha}{\alpha+1/L_c}
\left[1-e^{-(\alpha+1/L_c)(d-z_0)}\right].
$$

Multiply the exponentials and integrate over $[z_0,d]$. If $d\le z_0$, the collection
probability is zero. The absorption fraction across the entire layer is
$(1-R)(1-e^{-\alpha d})$. Because $0\le c\le1$, the collected electron yield is no greater
than the absorbed fraction. With no dead layer and $L_c\to\infty$, the two are equal. If
absorption is extremely shallow and the entrance has a dead layer, most photons can be
absorbed where their carriers cannot be collected. Under these conditions, stronger
absorption can yield a lower QE.

The initial silicon thickness is 6 μm and the penetration depth is 3 μm. Increase only the
thickness and compare the fraction absorbed with the collected electron yield. Then select
**Shallow absorption in a dead layer**. Most of the light is absorbed near the entrance, where
the electron yield is low. The depth probe marks how far the accumulation is counted while
the physical thickness stays fixed.

<div data-mb-component="absorption">

![Interactive diagram distinguishing absorption depth, an entrance dead layer, and collection probability](figures/experiments/absorption/fallback.svg)

*Interactive diagram. A uniform 6 μm layer has penetration depth 1/α of 3 μm and an
entrance dead layer 0.5 μm thick. The collection probability follows the specified
exponential function. The closed-form integral is checked against a depth-slice calculation
that takes differences in the surviving fraction. Stepping through depth shows the
calculation of cumulative yield. Individual carrier motion is outside this model.*

</div>

The demonstration lets you adjust the penetration depth $1/\alpha$. To compare a real device
at different wavelengths, use the absorption coefficient for the material and temperature
and the collection response of the device. Lateral crosstalk with deep trench isolation (DTI)
also depends on the pixel boundary and lateral carrier transport and calls for a spatial model.

## 2.2 Photon Counts and Shot Noise

Let $\mu_e$ be the mean electron count over repeated exposures and $\sigma_e$ the standard
deviation about that mean. The variance is the square of the standard deviation,
$\operatorname{Var}(N_e)=\sigma_e^2$. The mean and standard deviation are measured in
electrons, and the variance in electrons squared. When $\sigma_e>0$, the signal-to-noise
ratio is $\mathrm{SNR}=\mu_e/\sigma_e$. The standard deviation is also called the rms noise.
Square the fluctuations about the mean, average the squares, and take the square root to
obtain the same quantity.

In the usual photographic model, where coherence and intensity fluctuations can be
neglected, photon arrivals in a fixed spatial and temporal window are approximately a
Poisson process. If

$$
N_\gamma\sim\operatorname{Poisson}(\mu_\gamma),
$$

and each photon independently produces one collected electron with probability $\eta$, the
electron count is also Poisson.

**Proposition 2.3 (Poisson thinning).** Suppose $\mu\ge0$, $0\le\eta\le1$, and
$N\sim\operatorname{Poisson}(\mu)$. Given $N=n$, retain each event independently with
probability $\eta$ and let $M$ be the number retained. Then
$M\sim\operatorname{Poisson}(\eta\mu)$.

**Proof.** For $m\ge0$, the law of total probability gives

$$
\begin{aligned}
\Pr(M=m)
&=\sum_{n=m}^\infty
e^{-\mu}\frac{\mu^n}{n!}
\binom nm\eta^m(1-\eta)^{n-m}\\
&=e^{-\mu}\frac{(\eta\mu)^m}{m!}
\sum_{k=0}^\infty\frac{[\mu(1-\eta)]^k}{k!}\\
&=e^{-\eta\mu}\frac{(\eta\mu)^m}{m!}.
\end{aligned}
$$

This is the Poisson distribution with parameter $\eta\mu$. $\square$

It follows that

$$
\operatorname{Var}(N_e)=\mu_e,
\qquad \sigma_\mathrm{shot}=\sqrt{\mu_e}.                 \tag{2.4}
$$

Even perfect readout electronics would leave the uncertainty in Equation (2.4) from
photon counting. With shot noise as the only noise source, $\mathrm{SNR}=\sqrt{\mu_e}$.
Doubling the SNR requires four times as many electrons, or two stops more exposure.

![Figure 2.2 Absolute and relative amplitudes of shot noise](figures/numbered/02_shot_noise.svg)

*Figure 2.2. Both panels use the same mean electron counts on a logarithmic horizontal
axis. The Poisson standard deviation on the left is $\sqrt{\mu_e}$, and the relative noise
on the right is $1/\sqrt{\mu_e}$. Dots mark 100, 400, 1,600, and 6,400 e⁻. Quadrupling the
mean doubles the absolute noise and halves the relative noise.*

For example, a 100 e⁻ signal has 10 e⁻ rms shot noise. A 400 e⁻ signal has 20 e⁻ rms shot
noise. The absolute fluctuation is larger at 400 e⁻. As a fraction of the signal, it drops
from 10% to 5%. To compare the visible grain in two images, first match their display
brightness and viewing scale.

### A Fixed Incident Count and a Fixed Mean Count

Exactly 24 incident photons per exposure and an average of 24 incident photons per
exposure give different amounts of electron noise. With a fixed count, all the variability
comes from which photons produce collected electrons. Given $N=n$, the number collected
$M$ is the sum of $n$ independent Bernoulli variables, with conditional mean $\eta n$
and conditional variance $\eta(1-\eta)n$. If $N$ fluctuates as well, the electron variance
includes the fluctuations passed on from the incident count. Split $M-\mathbb E[M]$ into
$M-\eta N$ and $\eta(N-\mathbb E[N])$. The first term has mean zero conditional on $N$,
so the cross term has expectation zero. This gives

$$
\operatorname{Var}(M)
=\eta(1-\eta)\mathbb E[N]+\eta^2\operatorname{Var}(N).
                                                               \tag{2.4a}
$$

Take $\eta=0.5$. With exactly 24 incident photons each time, the electron count has mean
12 and variance 6. A Poisson incident count with the same mean of 24 also has variance 24,
bringing the electron variance to $6+6=12$. The mean is in electrons and the variance in
electrons squared. At a QE of 1, a fixed incident count gives a constant electron count
while Poisson incidence passes every fluctuation through. These endpoints provide a check
on whether the second term of Equation (2.4a) is present.

The initial mean is 24 incident photons and the QE is one-half. At the end of the
exposure, switch between **Poisson arrivals** and **Fixed incident count**. Compare the
distribution widths and variances in the lower plot. The mean electron count is the same.
To see how the random outcomes vary, select **New set of exposures** after the QE
comparison so each QE setting can be compared on the same sample.

<div data-mb-component="counting">

![Interactive diagram showing Poisson photon arrivals, QE thinning, and count distributions over repeated exposures](figures/experiments/counting/fallback.svg)

*Interactive diagram. The top panel shows the event times during one complete exposure.
The lines connect incident events to the electrons they contribute. The lower panel
compares photon and electron counts across 4,096 complete exposures. Bars represent
simulated observations and dashed lines show the exact distributions.*

</div>

Here $T$ is the duration of one complete exposure. Playback advances only the single
exposure in the upper panel. The lower panel always summarizes complete exposures so that
all the means refer to the same duration. Poisson arrivals are generated from independent
exponential waiting times, then each arrival is retained with a probability equal to the QE.
Changing the QE reuses the same arrival times and random draws. **New set of exposures**
resamples them. In fixed-count mode, every exposure has the same total number of
incident photons, with independent, uniformly distributed event times within the exposure
window. Both modes omit read noise and full-well clipping for direct comparison with
Proposition 2.3 and Equation (2.4a).

### Worked Example. A Mean of 3,101 Electrons

With the [parameters in the preface](00_preface_scope_and_measurement.md), the mean photon
count is 4,430.02. After independent thinning at a QE of 0.70, the electron count is Poisson
with a mean of about $3101.02$. On the electron-count scale, its variance is also $3101.02$,
and its standard deviation is $\sqrt{3101.02}\approx55.69$ e⁻. If we treated the number of
incident photons as exactly 4,430 and used a binomial model, the resulting variance would be
$4430\times0.7\times0.3\approx930.3$. This accounts only for the variation in which photons
are retained and leaves out variation in the incident photon count. Chapter 4 adds read
noise to the full variance.

## 2.3 Photodiodes, Potential Wells, and Full Well

Modern CMOS image sensors often use pinned photodiodes (PPDs). During exposure,
photoelectrons accumulate in the potential well of the photodiode. Once the linear capacity
is reached, additional electrons can spill over, recombine, or contribute in a nonlinear
region of the response.

**Definition 2.4 (Linear full-well capacity).** Given a specified tolerance for nonlinearity,
let $Q_\mathrm{FW}$ be the maximum number of signal electrons a pixel can hold and reliably
transfer while staying within that tolerance. It is measured in electrons.

Full-well capacity is a charge-domain limit. The analog-to-digital converter (ADC) has its
own limit in the digital domain. Analog gain and black level can change how the electron
count maps to digital values while the photodiode's charge capacity may stay fixed.

**Example 2.5 (Photon and electron limits).** A pixel has a quantum efficiency of $0.75$
in green light and a linear full-well capacity of $45\,000\ e^-$. Ignoring other limits,
bringing the mean signal up to full well takes about

$$
\frac{45\,000}{0.75}=60\,000
$$

incident green photons. In a Poisson model before saturation clipping, the shot noise at
that level is about $212\ e^-$. The estimated ceiling on shot-noise-limited SNR is about
$212:1$, or $46.5\ \mathrm{dB}$. Replacing a 12-bit ADC with a 14-bit ADC by itself leaves
these electron-domain values unchanged. The measured maximum linear signal should stay
within the specified linearity tolerance. If the mean is pushed to the hard clipping limit,
the upper tail of the distribution is cut off and the unclipped Poisson model no longer
applies.

## 2.4 The Four Transistors in a 4T Pixel

A typical 4T PPD pixel uses four transistor functions.

1. The transfer gate TX transfers electrons from the PPD to the floating diffusion node FD.
2. The reset transistor RST resets FD to a reference potential.
3. The source follower SF buffers the FD voltage.
4. The row-select transistor SEL connects the pixel to the column readout line.

Let the floating diffusion capacitance be $C_\mathrm{FD}$. The magnitude of the voltage
change when one electron is transferred is approximately

$$
K=\left|\frac{\Delta V}{\Delta N_e}\right|
\approx\frac q{C_\mathrm{FD}},                              \tag{2.5}
$$

where $q$ is the elementary charge. With a larger $K$, the same number of electrons
produces a larger voltage swing and a fixed downstream voltage noise corresponds to fewer
electrons. For a fixed allowable voltage swing, the floating diffusion also holds less
charge. Higher conversion gain thus trades FD charge capacity for a larger voltage signal
per electron.

## 2.5 Correlated Double Sampling and Charge Measurement

To read a 4T pixel, first reset FD and measure its reference level. Then open TX to
transfer the charge from the exposure out of the PPD and into FD, and measure the voltage
again. Resetting FD and resetting the PPD are separate operations. The charge to be measured
can stay in the PPD while the FD reference is sampled. Completing the transfer readies the
PPD for the next integration and leaves an FD voltage change for the current measurement.

Sample the reset level $V_R$ after resetting FD, then sample the signal level $V_S$ after
charge transfer. The difference represents the signal.

$$
\Delta V=V_R-V_S
$$

This method is called correlated double sampling (CDS). A fixed offset and correlated
low-frequency noise shared by the two samples can cancel in the subtraction. The
variances of independent white-noise contributions in the two samples add.

Suppose

$$
V_R=V_0+k+n_R,\qquad
V_S=V_0+k-KN_e+n_S,
$$

where $k$ is the random voltage from this particular reset, shared by both readings. Then

$$
V_R-V_S=KN_e+n_R-n_S.
$$

The shared term $k$ cancels. If $n_R,n_S$ are independent and both have variance
$\sigma_v^2$, the noise variance of the difference is $2\sigma_v^2$. How much real CDS
reduces noise depends on the noise spectrum, the time between samples, and the circuit.

Set the independent sampling noise to 0, select **6 Difference**, and drag **Reset offset k**. Both voltages move in the same direction and their difference stays
fixed. Restore the noise level to 30 μV, then select **Resample** to see the difference
fluctuate. The panel’s six numbered buttons select the stages of readout. The equation shows the
two samples that are subtracted at the final stage.

<div data-mb-component="pixel">

![Figure 2.3 A typical 4T pinned-photodiode pixel](figures/numbered/02_4t_pixel.svg)

*Figure 2.3. The PPD stores photocharge and TX controls its transfer to FD. FD converts
charge to voltage, SF buffers the voltage, and SEL connects it to the column line. RST
resets FD. The diagram shows functional connections. The PPD full well, the FD voltage
range, and the ADC white level each set a separate saturation limit. The demonstration
follows the charge and voltage through integration, FD reset, reference sampling, transfer,
signal sampling, and subtraction. Step durations are schematic.*

</div>

The shared reset offset enters both voltages with the same coefficient and cancels upon
subtraction. Independent sampling noise enters the two readings separately, so the CDS
result fluctuates even at a fixed electron count. The demonstration fixes that count to
isolate readout. In an actual exposure the accumulated charge already carries shot noise,
which is part of the signal measured by the difference.

Poisson fluctuations in photon arrivals set the random variation in the signal, quantum
efficiency sets the mean conversion rate, and charge capacity sets the saturation limit.
The next chapter follows the 4T pixel with a column amplifier and ADC to calculate how
gain and bit depth affect read noise, quantization error, and clipping.

Split-pupil pixels can also provide focus information. Two groups of photodiodes record
images through different regions of the pupil, and their relative displacement determines
which direction to move the lens group. [Section 18.7](18_lens_size_accessories_and_focus_drives.md#187-estimating-displacement-for-autofocus)
covers the geometry, the search for the displacement, and the connection to the focus actuator.

## Exercises

<div data-mb-exercise="ex-2-1">

**Exercise 2.1.** The quantum efficiency is $0.5$ and the mean incident photon count is
$10^4$. Calculate the mean electron count, the electron shot noise, and the shot-noise-limited
SNR.

</div>

<div data-mb-exercise="ex-2-2">

**Exercise 2.2.** If $C_\mathrm{FD}$ decreases from $20\ \mathrm{fF}$ to $5\ \mathrm{fF}$,
use Equation (2.5) to find the factor by which the conversion gain changes. How does the
maximum charge FD can hold change if the allowable voltage swing stays fixed?

</div>

<div data-mb-exercise="ex-2-3">

**Exercise 2.3.** The noise in each of the two CDS samples has variance $\sigma^2$, and the
correlation coefficient is $\rho$. Show that the noise variance of the difference is
$2\sigma^2(1-\rho)$.

</div>

<div data-mb-exercise="ex-2-4">

**Exercise 2.4.** Monochromatic light has a wavelength of 550 nm, and the external quantum
efficiency is $0.70$. Use Equation (2.3) to calculate the photoresponsivity in A/W. If the
absorption coefficient is $\alpha>0$, what minimum thickness is needed to absorb
$90\%$ of the incident light? Give the result for $d$ with interface reflection and
carrier losses neglected.

</div>
