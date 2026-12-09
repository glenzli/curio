# Chapter 3. CMOS Pixels, the Readout Chain, and Analog-to-Digital Conversion

The pixel in Chapter 2 converts electrons to a voltage. A RAW file stores integers.
Suppose one code step corresponds to four electrons. A signal of $100$ electrons then
lands about 25 codes above the black level. With more analog gain, the same signal spans
more code levels, and a smaller electron count can drive the ADC to its limit. The gain
and noise of the floating diffusion, column circuit, and analog-to-digital converter
jointly determine the quantization precision and which stage limits the signal.

## 3.1 A Quantitative Model of Readout

An analog-to-digital converter (ADC) turns a voltage into a digital number (DN). Start
with a single channel operating in its linear, unsaturated range. The digital output
before black-level subtraction is

$$
Y=B+g_a g_c N_e+g_a R_1+R_2+Q.                            \tag{3.1}
$$

Here $B$ is the black level in DN, $g_c$ is the conversion factor from electrons to
digital numbers at unity analog gain, in DN/e$^-$, and $g_a>0$ is the dimensionless analog
gain before the ADC. $R_1$ is the pre-gain voltage noise expressed in DN using the fixed
voltage scale of the ADC. $R_2$ is the post-gain noise expressed in DN, and $Q$ is the
quantization error in DN. Every term on the right therefore has the same unit. This
model omits digital multiplication after the ADC. Combining the gains into $g$ and referring
the output to the input electron scale gives

$$
\widetilde Y=\frac{Y-B}{g}=N_e+R_e.                       \tag{3.2}
$$

Equation (3.2) combines the readout and quantization errors into the input-referred noise
$R_e$. Determine this term again whenever the analog gain, readout speed, temperature,
or conversion-gain mode changes.

![Figure 3.1 CMOS readout chain and points where noise enters](figures/numbered/03_readout_chain.svg)

*Figure 3.1. To express noise in input electrons, account for where it enters the chain.
Noise upstream of the gain is amplified with the signal. Increasing the analog gain
reduces the input-referred contribution of fixed voltage noise downstream of it.*

**Definition 3.1 (System gain).** In the linear range, the system gain is the slope of the
mean black-level-subtracted DN as a function of the mean signal electron count.

$$
g=\frac{d\mathbb E[Y]}{d\mu_e},\qquad [g]=\mathrm{DN}/e^-.
$$

Some references call the reciprocal $1/g$ the conversion gain, with units of
$e^-/\mathrm{DN}$. When reading a specification, check the units alongside the term
“gain.”

Thermal noise in the capacitance also affects the FD reset. Suppose capacitance $C$
reaches thermal equilibrium through a resistive switch at temperature $T$. With the
equilibrium voltage taken as zero, its stored energy is $CV^2/2$. Classical equipartition
assigns an average energy of $k_{\mathrm B}T/2$ to each quadratic degree of freedom, so
$C\mathbb E[V^2]/2=k_{\mathrm B}T/2$. Hence

$$
\operatorname{Var}(V_\mathrm{reset})=\frac{k_{\mathrm B}T}{C},
\qquad
\sigma_{N,\mathrm{reset}}=\frac{\sqrt{k_{\mathrm B}TC}}{q}. \tag{3.3}
$$

The second expression converts voltage noise to electrons using $N=CV/q$. Correlated
double sampling can cancel the random offset from a single reset that is shared by both
samples. Source-follower white noise introduced after transfer, column noise, and
uncorrelated noise between samples can remain. Equation (3.3) models the capacitor node
at reset. The camera's final read noise also depends on the rest of the chain.

## 3.2 Column-Parallel Readout and ADCs

CMOS pixels are typically selected one row at a time, with sampling and ADC resources
in each column. Many columns can convert simultaneously, so frame time depends mainly
on the number of rows, the conversion time per row, and additional blanking. A common
single-slope ADC compares each pixel voltage with a linear ramp and uses a counter to
record the crossing time. It fits many columns into a small area, but conversion time
grows with the target bit depth. In an ideal single-slope ADC, let the ramp voltage be
$V_\mathrm{lo}+st$ and the clock frequency be $f_\mathrm{clk}$. When the input voltage $V$
matches the ramp, the counter value is approximately
$f_\mathrm{clk}(V-V_\mathrm{lo})/s$. One count corresponds to a voltage step of
$s/f_\mathrm{clk}$. If the ADC scans the full range one code at a time, a $b$-bit
conversion takes up to about $2^b$ clock cycles. At a fixed clock rate, adding two bits
roughly quadruples the worst-case conversion time. Real circuits can change this
trade-off with coarse and fine conversion stages, more parallel resources, or other
ADC architectures.

**Definition 3.2 (Ideal quantization step).** For a full-scale voltage range $V_\mathrm{FS}$,
a uniform $b$-bit ADC has quantization step

$$
\Delta=\frac{V_\mathrm{FS}}{2^b}.
$$

Here $\Delta$ is measured in volts. If the input distribution is sufficiently smooth
relative to the quantization grid, the rounding error in volts can be approximated by
$Q_V\sim\operatorname{Uniform}(-\Delta/2,\Delta/2)$. Then

$$
\operatorname{Var}(Q_V)=\frac{\Delta^2}{12}.              \tag{3.4}
$$

**Proof.** The mean is zero, and

$$
\mathbb E[Q_V^2]
=\frac1\Delta\int_{-\Delta/2}^{\Delta/2}q^2\,dq
=\frac1\Delta\left[\frac{q^3}{3}\right]_{-\Delta/2}^{\Delta/2}
=\frac{\Delta^2}{12}.
$$

In Equation (3.1), $Q$ is measured in DN. If one DN corresponds to a voltage $\Delta$,
then $Q=Q_V/\Delta$, giving a variance of $1/12$ DN$^2$. To combine voltage errors and
digital errors, first put them on the same scale. A uniform error distribution for
one sample is compatible with correlation between samples. Treating quantization as
independent white noise further requires the signal or dither to vary sufficiently
relative to the quantization thresholds. This approximation can fail when a signal
rarely crosses a threshold or the errors form deterministic bands. Real ADCs also
exhibit differential nonlinearity, integral nonlinearity, and offsets between columns.

Select **Shadows · 100 e⁻** and look at how gain before the ADC makes the steps finer on
the input electron scale in the upper plot. Then select **Highlights · 40,000 e⁻** to
see the earlier clipping in the lower plot. These presets use different bit depths.
To isolate the effect of gain, stay in one preset and drag **Gain** while watching the
noise reading and the position of the white level.

<div data-mb-component="readout">

![Figure 3.2 Quantization step, system gain, and the electron scale](figures/numbered/03_quantization_gain.svg)

*Figure 3.2. Bit depth sets the number of code levels, and system gain determines how
many electrons correspond to a step. The uniform, independent quantization-noise model
breaks down if analog noise is much smaller than one step and there is no dither.*

</div>

The demonstration sends the same charge through two chains. One applies gain before
the ADC. The other quantizes first and then applies the same gain digitally. Both
stair-step curves in the shadows are referred back to the electron scale, where
multiplication after the ADC leaves inputs in the same quantization interval
indistinguishable. At a highlight input level, the pre-ADC gain channel can reach the
ADC limit sooner. Full-well capacity is held fixed when gain changes. The noise readout
includes only the stated readout and quantization model, with shot noise excluded.

The input charge control selects a point on the curves. It moves the vertical marker
and updates the readout while the curves stay fixed. The upper plot magnifies the
shadows. The lower plot always covers the full range from 0 to 64,000 e⁻. When a
highlight input is beyond the upper plot, use the lower plot to see where clipping
occurs.

### Scanning and Latching in a Single-Slope ADC

Hold the input voltage constant throughout the conversion and a single-slope ADC can
convert voltage to elapsed time. Let the lower endpoint be zero, the full-scale span be
$V_\mathrm{FS}>0$, and the clock frequency be $f_\mathrm{clk}>0$. Write $L=2^b$. If the
ramp takes $L$ cycles to scan the full range,

$$
T_\mathrm{scan}=\frac{L}{f_\mathrm{clk}},\qquad
V_\mathrm{ramp}(t)=V_\mathrm{FS}\frac{t}{T_\mathrm{scan}},
\quad 0\le t\le T_\mathrm{scan}.                         \tag{3.4b}
$$

For $0\le V<V_\mathrm{FS}$, the comparator crosses at
$t_\times=T_\mathrm{scan}V/V_\mathrm{FS}$. If the ADC latches the number of complete
clock cycles at the crossing, the output code is $c=\lfloor f_\mathrm{clk}t_\times\rfloor
=\lfloor V/\Delta\rfloor$, where $\Delta=V_\mathrm{FS}/L$. If the crossing falls exactly
on a clock edge, the ADC takes the new count. The counter holds at the highest code
and the ramp finishes the last code interval before the scan ends. A negative input
produces zero, and an input at or above full scale produces $L-1$. These ideal latching
and clipping rules specify the example. Real circuits must also handle comparator
delay and metastability near a clock edge.

With 8 bits, a 1 V range, and a 10 MHz clock, the full scan takes 256 cycles, or
25.6 µs. An input of 0.375 V crosses at 9.6 µs and latches 96 DN. Another column at
0.750 V has to wait until 19.2 µs. Even after the first column finishes, the common
ramp continues for the other columns. Increasing only the bit depth to 10 bits
lengthens the full scan to 102.4 µs and reduces the voltage step from about 3.906 mV
to about 0.977 mV.

The scan starts one-quarter of the way through, before A crosses. Select **A crossing
time** to jump to that point, then play through to the end to see A and B latch in
sequence while C remains out of range. Switch between the 8-bit and 10-bit presets
to compare the code counts and scan times. With both clocks at 10 MHz, the 10-bit
scan takes four times as long.

<div data-mb-component="ramp-adc">

![Interactive diagram of the single-slope ramp, comparator crossings, common clock, and latched codes](figures/experiments/ramp-adc/fallback.svg)

*Interactive diagram. With the ramp 60% complete, A has latched and B is still waiting.
C is above range and never crosses. The lower panel expands seven clock cycles near
the crossing to mark its time and the integer count. Scan time and animation playback
speed are shown separately.*

</div>

The demonstration checks each final code from the crossing-time formula against a search
over the voltage intervals. Within range, reconstructing the voltage as $(c+1/2)\Delta$
gives an error of at most half a step. Once the input clips, that bound no longer
applies to the loss. The scan-time comparison is specific to the single-slope design
described here. Frame time also depends on row count, sampling, reset, and data transfer.
Coarse and fine stages or a different ADC architecture can change the timing relationship.

## 3.3 Bit Depth, Effective Number of Bits, and the Electron Scale

Suppose the usable linear range after black-level subtraction runs from $0$ to $16\,000$
DN and the system gain is $0.25\ \mathrm{DN}/e^-$. The digital white level corresponds to

$$
Q_\mathrm{digital}=\frac{16\,000}{0.25}=64\,000\ e^-.
$$

With a pixel linear full-well capacity of $45\,000\ e^-$, charge saturation occurs first.
If full well is $80\,000\ e^-$, the ADC clips first at this gain. Adjusting the analog
gain changes which limit is reached first.

**Example 3.3 (Bit depth and dynamic range in stops).** A 14-bit ADC provides $16\,384$
codes. If the standard deviation of the noise at black level is $4$ DN, a one-code
threshold is below the resolvable floor. With a usable white level of $15\,000$ DN and
one rms noise level as the lower limit, the ratio in the digital domain is $3750$, or

$$
\log_2(3750)\approx11.87\ \text{stops}.
$$

A criterion of SNR $=2$ or the addition of fixed-pattern noise would raise the lower
limit. Bit depth gives the theoretical ceiling imposed by the digital representation.

**Definition 3.4 (Effective number of bits).** In a full-scale sine-wave test, engineers
use the signal-to-noise-and-distortion ratio to express ADC performance as an effective
number of bits (ENOB). Photographic dynamic range depends additionally on photon noise,
pixel saturation, and image processing.

The conversion comes from an ideal uniform quantizer. A sine wave with peak-to-peak
voltage $V_\mathrm{FS}$ has mean-square signal $V_\mathrm{FS}^2/8$. The mean-square
quantization error is $V_\mathrm{FS}^2/(12\cdot2^{2b})$. The resulting power ratio is
$(3/2)2^{2b}$, giving an ideal quantization SNR of $6.0206b+1.7609$ dB. In a measurement,
noise and harmonic distortion both enter the denominator of SINAD. The engineering
definition is

$$
\mathrm{ENOB}=\frac{\mathrm{SINAD}_{\mathrm{dB}}-1.7609}{6.0206}. \tag{3.4a}
$$

For example, a SINAD of 74 dB gives an ENOB of about 12.0 even with a 14-bit output word.
This test compares the power of a full-scale AC sine wave with noise and distortion
power. The photographic dynamic range in Chapter 4 compares the saturation signal
with the noise floor, using a different kind of signal and a different criterion.

### Worked Example. From Electron Counts to Quantized Codes

The [fixed parameters](00_preface_scope_and_measurement.md) map 32,000 e⁻ to 1 V, so each
electron contributes 31.25 μV of signal. A signal of 3,101.02 e⁻ corresponds to about
0.09691 V. Converting this mean input with 14 bits, unity gain, and a zero black level
gives a system gain of $g=16383/32000\approx0.51197$ DN/e⁻ and a rounded output of
$\operatorname{round}(3101.02g)=1588$ DN.

The preface demonstration specifies a mapping with 16,384 levels that include both
endpoints. The spacing is the input span divided by 16,383. The actual interval widths
and overload thresholds of an ADC depend on its transfer function.

This example uses a different convention from the single-slope ADC in §3.2. For an
input span normalized to 1, a 2-bit interval quantizer uses $\lfloor4x\rfloor$ clipped
to the range 0–3, with intervals of width $1/4$. The endpoint quantizer uses
$\operatorname{round}(3x)$ and reconstructs values of 0, 1/3, 2/3, and 1. At $x=0.20$,
the first gives output code 0 and the second code 1. To compare code widths or errors,
specify the transfer rule before choosing $2^b$ or $2^b-1$.

A code step corresponds to about $1/g=1.953$ e⁻. Under the high-resolution approximation
of uniform quantization error with no overload, the input-referred quantization noise is
about $1/(g\sqrt{12})=0.564$ e⁻ rms, smaller than the 4 e⁻ of read noise in this example.
The code 1588 is obtained by rounding the mean input. Actual exposures vary, and the
mean output after rounding each exposure generally differs from the rounded mean input.

## 3.4 Analog Gain and Input-Referred Noise

Refer the signal in Equation (3.1) back to the input. Suppose $R_1,R_2$ have zero mean,
are uncorrelated, and have constant variance at their respective points of entry over
the gain range being compared. Neglecting quantization error, the read noise variance is

$$
\sigma_{r,e}^2
=\sigma_{R_1,e}^2+\frac{\sigma_{R_2}^2}{(g_a g_c)^2}.     \tag{3.5}
$$

Here $\sigma_{R_1,e}=\sigma_{R_1}/g_c$, and both terms are in electrons squared.

If the two noise contributions are correlated, add
$2\operatorname{Cov}(R_1,R_2)/(g_a g_c^2)$. When the circuit changes modes, measure the
variance parameters again.

Increasing the analog gain $g_a$ before the ADC leaves the photon shot noise and the
pre-gain noise $R_1$ fixed. It reduces the input-referred contribution of post-gain noise
and lets a weak signal span more ADC codes. Once the second term is small, increasing
gain further yields progressively less improvement in read noise, and highlights can
still clip earlier.

For example, at a fixed ADC scale of $100\ \mu\mathrm V/\mathrm{DN}$ and a pixel
conversion gain of $25\ \mu\mathrm V/e^-$, we have $g_c=0.25\ \mathrm{DN}/e^-$. At
unity analog gain, one DN spans four electrons, and ideal quantization noise is
$4/\sqrt{12}\approx1.15\ e^-$ rms. At a gain of four, one DN spans one electron, bringing
quantization noise down to about $0.289\ e^-$ rms. If the usable span is fixed at 16,000 DN,
the input clipping threshold falls from 64,000 to 16,000 electrons. Both changes come
from the same analog gain adjustment.

This explains how raising ISO can lower input-referred RAW read noise for the same
incident light. The photon and electron counts are fixed by the exposure. The read
noise depends on where the gain is applied in the readout chain.

## 3.5 Black Level, Defective Pixels, and Fixed-Pattern Noise

Cameras often reserve optically black regions or shielded pixels to estimate the
black level. A positive offset leaves room for negative noise excursions, so code zero
in a RAW file can sit below the level for zero electrons. Subtracting the black level
for each channel gives an approximately linear signal.

Photo response nonuniformity (PRNU) can be modeled as a multiplicative effect.

$$
Y_i=B_i+g(1+\delta_i)N_{e,i}+R_i,
$$

where $B_i$ is the pixel or column offset and $\delta_i$ is the response deviation.
Dark frames estimate additive fixed patterns. Uniform flat fields estimate
multiplicative patterns. A camera can replace defective pixels, correct columns, or
track black level before writing the RAW file. The RAW data can therefore already
include some processing.

Dark-frame correction often starts by treating each fixed offset as a subtractable
constant. If the column ADC response curves with input level, a fixed voltage offset
can produce a code difference that varies over the response.

### Column Offsets with a Nonlinear Ramp

If each column has a fixed voltage offset at its comparator input, a uniform input can
give different codes across columns. The offset pattern is additive and persists
across conversions. With a linear ramp, adding a fixed input voltage gives an
approximately fixed code difference. With a curved ramp, the code difference also
depends on signal level.

Use normalized scan time $\tau=t/T_\mathrm{scan}\in[0,1]$ and a demonstration ramp whose
endpoints stay fixed.

$$
V_\mathrm{ramp}(\tau)=V_\mathrm{FS}[\tau+a\tau(1-\tau)],
\qquad |a|\le0.8.                                      \tag{3.4c}
$$

The derivative is $V_\mathrm{FS}[1+a(1-2\tau)]\ge0.2V_\mathrm{FS}>0$, so each input
within range crosses once. The $L=2^b$ equal time intervals correspond to thresholds
$v_k=V_\mathrm{FS}[k/L+a(k/L)(1-k/L)]$. Using the straight line between zero and full
scale as the reference, the ideal step is still $\Delta=V_\mathrm{FS}/L$. Define

$$
\mathrm{DNL}_k=\frac{v_{k+1}-v_k}{\Delta}-1
=a\left(1-\frac{2k+1}{L}\right),\qquad
\mathrm{INL}_k=\frac{v_k-k\Delta}{\Delta}
=ak\left(1-\frac{k}{L}\right).                          \tag{3.4d}
$$

The DNL expression follows by subtracting adjacent thresholds. The INL expression
subtracts the ideal threshold. Here INL uses the actual thresholds and a line through
the fixed endpoints. Other conventions may fit a line to the code centers, so check
which reference a specification uses. All code widths are positive, so this model has
no missing codes. At a curvature of 0.45 and 8 bits, the maximum threshold INL is
$0.45\times256/4=28.8$ LSB. This large curvature makes the changes in code width easy
to see.

Let $F(v)$ be the quantized output for these thresholds, $P$ a known voltage pedestal,
and $b_j$ a column offset. Exact subtraction of the noiseless dark-frame code in the
same column gives $F(P+V+b_j)-F(P+b_j)$. In the absence of quantization and clipping,
write the continuous code function as $C(v)$. To first order in a small offset, the
residual is

$$
b_j[C'(P+V)-C'(P)],\qquad
C'(v)=\frac{L}{V_\mathrm{FS}[1+a(1-2\tau(v))]}.         \tag{3.4e}
$$

This follows from a first-order Taylor expansion at the two input levels. It requires
$P$, $P+V$, and the neighborhoods reached by their offsets to stay within range.
The derivatives coincide for a linear ramp and generally differ for a nonlinear ramp.
Subtracting integer codes also adds quantization effects. Even on a linear ramp, a
fractional-code offset can therefore leave a residual no larger than the quantization
scale.

Select **Column offsets only** and record each column's residual after dark-frame
subtraction. Hold the offsets fixed and set **Ramp curvature a** to 0.6. Watch for
residuals at high signal levels and examine the code steps of the selected column to
see where they come from. **Residual after dark-frame subtraction** illustrates the
combined effects at a high signal level. The single-variable comparison is the one
you just made by adjusting only the curvature.

<div data-mb-component="adc-errors">

![Interactive comparison of column voltage offsets, ramp curvature, and code-width nonlinearity](figures/experiments/adc-errors/fallback.svg)

*Interactive diagram. The ADC uses a 1 V range, a 10 MHz clock, and 8 bits. The
voltage pedestal is 16 ideal LSBs and the fixed 12-column offset pattern has an
amplitude of 2 LSBs. Grayscale represents differences in DN between columns of a
uniform scene. Threshold search, solving for the crossing, and the analytical DNL
and INL formulas are each checked. Playback shows the current ramp and latch states.*

</div>

**Zero voltage offsets** uses the known offsets in the simulation to provide an ideal
reference. The **After dark-code subtraction** row shows the residual after digital subtraction. The experiment
works with known inputs and noiseless dark codes. Chapter 4 covers random calibration
errors from finite noisy samples. Comparator delay, metastability, and gain differences
between columns require separate models.

### Vertical Banding from Column Code Differences

A single row of code differences scarcely shows what pattern the differences make
in an image. Repeat the same set of 12 voltage offsets four times across the image
and hold each column's offset fixed along 32 rows. Choose either a uniform flat field
or a vertical gradient. The offset-free output is $Y^0_{y,j}=F(P+V_y)$ and the output
with offsets is $Y_{y,j}=F(P+V_y+b_j)$. Both have the same ramp, voltage pedestal,
and display grayscale. Row and column indices start at 0. Their difference measures
code errors for the same underlying scene.

At signal level $V_\mathrm{cal}$, the calibrator receives only the uniform frame
$D_{y,j}$. It averages each column and subtracts the mean of the designated
reference columns. Columns 8, 20, 32, and 44 have zero offset by construction, giving

$$
\widehat d_j=\frac1{32}\sum_{y=0}^{31}D_{y,j}
-\frac1{4\times32}\sum_{k\in\{8,20,32,44\}}\sum_{y=0}^{31}D_{y,k}.
$$

The calibrated error is $r_{y,j}=Y_{y,j}-Y^0_{y,j}-\widehat d_j$, in DN. The offset-free
image is used only to evaluate the result. The experiment assumes stable reference
columns. If every column has an unknown offset, a single uniform image leaves the
common zero point undetermined.

Compare **Linear ramp · whole-code offsets** with **Curved ramp**, in that order. The
scene and offsets stay fixed and only the ramp changes. Look first at the vertical
bands in the error map, then at the residual after correction. Select **Calibrate
with a bright flat field** to check whether the residual shrinks only near the
calibration brightness.

<div data-mb-component="column-stripes">

![Interactive diagram of two-dimensional column banding, reference output, and calibration residuals](figures/experiments/column-stripes/fallback.svg)

*Interactive diagram. A 48 × 32 pixel image has fixed column offsets. The outputs
with and without offsets are shown side by side. Error maps before and after
calibration use the same linear grayscale from −8 to +8 DN. Playing through the
rows moves the inspection marker over the same images. With the default curved
ramp, the image-wide rms error falls from about 2.542 DN to 0.738 DN, and the
residual still varies with signal level.*

</div>

For a linear ramp with whole-code offsets and no clipping, subtraction can remove
each column's fixed code difference entirely. With a curved ramp, the residual in
one column varies with brightness. A bright flat field changes the signal level used
for calibration and corrects the response locally around that level. If the input is
uniform and equals the calibration signal, the residual in this noiseless model
should be zero. This is a direct check on the calculation.

The reported measure is $\sqrt{\sum_{y,j}r_{y,j}^2/(48\times32)}$, with the residual
mean included. Pixels beyond the range of the error display are counted separately,
and the rms still uses the original code differences. Input clipping has its own
count because subtracting the column offsets cannot recover the clipped information.
Chapter 4 treats the random error from a finite set of noisy calibration frames.
When the bit depth changes here, the pedestal stays at 16 ideal LSBs and the offset
amplitudes are also specified in LSBs, so their absolute voltages can change.

## 3.6 The Cost of Faster Readout

Higher frame rates typically require shorter row times, more ADC parallelism, more
interface bandwidth, or lower bit depth. Increasing circuit bandwidth can raise
integrated noise, and shortening the conversion limits multiple sampling. More column
ADCs, stacked logic, and on-chip buffering can ease these trade-offs, depending on
the circuit. To compare fast and slow modes on a sensor, check the bit depth, gain,
sampling scheme, and measured noise in both modes.

More precisely, let $S_v(f)$ be the two-sided voltage noise power spectral density
at a node and $H(f)$ the equivalent linear transfer function from that node to the
sampled value. The node contributes a variance of

$$
\sigma_v^2=\int_{-\infty}^{\infty}|H(f)|^2S_v(f)\,df.      \tag{3.6}
$$

Correlated double sampling is one use of this integral. If the two samples are
separated by $\tau$ and each has the same aperture response $H_0(f)$, the response of
their difference is

$$
H_\mathrm{CDS}(f)=H_0(f)(1-e^{-2\pi i f\tau}),\qquad
|H_\mathrm{CDS}(f)|^2=4|H_0(f)|^2\sin^2(\pi f\tau).       \tag{3.6a}
$$

The second equation follows from $|1-e^{-i\phi}|^2=2-2\cos\phi$. The differencing factor
approaches zero near zero frequency, which explains the suppression of slowly varying
shared offsets. Higher-frequency noise can still contribute when it is uncorrelated
between samples. Changing the row time can change the sampling interval and the sampling
aperture, so the read noise depends on the full frequency response.

### Sample Spacing and the Frequency Response of the Difference

Overlaying the waveforms for the two samples shows when subtraction cancels a component
and when it adds their amplitudes. Let each sample be a rectangular time average of
width $w>0$. Then $|H_0(f)|=|\operatorname{sinc}(\pi fw)|$, where
$\operatorname{sinc}(x)=\sin x/x$. Suppose the input is a finite sum of independent
sinusoids with uniformly distributed initial phases. If sinusoid $k$ has time
variance $v_k$, Equation (3.6a) gives

$$
\sigma_\mathrm{CDS}^2
=\sum_k4v_k\operatorname{sinc}^2(\pi f_kw)\sin^2(\pi f_k\tau). \tag{3.6b}
$$

The same result follows from the two averaged samples $A,B$ using
$\operatorname{Var}(A-B)=2[\operatorname{Var}(A)-\operatorname{Cov}(A,B)]$.
Samples separated by a whole period cancel that frequency. Half a period puts the
samples in opposite phase, so the difference has twice the amplitude of one averaged
sample. CDS thus filters noise by frequency, with different attenuation at different
frequencies.

Compare **50 kHz · half period** with **50 kHz · full period**. Inspect the phase at
both sampling points and the rms of the difference. Then select **Average over one
period** to see the averaging within each sample suppress that frequency on its own.
Back in the mixed spectrum, setting the separation to zero cancels the shared noise
by subtracting samples from the same instant. For signal measurement, the samples
must represent two distinct times.

<div data-mb-component="cds-spectrum">

![Interactive comparison of the CDS sampling aperture, frequency response, and time-domain variance](figures/experiments/cds-spectrum/fallback.svg)

*Interactive diagram. The input contains 32 spectral lines from 10 to 320 kHz, with
30 μV rms noise. The sampling interval is 10 μs and the aperture is 2 μs. Frequency
weighting, sample covariance, and time-domain variance over a common period give
three ways to check the result.*

</div>

A 50 kHz component has a period of 20 μs, so the half-period and full-period
differences give different results. A finite sampling aperture also averages each
reading before subtraction. The mixed spectrum uses a finite set of random-phase
lines, and the low-frequency weighting option covers a specified frequency range.
For an actual device, measure the power spectral density and circuit bandwidth, then
integrate as in Equation (3.6). Chapter 2's 4T timeline shows when the signal is sampled.
The frequency response accounts for noise correlation between those samples.

### Checking Charge, Ramp Thresholds, and Column Calibration Separately

In the readout demonstration, fix the input electron count and change the analog or
digital gain. In the ramp demonstration, fix the voltage and compare the crossing time
with the clock edge at which the code latches. Finally, fix the column offsets and
compare subtraction of dark-frame codes with a linear ramp and a curved one. These
experiments trace the conversion from electrons to voltage, from time to code, and
from a voltage offset to a calibration residual.

The ramp here is monotonic, so every code can occur even as its width changes. Column
offsets persist from frame to frame. Extending the error calculation to comparator
delay, clock jitter, or metastability requires their timing distributions and the
corresponding latching rules.

## Exercises

<div data-mb-exercise="ex-3-1">

**Exercise 3.1.** A 12-bit ADC has a full-scale voltage of $1.2\ \mathrm V$. Calculate
the quantization step and the rms quantization noise under the white-noise model.

</div>

<div data-mb-exercise="ex-3-2">

**Exercise 3.2.** A RAW file has a black level of 512 DN and a white level of 15,360 DN.
The system gain is $0.4\ \mathrm{DN}/e^-$. Find the electron count that corresponds to
the usable digital span. If full well is $30\,000\ e^-$, which limit is reached first?

</div>

<div data-mb-exercise="ex-3-3">

**Exercise 3.3.** In Equation (3.5), let $\sigma_{R_1,e}=2\ e^-$ and
$\sigma_{R_2}/g_c=8\ e^-$. Calculate the input-referred read noise for $g_a=1,2,4,8$.

</div>

<div data-mb-exercise="ex-3-4">

**Exercise 3.4.** For a reset node at $T=300$ K with $C=10$ fF, use Equation (3.3)
to calculate the rms reset voltage noise and the equivalent noise in electrons.
Explain what else determines the camera read noise after CDS.

</div>

<div data-mb-exercise="ex-3-5">

**Exercise 3.5.** A single 50 kHz noise component has 30 μV rms at the input. Each
sample is a 2 μs rectangular time average. Calculate the rms noise of the difference
for sample separations of 10 μs and 20 μs. Explain why the former can exceed the noise
of one sample.

</div>
