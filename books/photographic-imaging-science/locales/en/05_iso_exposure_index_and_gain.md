# Chapter 5. ISO, Exposure Index, Gain, and Dual Native ISO

Indoors, raising ISO from 400 to 1600 can prompt the camera to shorten the exposure
from $1/30$ s to $1/125$ s. The picture may have less motion blur and more visible
grain in the shadows. Now lock the aperture and shutter speed, change only ISO,
and develop the two RAW files to the same brightness. The difference in the
shadows is often much smaller, and sometimes the high-ISO frame is cleaner. In
the first comparison the sensor receives about two stops less light. In the second,
the main change is readout gain.

## 5.1 ISO, Exposure, and Output Brightness

ISO 12232 specifies methods for determining exposure index, ISO speed ratings,
standard output sensitivity, and recommended exposure index for digital still
cameras. These conventions let cameras work with exposure meters and produce
predictable output brightness. Their values describe the camera system and its
calibration.

In a simplified reflected-light metering model with fixed scene luminance, the
recommended exposure settings satisfy

$$
\frac{N^2}{t}=\frac{L_vS}{K_m},                            \tag{5.1}
$$

where $L_v$ is the photometric luminance of the metered area in cd/m$^2$, $K_m$
is the reflected-light meter calibration constant in the corresponding units,
and $S$ is the chosen ISO setting or exposure index. This relation describes how
a meter recommends a combination of aperture and shutter speed. Actual matrix
metering also applies scene weightings and manufacturer-specific logic. Doubling
$S$ typically prompts the meter to halve $t/N^2$, admitting one stop less light.
Output processing maps the smaller sensor signal to a similar mid-gray
brightness.

**Definition 5.1 (Exposure index).** In this book, the exposure index (EI) is the
exposure calibration chosen by the photographer or camera. It specifies which
scene exposure maps to reference middle gray. The EI may match a standardized
ISO speed rating or depart from it deliberately to redistribute highlight and
shadow latitude.

This distinction is especially important in cinematography. A cinematographer
can change metering and monitoring through EI while keeping the sensor in the
same analog operating mode. The EI sets the exposure corresponding to middle
gray, and the sensor's quantum efficiency stays fixed.

Use one sensor in a fixed mode to compare metering at the selected EI with changing
only the EI setting. At EI 800, suppose middle gray corresponds to 1,000 e$^-$,
full well is 32,000 e$^-$, and input-referred read noise is 4 e$^-$ rms. Let $s$ be
the change in EI in stops and $v$ an additional actual exposure compensation in
stops. The EI multiplier is $g=2^s$. With fixed exposure, $\mu_G=1000\cdot2^v$.
When exposure is adjusted according to the meter,

$$
\mu_G=1000\cdot2^{v-s},\qquad
H=\log_2\frac{32000}{\mu_G},\qquad
S_G=\frac{\mu_G}{\sqrt{\mu_G+16}}.                    \tag{5.1a}
$$

$H$ is the headroom in stops from middle gray to the sensor's linear capacity,
and $S_G$ is the SNR at unsaturated middle gray, including shot noise and read
noise but excluding quantization. Raise EI by one stop and follow the meter
by reducing exposure one stop. The middle-gray signal falls from 1,000 to
500 e$^-$, $H$ rises from 5 to 6, and $S_G$ falls from about 31.37 to 22.01. If
only the EI mapping changes, all three input-domain quantities stay fixed
while the monitor image can brighten.

Choose **EI 800 baseline**, then **EI 1600 · monitoring only**. Check that the
electron counts and RAW codes stay the same. Next choose **EI 1600 · reduce
exposure as metered** and see the middle-gray electron count and input SNR
fall. The three presets distinguish the EI setting, the light collected, and
the screen brightness. Use the processing-stage slider to see where each change
occurs.

<div data-mb-component="ei-monitor">

![Interactive comparison of EI, actual exposure, fixed recording, and monitoring against ground truth](figures/experiments/ei-monitor/fallback.svg)

*Interactive diagram. At EI 1600, metering reduces the exposure one stop while
the sensor and Log recording chain stay fixed. Middle gray is 500 e$^-$ and
the decoded monitor signal is multiplied by 2. The range is 6 stops above
middle gray and about 6.97 below it. The engineering ratio of capacity to read
noise stays fixed. The demonstration gamma curve has a hard white point, so
a monitor can show white while the RAW or sensor signal remains below saturation.*

</div>

Here EI is applied to monitoring after decoding. Compare **EI 6400 · fixed recording** with **EI 6400 · gain before encoding** to see the earlier clipping in the file. This leaves
sensor capacity fixed and lowers the highest input the file can preserve.
Chapter 9 gives the equations and compares quantization in the two chains.
To interpret the EI menu on a particular camera, check which stage's gain it
actually changes.

## 5.2 Four Different Types of Gain

Follow the signal through four separate operations.

1. Photoconversion uses quantum efficiency $\eta$, the dimensionless ratio of
   mean electron count to incident photon count.
2. Charge-to-voltage conversion gain is $K\approx q/C_\mathrm{FD}$, in V/e$^-$.
3. Analog gain $a$ amplifies the voltage before the ADC.
4. Digital gain $d$ multiplies the code values after the ADC.

Let the mean number of signal electrons be $\mu>0$, so the shot noise variance
is $\mu$. Let $\sigma_1^2$ be the additional read noise variance before the analog
gain. For the post-gain noise, refer its variance to electrons at $a=1$
and denote the result by $\sigma_2^2$. Take the two read noise components and the shot noise to be mutually
uncorrelated, with variance parameters independent of $a$. Applying analog gain
and referring the result back to the input gives

$$
\mathrm{SNR}(a)
=\frac{\mu}{\sqrt{\mu+\sigma_1^2+\sigma_2^2/a^2}}.        \tag{5.2}
$$

Digital gain $d$ applied after all noise sources multiplies the signal and noise
equally, so Equation (5.2) still holds. Digital gain changes how the code space
is used and can change rounding.

![Figure 5.1 The effects of gain placement on signal and noise](figures/numbered/05_gain_placement.svg)

*Figure 5.1. The effect of gain depends on where it is applied. Multiplication at
the digital output scales signal and noise together. Analog gain before the ADC
can reduce only the input-referred contribution of noise downstream of it and
brings downstream stages to full scale sooner.*

**Proposition 5.2 (Limit of the benefit from analog gain).** In the model of
Equation (5.2), the SNR is nondecreasing in $a>0$, with

$$
\lim_{a\to\infty}\mathrm{SNR}(a)
=\frac{\mu}{\sqrt{\mu+\sigma_1^2}}.
$$

**Proof.** The contribution $\sigma_2^2/a^2$ to the squared denominator decreases
monotonically to zero as $a$ grows, while the numerator stays fixed. $\square$

Increasing analog gain also causes earlier clipping downstream. If the maximum
downstream input swing is fixed at $V_{\max}$, then the clipping threshold in
electrons falls approximately as $1/a$. A high ISO setting can reduce the impact
of downstream read noise while sacrificing highlight headroom in the current
mapping.

## 5.3 What ISO Invariance Means

ISO invariance describes a comparison at fixed exposure. Over the ISO range being
tested, hold illumination, aperture, and shutter speed constant. Brighten the
low-ISO photograph during RAW processing and compare shadow noise with the
high-ISO capture. Under approximate invariance, they look similar. Subtract each
image's black level and use the corresponding gain to convert to a common input
scale. A standard deviation measured directly in DN can increase at high ISO
simply because of amplification. Input-referred noise requires the conversion to
the common scale.

**Example 5.3.** Take $\mu=16\ e^-$, $\sigma_1=1.5\ e^-$, and $\sigma_2=6\ e^-$.
Equation (5.2) gives

$$
\mathrm{SNR}(1)=\frac{16}{\sqrt{16+2.25+36}}\approx2.17,
$$

$$
\mathrm{SNR}(4)=\frac{16}{\sqrt{16+2.25+2.25}}\approx3.53,
$$

with a limit of $16/\sqrt{18.25}\approx3.75$. Increasing gain from $1$ to $4$
helps considerably, and beyond that the improvement soon levels off. If
$\sigma_2$ starts at only $0.5\ e^-$, more analog gain makes little difference.

Once $\sigma_2^2/a^2$ in Equation (5.2) is much smaller than the first two
terms, further increases in gain do little for the shadows. That explains
approximate invariance over an ISO range. Crossing a conversion-gain switch,
changing the readout bit depth, or clipping highlights in one photograph
changes the comparison. If the camera also reduces the actual exposure as ISO
rises, the electron count changes. Use the new $\mu$ in Equation (5.2).

## 5.4 Base ISO and Native ISO

“Base ISO” can refer to any of the following, depending on the system.

- The nominal ISO without additional analog gain.
- The exposure calibration giving the greatest total dynamic range in the
  current readout mode.
- The lowest EI at which a Log curve encodes the full intended range.
- The operating point the manufacturer recommends for image quality.

These definitions can yield different numbers. Sony's materials for creators
describe base ISO in terms of maximum latitude without unnecessary gain. ARRI
emphasizes the use of EI to place middle gray within the sensor's fixed range.
For a specific camera, use the manufacturer's definition for the mode in
question.

**Definition 5.4 (Operational definition used in this book).** When the manufacturer
gives no more specific definition, “base ISO” refers to the manufacturer's reference
EI for standard exposure and middle-gray mapping in a specified readout mode. We
use “native ISO” as a product term. Noise and dynamic range require information about
the mode itself.

## 5.5 Dual Conversion Gain, Dual Base ISO, and Dual Gain Output

Dual conversion gain (DCG) changes the effective capacitance of the floating
diffusion. The relationship $K=q/C_\mathrm{FD}$ gives two operating points.

- High conversion gain (HCG) uses a smaller capacitance, gives more V/e$^-$,
  and lowers input-referred downstream noise.
- Low conversion gain (LCG) uses a larger capacitance and usually holds
  more electrons or preserves more voltage headroom.

If the camera switches to HCG at an ISO threshold, the read noise curve will
show a step. A manufacturer may call the reference EIs of the two operating
ranges “dual native ISO” or “dual base ISO.” These labels identify two
low-noise operating points. Quantum efficiency and highlight capacity must be
determined independently.

Dual gain output (DGO) reads the signal from a single exposure at high and low
gain and combines those readings on a common scale. The high-gain read serves
the shadows and the unclipped low-gain read serves the highlights. Depending on
the circuit, the reads can be sequential. Canon's
[2020 white paper](https://downloads.canon.com/cinemaeos/DGO-Sensor-White-Paper.pdf)
describes switching a column amplifier between the two gain settings in
sequence. DCG changes capacitance for charge-to-voltage conversion, and DGO
combines readouts at two gains. A sensor can use both mechanisms together.

Start with **Shadow example**. Switch between **Fixed exposure** and **Less
light, then brighten**, looking first at the actual electron count and then at
the normalized noise. Keep one exposure rule and compare LCG and HCG in terms
of read noise and capacity. Finally select **Highlight example** and examine
the clipping, since the linear SNR model applies to the unsaturated signal.

<div data-mb-component="iso">

![Figure 5.2 The capacity and read noise trade-off in dual conversion gain](figures/numbered/05_dual_conversion_gain.svg)

*Figure 5.2. HCG and LCG give two charge-to-voltage response curves. The switching
point, photodiode full well, FD capacity, and ADC white level together determine
the actual clipping threshold.*

</div>

The demonstration controls conversion gain and analog gain separately. It uses
the voltage swing, conversion gains, and downstream voltage noise in the
following example and adds an independent $1.5\ e^-$ of upstream noise. The two
comparisons either lock exposure or shorten it by the reciprocal of the analog
gain, then refer both back to the electron scale of the baseline exposure. The
demonstration also calculates sample means and variances over 1,024 simulated
readings. If clipping occurs, it reports the clipping fraction alongside the
linear SNR.

**Example 5.5 (The conversion-gain trade-off).** Let the allowable FD voltage
swing be $0.8$ V. An LCG of $20\ \mu\mathrm V/e^-$ gives a theoretical capacity
of $40\,000\ e^-$ at that voltage. With an HCG of $80\ \mu\mathrm V/e^-$, the
capacity is $10\,000\ e^-$. If downstream voltage noise is $80\ \mu\mathrm V$,
the input-referred downstream noise is $4\ e^-$ in LCG and $1\ e^-$ in HCG.
Ignoring other noise and saturation points, both capacity-to-read-noise ratios
are $10\,000$, or about 13.29 stops. Raising conversion gain lowers both read
noise and capacity and leaves that ratio fixed. Hardware that retains and
merges both readings of the same exposure can combine the low-gain upper limit
of 40,000 electrons with the high-gain read noise of 1 electron, giving an
engineering ratio of about 15.29 stops. Switching modes between separate exposures
leaves each image limited to its own mode's range.

### Shared Noise in Two Readings of the Same Exposure

Subtract the black level and refer both the high- and low-gain readings from
one exposure to the electron scale. Call them $H$ and $L$. To separate the
shared and independent terms, use the model

$$
H=S+C+\epsilon_H,\qquad L=S+C+\epsilon_L,                 \tag{5.2a}
$$

where $S\sim\operatorname{Poisson}(\mu)$ is the charge collected in this exposure,
and $C$ is the zero-mean upstream noise shared by the two paths, with variance
$\sigma_c^2$. The independent path-specific read noise terms $\epsilon_H,\epsilon_L$
have zero mean and variances $\sigma_H^2,\sigma_L^2$, respectively. All four
random variables are mutually independent, and both readings are unclipped.
Then

$$
\operatorname{Cov}(H,L)=\mu+\sigma_c^2.                  \tag{5.2b}
$$

The covariance comes from the variance of the common term $S+C$. The
path-specific read noises contribute zero cross-covariance. Let
$Z=wH+(1-w)L$, with $0\le w\le1$. Substitution into Equation (5.2a) gives

$$
\operatorname{Var}(Z)
=\mu+\sigma_c^2+w^2\sigma_H^2+(1-w)^2\sigma_L^2.
                                                               \tag{5.2c}
$$

If $\sigma_H^2+\sigma_L^2>0$, completing the square in the last two terms
puts the minimum at $w=\sigma_L^2/(\sigma_H^2+\sigma_L^2)$ and reduces the
independent read-noise contribution to
$\sigma_H^2\sigma_L^2/(\sigma_H^2+\sigma_L^2)$. If both independent read noise
terms vanish, any weight leaves the original $S+C$. Both reads contain the same
shot noise, so its variance remains when they are averaged.

If we instead take two independent exposures, each with a mean signal of $\mu$
electrons, the readings have zero covariance. In the limit of zero read noise,
the variance of their average is $\mu/2$. This uses two exposures, collecting
a total mean signal charge of $2\mu$. That improvement comes from collecting
more light.

Select **Reset parameters**, keep the signal fixed, and compare **Same exposure**
with **Two independent exposures**. Look at the direction of the scatter and
the correlation coefficient. Next choose **Shot-noise dominated** to see the
fluctuations that persist when two readings of the same exposure are averaged.
In the clipping preset, check the clipping fraction and where the low-gain path
takes over. The fusion formula describes the unclipped case.

<div data-mb-component="dual-readout">

![Interactive diagram of shared shot noise in paired high- and low-gain readings, with measured and analytical covariance](figures/experiments/dual-readout/fallback.svg)

*Interactive diagram. The same Poisson charge enters both paths and the paired
readings fluctuate together along the diagonal. Blue dots are observations and
the dashed ellipse marks the 1σ scale of the generating covariance. The ellipse
describes the covariance and carries no coverage probability for this mixture
distribution.*

</div>

The demonstration steps through integration, readout, and normalization. Its
statistics always use 4,096 paired readings. The fusion weights are calculated directly from the
specified model parameters. The H and L
channels share a voltage limit and have different gains, so the high-gain path
clips first. The **High gain clips first** preset shows the switch to the low-gain
reading. After clipping or a switch based on the observed value, Equation (5.2c)
is a reference for the unclipped case. Evaluate the actual result using mean
bias, sample variance, and the clipping fraction of each path. For a particular
product, the circuit determines the shared read noise, readout order, and
fusion rule.

![Figure 5.3 How EI redistributes the range above and below middle gray](figures/numbered/05_ei_headroom.svg)

*Figure 5.3. In a fixed sensor readout mode, changing EI can move middle gray
within a fixed sensor range. Sensor signal increases to the right. Metering at
a lower EI places middle gray closer to the saturation limit on the right. If
the camera also changes analog mode, calculate the read noise and clipping
point for each setting.*

## 5.6 Choosing ISO with Exposure, Read Noise, and Highlight Headroom in Mind

At fixed aperture and shutter speed, raising ISO while the signal stays
unclipped leaves the collected electrons fixed and mainly changes readout and
output mapping. The ADC or encoding can clip earlier. If you also follow the
meter by reducing exposure, the main cost of raising ISO is collecting fewer
photons. In the shot-noise-dominated regime, losing one stop reduces SNR to
$1/\sqrt2$ of its original value. In the read-noise-dominated regime, the loss
can be larger, or an increase in analog gain can partly offset it by reducing
the contribution of downstream noise.

Using the parameters of Example 5.3, raising analog gain from one to four at
fixed exposure improves SNR from 2.17 to 3.53. If you raise the gain and also
reduce the exposure by two stops, the mean count drops from 16 to 4 electrons,
and the SNR becomes $4/\sqrt{4+2.25+2.25}\approx1.37$. The downstream read
noise matters less, but the loss of photons outweighs that improvement. Calculate
the effects of the exposure settings and the readout circuit together.

The table summarizes four comparisons. “Equal brightness” means the RAW
files have gone through the same normalization for comparison. Directly
comparing in-camera JPEGs follows a different procedure.

| Control in the experiment | Actual electron count | Can analog readout change? | What the experiment can answer |
|---|---:|---:|---|
| Hold aperture, shutter speed, and illumination fixed. Change only ISO. | Approximately fixed | Yes | Where gain occurs, whether read noise steps, and how clipping maps to input |
| Raise ISO and follow the meter by reducing exposure | Decreases as ISO rises | Yes | The combined effect on image quality in a photographic workflow |
| Hold sensor mode fixed. Change only the EI or monitoring LUT. | Fixed unless the operator changes exposure in response | No | The placement of middle gray and the allocation of highlight and shadow latitude |
| Brighten low-ISO RAW in processing and compare with high-ISO RAW | Match exposures first | Yes | ISO invariance over the specified range |

An ISO test typically needs to report aperture, shutter speed, illumination,
RAW white level, black level, and readout mode to support a causal conclusion.

### Comparing Three Gain Operations Under Controlled Conditions

In the ISO demonstration, hold aperture, shutter speed, and illumination fixed
and compare the outcomes for the same electron budget. In the dual readout
demonstration, inspect the shared shot noise. Finally, hold the actual exposure
fixed in the EI chain and compare applying gain before recording with applying
it after decoding. The numerical outputs can rise in all three experiments.
The incident photon budget changes only when the actual exposure changes.

To apply these comparisons to a camera, measure the electron-to-code scale,
read noise, linear capacity, encoding white level, and covariance between the
paths separately for each mode. These are properties of the system at the
selected setting.

### Clipping a Bright Window at Capture, Recording, and Monitoring

The same known scene can be sent through recording and monitoring. In the
still life below, the leaves outside the window and the folds in the curtains
have subtle tonal differences. The highlight on the rim of the cup is brighter.
Hold the actual exposure fixed and compare **Bright Window Clips Only in Monitoring**
with **Bright Window Clips in Recording**. The second preset also adjusts
monitoring compensation so the overall gain for unclipped display values
is comparable.

Select **Bright Window Clips Only in Monitoring**. Compare the foliage in panels 4
and 5, then check the probe's RAW and Log values. Next compare **Bright Window Clips in Recording** with **Actual Exposure Too High**, using panels 5 and
6. The first loses detail in the file and the second at capture. Lowering
monitoring brightness leaves both losses in place.

<div data-mb-component="capture-scene">

![Interactive comparison of capture, recording, and monitoring for the same synthetic scene, with unclipped ground truth](figures/experiments/capture-scene/fallback.svg)

*Interactive diagram. The fixed monochrome scene uses a 32,000 e⁻ full well,
14-bit RAW, a 10-bit demonstration Log curve, and unity EI gain by default.
The scene EV scale, RAW map, and Log code map each use their own units to
help trace numerical changes along the chain.*

</div>

This example reuses the earlier EI chain. The mean photoelectron count is
clipped at full well and then quantized into RAW. The optional gain goes either
before demonstration Log encoding or after decoding for monitoring. Here gain
before recording occurs after RAW quantization, so it is a digital operation.
Selecting **Reduce Exposure According to EI** also changes the electron budget
in this experiment.

The foliage outside the window is at $+4.2$ EV and the sky is at $+4.7$ EV.
The curtain folds are in between. The two endpoints correspond to about
18,379 and 25,992 e⁻, both below full well. Monitoring with a hard white point
can show both as white. Turning down the monitoring level reveals that the
file still contains distinct values. The highlight on the cup rim, at $+6.3$
to $+6.5$ EV, already exceeds full well. Different regions of one image can
therefore clip first at different stages. The dark fabric, at $-3.5$ to $-2.5$
EV, provides a texture reference at the other end of the range.

### Worked Example. Higher Codes at the Same Electron Count

Hold the [reference exposure](00_preface_scope_and_measurement.md) fixed and
raise analog gain from one to four. The code computed from a mean input of
3,101.02 e⁻ rises from 1588 to 6350. The input electron count stays fixed.
With the provisional model of 4 e⁻ input-referred read noise, the SNR stays
near 55.54, while the ADC limit falls from 32,000 to 8,000 electrons. The
headroom from signal to digital clipping drops from about 3.37 to 1.37 stops.
The photodiode capacity is unchanged.

If you also halve the actual exposure at a gain of four, the code computed
from the mean is about 3175. The mean signal is now 1,550.51 electrons and the
SNR is about 39.17. To compare those two exposures, first convert the code
values back to a common electron scale. If changing gain on an actual camera
changes its input-referred read noise, replace the 4 e⁻ with the calibrated
value for the mode and recalculate.

## Exercises

<div data-mb-exercise="ex-5-1">

**Exercise 5.1.** In Equation (5.2), let $\mu=25$, $\sigma_1=2$, and $\sigma_2=8$.
Calculate the SNR for $a=1,2,4,8$ and compare with its limiting value.

</div>

<div data-mb-exercise="ex-5-2">

**Exercise 5.2.** In the shot-noise-dominated regime, raise ISO from 400 to 1600
and follow the meter by reducing exposure by two stops. What fraction of the
original signal electron count and SNR do you obtain?

</div>

<div data-mb-exercise="ex-5-3">

**Exercise 5.3.** A camera is advertised as having dual base ISO 800 and 4000.
Explain what additional information is needed to decide whether the two modes
have the same full-well capacity or highlight headroom.

</div>
