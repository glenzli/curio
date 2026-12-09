# Chapter 9. Gamma, Log, Exposure Index, and Display Transforms

Put a correctly exposed Log image directly on a display and the blacks look raised and the midtones flat. The intended display transform gives the image a usable tonal balance. The initial look comes from the allocation of code values. Log fits a broad range of linear input into a finite bit depth, and decoding and the display transform determine how that range appears on screen. Comparing encodings requires looking at codes per stop, quantization error, and the number of stops from middle gray to clipping.

## 9.1 Shadow Precision in Linear Encoding

For a linear signal $x\in[0,1]$, uniform $b$-bit quantization has a step size of about $\Delta_x=1/(2^b-1)$. For $x>0$, the relative spacing of adjacent codes is

$$
\frac{\Delta_x}{x}.
$$

A code step therefore accounts for a larger fraction of the signal in the shadows. With nearest-code rounding and no clipping, the absolute quantization error is at most $\Delta_x/2$. At $x=0$, use absolute error because relative error is undefined.

When an encoding has to span many stops, the darkest usable signals may occupy only a few linear codes. Higher bit depth can help. Nonlinear encoding redistributes the codes according to perceptual or postproduction needs. Linear encoding also preserves RAW data well at sufficient bit depth. What matters is the size of the quantization step relative to sensor noise. For example, with a full scale of 64,000 electrons and 14-bit linear encoding, one code represents about 3.91 electrons, and the uniform-error model gives an RMS quantization error of about 1.13 electrons. Such quantization has little effect with read noise of 10 electrons. At 1 electron of read noise, it belongs in the noise budget.

A gamma power law has the form

$$
v=x^{1/\gamma},\qquad \gamma>1.                            \tag{9.1}
$$

Its derivative is larger in the shadows, allocating more codes to lower linear signals. Standard video opto-electronic transfer functions (OETFs) often use a piecewise curve with a linear segment near zero to avoid an infinite slope.

## 9.2 Log Encoding Gives Stops Approximately Equal Code Width

An idealized Log function is

$$
v=a\log_2 x+b,\qquad x>0.                                 \tag{9.2}
$$

Increasing the exposure by one stop, so that $x\mapsto2x$, gives

$$
v(2x)-v(x)=a.
$$

Each stop spans the same code width. Real curves have to handle zero and negative values after black-level correction. They typically use a linear toe in the shadows and clip at the upper limit of the encoding container. The ARRI LogC4 hardware formula uses a shifted $\log_2$ with constants specified for 12-bit encoding and the ALEV4 signal range.

Consider a piecewise curve to examine encoding near zero.

$$
f(x)=
\begin{cases}
mx+c, & x\le x_t,\\
a\log_2(x+s)+b, & x>x_t,
\end{cases}
\qquad a>0,\ s>0,\ x_t+s>0.                               \tag{9.3}
$$

Continuity of the function and its first derivative at the join requires

$$
m=\frac{a}{(x_t+s)\ln2},
\qquad
c=a\log_2(x_t+s)+b-mx_t.                                  \tag{9.4}
$$

**Proof.** The logarithmic branch has derivative $a/[(x+s)\ln2]$. Set it equal to the linear branch's derivative $m$ at $x_t$ to obtain the first equation. Equating the two function values there gives the second. $\square$

The toe uses a finite slope through zero and through small negative values after black-level subtraction, avoiding the divergence of the ideal logarithm at zero. In Eq. (9.3), $x,s,x_t$ are normalized by the same reference signal, so the logarithm has a dimensionless argument. Consult the manufacturer's specification for the actual curve constants, allowable inputs, and valid code range. The finite code range constrains the linear segment as well.

Compare **8-Bit Shadows** and **12-Bit Shadows**, looking at code spacing and decoding error for the same input. The plot marker follows the probe along a fixed encoding curve. Then choose **Input Above the White Point** and verify that all three encodings collapse inputs above white. This limit applies separately from how the codes are distributed across stops.

<div data-mb-component="encoding">

![Figure 9.1. Linear, gamma, and Log encoding curves](figures/numbered/09_transfer_curves.svg)

*Figure 9.1. The three curves redistribute codes while preserving the electron count that precedes encoding. A steeper slope gives more codes to a small input change and also amplifies any noise already present there.*

</div>

The demonstration uses the model Log curve in Eq. (9.3) with $x_t=s=2^{-12}$, mapping zero input to zero and the white point to the top of the code range. It encodes and quantizes a shadow gradient, decodes it back to linear, then raises all versions by six stops before the display transform. This procedure exposes the error due to finite bit depth. Move the probe above the white point and all three encodings store the clipped value. An encoding function cannot recover highlights that were lost before it was applied.

**Example 9.1 (Allocating codes across ten stops).** Map the ten stops from $2^{-10}$ to $1$ into a usable 10-bit interval about 900 codes wide. Ideal Log allocates about $900/10=90$ code steps per stop. If linear encoding uses the same span of 900 steps for the same input interval, its darkest stop is $[2^{-10},2^{-9}]$, with width $2^{-10}$. It occupies only $900\times2^{-10}/(1-2^{-10})=900/1023\approx0.88$ code steps. The brightest stop, $[1/2,1]$, occupies about 450.44. Figure 9.2 shows the same pattern across six stops. Code width measures a span on a continuous scale. The actual number of integer codes after rounding depends on the endpoints. Log improves relative precision at finite bit depth. Sensor noise still requires a separate calculation.

![Figure 9.2. Code allocation per stop in linear and Log encoding](figures/numbered/09_codes_per_stop.svg)

*Figure 9.2. Six adjacent stops occupy code widths in the ratio 1:2:4:8:16:32 under linear encoding. They have equal widths on the ideal logarithmic branch. Bar length is proportional to code width. The actual code counts also depend on black, white, and reserved codes.*

On the ideal logarithmic branch, let the quantization step be $\Delta_v$. Differentiating $x=2^{(v-b)/a}$ gives

$$
\frac{dx}{x}=\frac{\ln2}{a}\,dv.
$$

Approximating the quantization error as uniform over an interval of width $\Delta_v$ gives this first-order relative noise estimate.

$$
\frac{\sigma_{q,x}}x
\approx\frac{\ln2}{a}\frac{\Delta_v}{\sqrt{12}}.          \tag{9.5}
$$

It is approximately independent of exposure level in the ideal Log region. The 90 codes per stop in Example 9.1 give an RMS quantization error of $1/(90\sqrt{12})\approx0.00321$ stops, equivalent to about $0.222\%$ of the linear signal. This accounts only for encoding quantization. Sensor shot noise, read noise, compression errors, and color transforms lie outside the calculation. If a coarse linear ADC has already erased differences in the shadows, subsequent Log encoding cannot restore them. It can reduce further losses at the file quantization stage. Internal linear processing precision and final Log bit depth therefore need to be assessed separately.

## 9.3 Capture Dynamic Range Sets the Limit for Log

Let the usable linear sensor interval be $[x_{\min},x_{\max}]$. A monotone encoding $v=f(x)$ maps it to $[f(x_{\min}),f(x_{\max})]$. If $x>x_{\max}$ saturates at the sensor or ADC, every such input becomes the same clipped value. Any subsequent monotone function then returns one value for all those inputs.

**Proposition 9.2 (Encoding cannot reverse clipping).** If the capture mapping $c$ satisfies $c(x_1)=c(x_2)$ with $x_1\ne x_2$, then $f(c(x_1))=f(c(x_2))$ for any postprocessing function $f$.

**Proof.** Apply the same function $f$ to both sides of the equality. $\square$

When Log retains more highlights than a display-ready output, it is usually because the encoding has room for high linear signals that the display-ready output compresses or clips during tone mapping. Highlight headroom in the file depends on the camera pipeline. A “709” label alone tells you little about how many stops the file retains.

## 9.4 Log Modes and Minimum ISO

A camera can link Log to ISO in at least four ways. Check which applies to the model and mode.

1. The manufacturer sets a base EI at which the full sensor range maps into the Log container.
2. Log mode switches to a low-noise conversion gain or another readout mode.
3. The camera calls for metering at a higher EI, and therefore for less actual exposure, to leave more coding or highlight room above middle gray.
4. The ISO setting changes metadata and monitoring gain while keeping analog capture fixed.

A higher ISO in Log is thus camera-dependent. Suppose the camera moves from EI 400 to EI 800 and the photographer stops down by one stop as indicated by the meter, maintaining the middle-gray level in monitoring. The pixel receives half as many electrons. When shot noise dominates, shadow SNR falls by a factor of $1/\sqrt2$. The tradeoff is one more stop of physical highlight headroom above middle gray because scene values that previously filled the well now deliver one stop less light.

If the aperture and shutter stay fixed and only the EI metadata changes, electron counts and physical highlight headroom stay fixed. Monitoring and the decoded level of middle gray can still change. If the camera also switches to HCG, recalculate the read noise and clipping point.

## 9.5 Middle Gray, Exposure Normalization, and Range Allocation

Suppose the sensor has $D$ usable stops from the noise floor to saturation. Place middle gray $H$ stops below saturation, leaving $D-H$ stops below middle gray. An EI adjustment can redistribute a fixed range by changing $H$ with $D$ held constant.

For example, in a fixed sensor mode, suppose middle gray generates 1000 electrons and clipping occurs at 32,000 electrons. The headroom above middle gray is $\log_2(32000/1000)=5$ stops. Meter at one stop higher EI and reduce exposure by one stop. Middle gray falls to 500 electrons, leaving six stops above it. Sensor capacity stays fixed, and a brighter part of the scene relative to middle gray now falls within that capacity. Calculate middle-gray and shadow SNR using the reduced electron counts.

The [ARRI LogC4 specification, revised January 23, 2025](https://www.arri.com/resource/blob/278790/db65b86066de1f74852edb8f15acf082/2023-05-arri-logc4-specification-data.pdf) distinguishes the in-camera hardware encoding with EI gain from an EI-independent scene-linear decoding curve. Interpret a file using the curve defined for it. Different Log curves have different definitions. The model that holds total range $D$ fixed also requires the file encoding to accommodate the capture range without earlier clipping. ARRI's [2022 dynamic range white paper](https://www.arri.com/resource/blob/295460/e10ff8a5b3abf26c33f8754379b57442/2022-09-28-arri-dynamic-range-whitepaper-data.pdf) describes how the ALEXA 35 reaches a LogC4 encoding ceiling at EI settings above 3200. That constraint applies to the implementation in the document. The simple redistribution model has to be checked at each EI and camera mode.

![Figure 9.3. EI, middle gray, and a fixed sensor range](figures/numbered/09_ei_allocation.svg)

*Figure 9.3. At fixed total sensor range, the position of middle gray determines the number of stops above and below it. If changing EI also switches the readout mode, the new full-well and read-noise limits require a separate curve. The low-signal end is on the left. Reducing actual exposure at higher EI moves middle gray left and increases highlight headroom on the right.*

### EI Gain before Recording or before Monitoring

Use the fixed sensor from Chapter 5 with full-well capacity $Q=32000$ e$^-$ and a middle-gray reference of 1000 e$^-$. Let $\mu$ be the expected electron count at a point in the scene. Follow the mean signal to locate clipping without generating a noise image. Capture and reconstruction from 14-bit linear RAW give

$$
q=\min(\mu,Q),\qquad
c_R=\operatorname{round}\left(16383\frac qQ\right),\qquad
\widehat q=Q\frac{c_R}{16383}.                          \tag{9.5a}
$$

All these inputs are nonnegative. Chapters 3 and 10 discuss black level and negative noise excursions. Let $f$ be the normalized teaching Log curve from §9.2, with $x_t=s=2^{-12}$ and $f(0)=0,f(1)=1$. Clamp the input to the encoder to $[0,1]$. Let $r>0$ denote the EI gain before encoding and $g=2^{s_E}$ the overall multiplier relative to EI 800, where $s_E$ is the EI difference in stops. The file and monitoring pipeline gives

$$
c_L=\operatorname{round}\bigl[(2^b-1)f(r\widehat q/Q)\bigr],\qquad
x_D=f^{-1}\left(\frac{c_L}{2^b-1}\right),\qquad
d=\left[\operatorname{clamp}\left(0.18\frac{Qx_D}{1000}\frac gr,0,1\right)\right]^{1/2.2}.
                                                               \tag{9.5b}
$$

The fixed recording path takes $r=1$ and applies EI gain only after decoding for monitoring. The pre-encoding gain path takes $r=g$ and applies no further EI gain for monitoring. Without quantization or clipping, both produce a linear monitoring input of $0.18gq/1000$. When $g>1$, the pre-encoding gain path maps all inputs with $q\ge Q/g$ to the file white code. The fixed recording path can still preserve inputs up to the sensor white point. Ignoring finite code widths, the nominal electron ceiling of the file and its headroom above middle gray are

$$
Q_\mathrm{file}=\min(Q,Q/r),\qquad
H_\mathrm{file}=\log_2\frac{Q_\mathrm{file}}{\mu_G}.     \tag{9.5c}
$$

These follow by intersecting the conditions $q\le Q$ and $r q/Q\le1$. Finite ADC and Log code widths cause the uppermost half-code interval to round up to white early, so the continuous boundary does not provide an exact electron-by-electron threshold. The demonstration shows the half-code interval for the current file code and decodes its endpoints with $f^{-1}$ to account for finite bit depth.

Compare **EI 6400 · Fixed Recording Path** with **EI 6400 · Pre-Encoding Gain**. The exposure rule, EI, and scene probe are the same. Only the gain placement changes. Check the file white point, Log code, and decoded value, then follow the pipeline back to RAW. The two paths can match before quantization or clipping while recording different upper bounds in their files.

<div data-mb-component="ei-monitor">

![Interactive illustration of EI, actual exposure, fixed recording, and monitoring against ground truth](figures/experiments/ei-monitor/fallback.svg)

*Interactive illustration using the same experiment and static inputs as Chapter 5. The fixed recording path is metered at EI 1600, one stop below the reference exposure. The curves compare finite ADC and Log bit depths with an unquantized output that has the same clipping. Gray patches indicate where monitoring, file, or sensor values reach white. Playback highlights the processing stages using the same exposure throughout.*

</div>

For EI 6400 relative to 800, $g=8$. With actual exposure fixed, the middle-gray electron count and physical highlight headroom stay fixed. Multiplying by eight before encoding lowers the file's nominal ceiling to 4000 e$^-$. If the exposure is reduced by three stops according to the meter, middle gray produces 125 e$^-$ and physical headroom above it is eight stops. The pre-encoding gain path records only five of those stops. These figures use the Log curve defined here. ARRI LogC4 has separate specifications for hardware EI gain and fixed scene-linear decoding, and needs its own calculation.

The model display uses a gamma curve and a hard white point, without a tone shoulder or calibration to a real display. If the monitor shows white while detail is still present in the file, reducing display gain can reveal those codes again. Inputs already merged by the sensor or the file remain merged. The fixed engineering ratio of full-well capacity to 4-electron read noise also differs from the dynamic range based on SNR $=1$ when shot noise is included.

### Running Example of a White Preview from an Unclipped Recording

Return to the [recording at unity gain](00_preface_scope_and_measurement.md). In the mean-signal calculation, RAW code 1588 gives normalized $x=1588/16383\approx0.09693$. The model display signal is $x^{1/2.2}\approx0.3462$. This is an input to the display pipeline on its signal scale, before any calibration to screen luminance.

Apply a gain of 16 only in monitoring after decoding and clip to $[0,1]$. Since $16x\approx1.551>1$, the preview turns white and the RAW code stays 1588. With the same factor of sixteen as analog gain before the ADC, the ADC reaches its ceiling at 2000 electrons and the signal in the example clips in the recording. The two white previews can look identical even though the files preserve different information. State where the gain is applied when comparing the two.

## 9.6 LUTs, Display Transforms, and Rendering a Camera Image

Treating Log codes as display inputs usually produces incorrect tones and colors. A display transform can be broken into the following stages.

$$
\text{Log decoding}
\rightarrow\text{working gamut conversion}
\rightarrow\text{tone and look mapping}
\rightarrow\text{display encoding}.
$$

A one-dimensional LUT changes each channel independently. A three-dimensional LUT can represent a color transform that couples channels. A technical LUT converts from a known camera encoding to a working or display space. A creative LUT also applies a particular look. Calling a LUT an “official restoration” can conceal choices about exposure, white balance, the target display, and the viewing environment.

BT.2100 specifies two HDR systems, PQ and HLG. The PQ electro-optical transfer function maps signal values to absolute display luminance in cd/m². HLG starts with relative scene light, and the final display luminance also depends on the system transform and target peak luminance. Camera Log is primarily a capture and intermediate grading encoding. Converting to either HDR output requires the appropriate decoding, gamut conversion, and display transform. Changing a file tag alone leaves the signal values untouched.

### Highlight Compression and Clipping with an Explicit Shoulder

To fit larger linear values into the display range, choose $0<k<1$ and define a model tone shoulder.

$$
T_k(x)=\begin{cases}
x,&0\le x\le k,\\
k+(1-k)\left[1-e^{-(x-k)/(1-k)}\right],&x>k.
\end{cases}
$$

The two branches meet at $k$ with common value $k$ and common derivative 1, so the function is continuously differentiable. The upper branch has strictly positive derivative and approaches 1. For $k<y<1$, solving the exponential equation gives $T_k^{-1}(y)=k-(1-k)\ln[1-(y-k)/(1-k)]$. Before quantization this highlight compression is reversible. With finite display codes, a whole range of inputs rounds to one code, and the highest code has no unique finite inverse.

Choose **Preserve Highlight Detail**, keep the capture ceiling fixed, and drag only **Display Exposure**. Compare how the hard white point and the shoulder map the same inputs. Then choose **Capture Already Clipped** and check whether the two input values at the probe have already become indistinguishable. **Finite Codes Merge Highlights** uses both high gain and low bit depth. Vary bit depth separately to assess the effect of quantization.

<div data-mb-component="tone-map">

![Interactive illustration separating a continuous tone shoulder, finite display codes, and capture clipping](figures/experiments/tone-map/fallback.svg)

*Interactive illustration with a capture ceiling of 4, display exposure of 0 stops, and a shoulder starting at 0.6. This model quantizes linear display luminance before applying Gamma 2.2, and shows the continuous shoulder, finite codes, and a hard white point side by side. It illustrates those steps in isolation from any complete display standard.*

</div>

The capture stage takes $q=\min(x,Q)$, and the display stage applies its shoulder to $gq$. Varying display gain $g$ leaves the recorded $q$ unchanged. A display shoulder can preserve highlight differences that are still present in the file. It cannot separate inputs already merged at capture. Record the fusion range from Chapter 8, the file encoding range, and the display mapping separately.

### The Highlight Shoulder and White Point in the Same Scene

Apply the curves to an image to see whether the leaves outside a window and the folds in the curtains retain their tonal differences. The following demonstration uses the same still life by a window as Chapters 5 and 10. The current monitor view and a view reduced by three stops use the same file. Panel 6 draws a reference from the known input, bypassing capture clipping, recording clipping, and quantization while applying the same reduced monitoring exposure.

Choose **Bright Window Clips Only in Monitoring** and lower only the additional monitoring compensation. Watch the leaves outside become distinct again as the RAW and Log codes remain fixed. Restore the starting conditions, select **Preserve Detail with a Shoulder**, and check panel 4. Then use **Bright Window Clips in Recording** to see which file codes a shoulder cannot separate.

<div data-mb-component="capture-scene">

![Interactive illustration of capture, recording, and monitoring against unclipped ground truth for the same synthetic scene](figures/experiments/capture-scene/fallback.svg)

*Interactive illustration starting with a hard display white point. Switching to the shoulder leaves the file codes unchanged. Panels 5 and 6 use the same monitoring compensation and display mapping. The reference image comes from the known scene before clipping.*

</div>

White in the current monitor view can simply indicate values above the chosen display white point. A three-stop reduction may still leave some points outside the display range. Lower the additional monitoring compensation further if needed. When comparing the file with the ground-truth reference, examine the range where the display leaves both values unclipped. A shoulder changes the mapping of the inputs it receives. If two scene values have already become the same file code, any deterministic display function gives them the same output.

## Exercises

<div data-mb-exercise="ex-9-1">

**Exercise 9.1.** For Eq. (9.2), show that two signals separated by $n$ stops of exposure have a code-value difference of $na$.

</div>

<div data-mb-exercise="ex-9-2">

**Exercise 9.2.** A sensor has a total usable range of 14 stops, with 6 stops above middle gray. Adjusting the exposure index raises the headroom above middle gray to 8 stops while the total stays fixed. How many stops remain below middle gray? If this is accomplished by reducing actual exposure by two stops, what fraction of the original middle-gray SNR remains when shot noise dominates?

</div>

<div data-mb-exercise="ex-9-3">

**Exercise 9.3.** Explain the distinct problems addressed by Log, a wide color gamut, and 10-bit encoding.

</div>

<div data-mb-exercise="ex-9-4">

**Exercise 9.4.** In Eq. (9.3), set $a=0.18,s=0.01,x_t=0.01,b=1.20$. Find $m,c$ that make the curve continuously differentiable, and verify that the two branches agree at $x_t$.

</div>
