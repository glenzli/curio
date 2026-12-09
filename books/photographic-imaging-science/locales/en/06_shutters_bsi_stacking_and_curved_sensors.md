# Chapter 6. Rolling and Global Shutters, Backside Illumination, Stacking, and Curved Sensors

Photograph a vertical bar moving quickly sideways with an electronic shutter set
to $1/4000$ s. Its edges can look sharp while the bar as a whole leans to one side.
Each row has a short exposure, but the camera takes longer to capture the full
image row by row. The previous chapters calculated the signal in a pixel over its
exposure window. For a moving scene, the timing of the windows from row to row
also matters. A global shutter synchronizes the pixel exposures to reduce this
distortion. Backside illumination and stacking address the physical arrangement
of light collection and readout circuits. Classify shutter timing by when the
rows start and stop integrating, and sensor structure by where light enters and
how the functions are distributed among wafers.

## 6.1 Exposure Windows and Readout Windows

Let the image-plane irradiance be $E(x,y,t)$ in W/m². Row $j$ begins exposure at
$t_j$ for a duration $T_e>0$. Its accumulated radiant exposure is

$$
H_j(x)=\int_{t_j}^{t_j+T_e}E(x,y_j,t)\,dt.                \tag{6.1}
$$

The resulting $H_j$ is measured in J/m².

**Definition 6.1 (Rolling shutter).** A rolling shutter has systematically
different row start times $t_j$, typically approximated by $t_j=t_0+j\Delta t$.
The difference between the start times of the first and last rows is the scan
time, often called the readout time. The exposure duration of any one row is
$T_e$.

**Definition 6.2 (Global shutter).** A global shutter starts and ends the effective
exposure windows of all pixels together within a specified tolerance. It then
stores the resulting charge or voltage for sequential readout. Once the
synchronized exposure ends, the data can still be read row by row.

The initial selection is R3, with the time marker near the middle of the rolling
exposure. Select **Short exposure** and move the time marker to see when the
selected row starts and ends. Then select **Long exposure** and compare the
widths of the windows. Finally select **Synchronize both exposures**.
The offset between rows disappears, and exposure duration remains under its
own control.

<div data-mb-component="shutter-timing">

![Figure 6.1 Exposure windows for rolling and global shutters](figures/numbered/06_shutter_timing.svg)

*Figure 6.1. Light bars show the full integration windows. Dark portions show
the parts that have elapsed at the current time. The rolling-shutter windows
are offset by row. A global shutter can transfer data row by row after integration,
so readout bandwidth and exposure synchronization are separate properties. In the
static diagram, the exposure is 4 ms per row and the orange line marks 8 ms.*

</div>

Both sides use the same time scale. Select a row and move the marker to check when
that row starts and ends and what the other rows are doing. Only the exposure
windows are synchronized on the global-shutter side. Calculate the subsequent
data transfer separately. The dark portion of each bar shows elapsed integration
time. It is proportional to accumulated charge only under constant illumination.

## 6.2 Geometric Distortion from a Rolling Shutter

Consider a straight vertical bar moving horizontally at image-plane speed $v$.
At time $t$ it is at $x(t)=x_0+vt$. Each row takes a uniform rectangular exposure
starting at $t_j=t_0+j\Delta t$. The recorded center of the bar in that row is

$$
\begin{aligned}
x_j&=\frac1{T_e}\int_{t_j}^{t_j+T_e}(x_0+vt)\,dt\\
&=x_0+v(t_0+j\Delta t+T_e/2).
\end{aligned}                                             \tag{6.2}
$$

The center shifts by $v\Delta t$ between adjacent rows, tilting the bar in the
image. The term $T_e/2$ moves the centers of all the rows together. Shortening
the exposure reduces blur within each row and leaves the tilt fixed. To reduce
the tilt, shorten the scan or sample simultaneously with a global shutter.

Compare **1/500 s** and **1/4000 s**. The motion trail within each row gets shorter
and the displacement between the first and last rows stays the same. Then choose
**Global exposure** to see the tilt disappear. Use the stationary surface on the
right to compare illumination banding for 10 ms and 15 ms windows at 100 Hz. This
panel shows an effect of changing illumination, while the left panel shows the
motion of the subject.

<div data-mb-component="shutter">

![Figure 6.2 A moving bar tilts because rows sample at different times](figures/numbered/06_rolling_skew.svg)

*Figure 6.2. The left shows the same vertical bar at 0, 6, and 12 ms. The right
assembles the exposures of seven rows into one frame. The brightness of each
band depends on the width of the bar and how far it moved during that row's
exposure. White dots mark the centers recorded in each row. Shortening exposure
reduces the blur. With different time centers across the rows, the bar still
tilts according to Equation (6.2).*

</div>

The bar has finite width and each row records an average over its whole
exposure window, giving both within-row blur and tilt across rows. During
playback, rows appear as they finish exposing. Set the scan time to zero to
form the image in all rows at once. The panel on the right shows how periodic
illumination produces bands on a stationary uniform surface, as calculated below.

**Example 6.3 (Scan time and skew).** An image has 2,160 rows with a start-time
difference of $8\ \mu\mathrm s$ between adjacent rows. The difference between
the start times of the first and last rows is

$$
T_\mathrm{scan}=(2160-1)\times8\ \mu\mathrm s
=17.272\ \mathrm{ms}.
$$

If a subject moves horizontally across the sensor grid at $12\,000$ pixels/s,
the recorded position changes by $12\,000\times0.017272\approx207.3$ pixels from
the first row to the last. Shortening the exposure per row from $1/500$ s to
$1/4000$ s reduces the length of the bar's blur in each row. The displacement
between first and last rows stays at about 207 pixels. At fixed subject velocity
it changes only with the row period or the number of rows scanned.

Periodic illumination also interacts with $t_j$. Let the illumination be
$E(t)=E_0[1+\beta\cos(2\pi f_m t)]$, with $0\le\beta\le1$ and $f_m>0$.
Integrate over a row's window and divide by $T_e$. The sine difference
identity gives the row's mean irradiance.

$$
\bar E_j=E_0\left[1+\beta\,
\frac{\sin(\pi f_mT_e)}{\pi f_mT_e}
\cos\bigl(2\pi f_m(t_j+T_e/2)\bigr)\right].              \tag{6.2a}
$$

The cosine phase changes with row number, creating bands. Exposure duration
changes their amplitude through the sinc factor. An exposure spanning an integer
number of modulation periods averages the ideal sinusoidal term to zero. At
100 Hz, for example, 10 ms covers one complete period. An exposure of 1 ms covers
one-tenth of a period and retains about 98.4% of the original amplitude. This
explains why flicker is often more visible with a short exposure. Real LEDs can
have several modulation frequencies, pulse-width modulation, or waveforms that
vary with brightness. Measure the light over time and use the result in
Equation (6.1).

The sinc factor can be negative. The cosine term then flips phase relative to
the instantaneous illumination at the center of the exposure. At 100 Hz and
15 ms, for instance, the factor is about −0.212. The demonstration's
**Modulation amplitude retained** readout gives its absolute value, 21.2%,
while the image shows the bright and dark bands in their reversed positions.

### Rolling-Shutter Distortion of Rotating Blades

A rotating object has different image-plane velocities at different positions.
Model a rigid rotor with angular velocity $\omega$, initial phase $\phi_0$,
and resting shape $F(x,y)$. Row $j$ records the time average obtained by rotating
each sample point back to the rotor's reference orientation.

$$
I_j(x)=\frac1{T_e}\int_{t_j}^{t_j+T_e}
F\!\left(R_{-(\phi_0+\omega t)}(x,y_j)\right)dt.        \tag{6.2b}
$$

Here $R_\alpha$ is the plane rotation matrix. The blades remain rigid
throughout the integral. Each row captures a different range of angles, and
assembling the rows bends the appearance of the blades.

The demonstration starts at 20 revolutions per second and an 18 ms scan time.
First select **Shorten to 0.25 ms** to narrow the motion trails while the
apparent bending persists. Then choose **Simultaneous global exposure** and
compare the two images. Reverse the rotation to check the direction of the
bend. **Stationary reference** makes every time window see the rotor in the
same position.

<div data-mb-component="rotating-shutter">

![Interactive diagram of time integration for rotating blades under rolling and global exposure](figures/experiments/rotating-shutter/fallback.svg)

*Interactive diagram. Each row of an 80 × 80 pixel rotor is integrated exactly
over its specified window. The view shows the instantaneous rotor, rolling
exposure, global exposure beginning at the first row's start time, and their
difference. All signal images share a white level.*

</div>

Pause with the frame fully exposed and shorten the exposure per row. The
blades narrow, but the image assembled from the rows still looks bent. Set
the start-time difference between the first and last rows to zero and the two
exposure paths should agree pixel for pixel. At 20 revolutions per second and
a 20 ms difference between first and last rows, the angle spans 144° across
rows. A 0.5 ms exposure averages over just 3.6° per row. A rotor with equally
spaced blades also has rotational symmetry, so one distorted image usually
allows more than one rotation speed.

### PWM Illumination and the Synchronization Window for a Single Flash

The sinusoidal model shows how time averaging attenuates modulation. LEDs also
often alternate between on and off using pulse-width modulation (PWM). For
rectangular pulses, integrate the illumination over the whole exposure as in
Equation (6.1). The state of the lamp at the midpoint gives only one sample of
that window.

Let the period be $P>0$, the duty cycle $0<d\le1$, and the $k$th on interval
$[\phi+kP,\phi+(k+d)P)$ for $k\in\mathbb Z$. Fix the time-averaged irradiance
at $\bar E>0$. The irradiance is then $\bar E/d$ while the lamp is on and
zero while it is off. Changing the duty cycle keeps the radiant exposure per
period fixed in this comparison. If peak irradiance is held fixed, the
time-averaged irradiance instead varies with $d$. Define

$$
\begin{aligned}
n(t)&=\left\lfloor\frac{t-\phi}{P}\right\rfloor,\qquad
r(t)=t-\phi-Pn(t)\in[0,P),\\
A(t)&=dP\,n(t)+\min\{r(t),dP\}.
\end{aligned}                                               \tag{6.2c}
$$

$A$ has units of time. Its slope is one during an on interval and zero
during an off interval. The radiant exposure received by a row is therefore

$$
H_{j,\mathrm{PWM}}
=\frac{\bar E}{d}\,[A(t_j+T_e)-A(t_j)].                    \tag{6.2d}
$$

The formula counts complete periods and the remaining on time. It works when
the window crosses a period boundary and when $\phi$ is negative. If $T_e=nP$
for a positive integer $n$, the difference is always $ndP$ and every row
receives $H_j=\bar E T_e$, regardless of its start time and phase. A global
shutter makes all rows sample the same interval. A short interval can fall
entirely in the off portion and darken the whole frame.

For a single flash, there is one finite illumination interval. Let the first row
start at zero, the last row at $T_\mathrm{scan}\ge0$, and every row expose
for $T_e$. The intersection of the exposure windows is the interval in which
all rows integrate together. The latest start is $T_\mathrm{scan}$ and the
earliest end is $T_e$, giving a length of

$$
T_\mathrm{common}=\max(T_e-T_\mathrm{scan},0).             \tag{6.2e}
$$

This is the interval from the start of the last row's exposure to the end of
the first row's exposure, called the
[Flash Window in Basler's documentation](https://docs.baslerweb.com/line-source#flash-window).
If $T_e=T_\mathrm{scan}$, the intersection consists of a single instant, with zero
duration. A finite flash takes more time than this.

Suppose the flash starts at $t_f$, lasts $\delta>0$, and emits uniformly
throughout that time. If it provides total radiant exposure $H_f$ at the
image plane, its peak irradiance is $H_f/\delta$. The contribution to row $j$
is

$$
\begin{aligned}
\ell_j&=\max\{0,\min(t_j+T_e,t_f+\delta)-\max(t_j,t_f)\},\\
H_{j,\mathrm{flash}}&=\frac{H_f}{\delta}\ell_j.
\end{aligned}                                               \tag{6.2f}
$$

This is the overlap of two rectangular time intervals multiplied by the
irradiance. Every row receives the whole flash if $T_\mathrm{scan}\le t_f$
and $t_f+\delta\le T_e$. The entire flash must fit within the common window.
With constant ambient irradiance $E_a$, the row's total exposure is
$E_aT_e+H_{j,\mathrm{flash}}$. With flash output fixed, shortening the shutter
time reduces only the ambient component as long as the flash still fits.
Once the window cuts off the tail of the flash, its contribution falls too.

The default PWM setting is 100 Hz with a 25% duty cycle. Each row exposes for
2 ms, and the first and last start times are 8 ms apart. Select **PWM · set only duty
cycle to 10%** to check that the peak rises and the time average stays fixed.
Then select **PWM · set exposure to one full period** and see each row's normalized
radiant exposure return to one. **PWM · zero scan time only** changes just the
scan time from its baseline value. The bands disappear, and the whole frame
can still have a value other than one.

<div data-mb-component="light-timing">

![Interactive diagram of the exact overlaps between PWM or a single flash and the exposure windows of individual rows](figures/experiments/light-timing/fallback.svg)

*Interactive diagram. In the upper panel, bar height just marks the intervals
when the source emits. Colored segments show where those intervals overlap
each row's window. The lower vertical axis gives $H_j/(\bar E T_e)$ and the
dashed line at one marks constant illumination. Single-flash mode uses
reference irradiance $E_\mathrm{ref}$ and a fixed flash contribution of
$8E_\mathrm{ref}\,\mathrm{ms}$. Ambient light is added separately.*

</div>

Next select **Single flash fits in common window**. With $T_\mathrm{scan}=8$
ms and $T_e=12$ ms, the common window spans 8–12 ms. Every row receives the
whole 8.5–9.5 ms flash. At $E_a=0.2E_\mathrm{ref}$, the ambient contribution
per row is $2.4E_\mathrm{ref}\,\mathrm{ms}$, giving a total exposure of
$10.4E_\mathrm{ref}\,\mathrm{ms}$. Move only the flash to 11.5–12.5 ms. The first
row receives half of it while the last row still receives it in full, for
respective total exposures of 6.4 and $10.4E_\mathrm{ref}\,\mathrm{ms}$. The
selected row, curve marker, and readout refer to the same row, so you can
check each value using Equation (6.2f). Return to the fully synchronized preset
and shorten the exposure to 2 ms. The common window is gone and the same
short flash can illuminate only some rows. Moving the flash and shortening
the exposure are separate comparisons with the fully synchronized preset.

A mechanical focal-plane shutter has the same timing issue when its two
curtains form a slit. The slit sweeps over the focal plane, opening a short
window at each position in turn. A single brief flash can overlap only
some of them. High-speed sync (HSS/FP) keeps the light active over the
curtain travel, often using a rapid pulse train of the kind described in
[Nikon's guide to high-speed sync](https://www.nikonusa.com/learn-and-explore/c/tips-and-techniques/high-speed-sync-a-flash-technique-to-add-a-pro-touch-to-your-photographs).
For an ideal train of equal rectangular pulses with a strict period and an
envelope that covers every row window, Equation (6.2d) gives the row averages.
The result approaches continuous illumination when the windows each span many
periods. For shorter intervals or near the edges of the pulse train, integrate
over each window. Use equipment documentation for actual pulse shapes, output,
and trigger tolerances. [Canon's high-speed sync instructions](https://cam.start.canon/en/A014/manual/html/UG-02_Advanced_Flash_0050.html)
also note that effective flash output varies with shutter speed. The PWM model
at fixed mean irradiance isolates timing. Estimating a particular flash unit's
range or energy efficiency requires additional output data.

## 6.3 Global-Shutter Pixel Structure and Image Quality Trade-Offs

Global-shutter pixels must store all the pixel signals temporarily at the
end of exposure and shield them from light during readout. The extra storage
nodes, transfer gates, and shielding take up area and can introduce parasitic
capacitance, dark current, light leakage, and extra transfer noise. In small
frontside-illuminated pixels, these structures can reduce the photodiode fill
factor. After global transfer, the last pixels to be read can spend almost a
frame period waiting on their storage nodes. If a node remains photosensitive,
it accumulates extra signal during that wait, producing a parasitic light
response. A design needs to collect light efficiently at the PPD during
exposure and keep light away from the storage node during readout.

Backside illumination and stacking can ease the competition for area. The
photosensitive layer receives light from the back, giving transistors and
storage room on the other side or on a separate wafer. Sony Pregius S is an
industrial example combining backside illumination, stacking, and a global
shutter. Its dynamic range still depends on measured full-well capacity, read
noise, and parasitic light response.

A mechanical focal-plane shutter can produce a rolling time offset too, as
the slit exposes different positions at different times. A global shutter can
end integration across the entire focal plane simultaneously without a moving
slit, which permits flash synchronization at high shutter speeds. The usable
synchronization range still depends on trigger delay, flash duration, and the
camera interface.

## 6.4 Frontside and Backside Illumination, Microlenses, and DTI

**Definition 6.4 (Frontside and backside illumination).** In a
frontside-illuminated (FSI) sensor, light approaches the photosensitive silicon
through the side with the wiring and transistors. In a backside-illuminated (BSI)
sensor, the wafer is thinned and light enters from the back of the silicon,
bypassing the frontside metal layers.

Backside illumination often improves the effective fill factor and acceptance
of oblique rays in small pixels. The effect on QE depends on wavelength and
on the wafer thickness, backside passivation, reflection, absorption depth,
and crosstalk. A microlens directs light from a wider area above the pixel into
its active region. It changes the optical collection efficiency and the
angular response while the geometric pixel pitch stays fixed.

Deep trench isolation (DTI) creates optical and electrical boundaries
between pixels and reduces lateral travel of photons or carriers into
neighboring pixels. It can reduce crosstalk and improve high-frequency MTF.
The trenches occupy area and can also affect full-well capacity and process
stress. Hamamatsu's BSI qCMOS documentation provides an example cross section
in which BSI, DTI, and microlenses work together.

## 6.5 Stacking the Pixel and Logic Layers

**Definition 6.5 (Stacked CMOS).** In a stacked CMOS sensor, the pixel or
photodiode layer and the processing logic layer are fabricated separately
and joined by wafer bonding, through-silicon vias, or dense interconnects.
Connections may be made at the periphery, by column, or nearly at pixel
level.

![Figure 6.3 Layer structures for FSI, BSI, and stacked logic](figures/numbered/06_sensor_structures.svg)

*Figure 6.3. The example uses color pixels with a microlens and a CFA. In
FSI, light passes through the wiring layer before reaching the photosensitive
silicon. In BSI, light enters through the back of the silicon. The arrangement
on the right adds a separate logic wafer. Dashed orange lines show incoming
light, and solid blue lines show the electrical signal after photoconversion.
The bracket on the right marks the extent of the pixel wafer. Layer spacing
is chosen for readability. Read noise, dynamic range, and scan time need
separate measurements.*

Moving logic to a separate wafer can provide

- More or faster column ADCs.
- On-chip buffering, for fast capture followed by slower output.
- Processing logic for phase detection, HDR, or neural networks.
- The option to use a different fabrication process for the pixel layer.

The trade-offs include bonding yield, power consumption, heat density, cost,
and interconnect complexity. Partial stacking separates only some of the
high-speed circuitry. “Partially stacked” and “fully stacked” are product
terms with no common standard definition. Check the chip cross section and
readout data.

Select **Expand layers**. Follow the same light path to see the order of the
wiring layer and photosensitive silicon, then follow the electrical signal
to the logic layer. Collapsing or expanding changes the displayed layer
spacing. Evaluating QE or read noise still requires the device parameters
introduced in Chapters 2 and 4.

<div data-mb-component="sensor-stack">

![Interactive diagram of functional layers and their sequence in FSI, BSI, and stacked sensors](figures/experiments/sensor-stack/fallback.svg)

*Interactive diagram. The functional layers illustrate FSI, BSI, and
stacked logic. The orange path ends at the photosensitive silicon. The blue
path shows the electrical signal after photoconversion. The stacked example
has two functional wafers, one for pixels and one for logic. The support,
color filters, and bonding interface are outside that count. The gaps in the
illustration are for display.*

</div>

With the layers expanded, check whether light crosses the frontside wiring
layer before entering the silicon and whether signal processing has a
separate functional wafer. The first determines whether illumination is
frontside or backside. The second distinguishes on-wafer circuitry from
a stacked logic wafer. These are independent dimensions, and the diagram
shows three common combinations. FSI wiring has openings through which
light can pass. BSI keeps the circuits at the front and admits light
from the opposite side.

Playback first shows incoming light and the photosensitive node, then the
pixel circuit and logic interconnect. The illustrated electrical path groups
charge transfer, voltage conversion, ADC, and digital data transfer into
one functional link. The layer order and connections are checked against
independent references. Sony's 2012 announcement of its stacked sensor
and the Pregius S cross section provide concrete examples. Determining
quantum efficiency, full-well capacity, read noise, or scan speed requires
parameters and measurements for the device in question.

## 6.6 Curved Sensors and Field Curvature

Image small points of light in a common object plane. Move the receiving
surface along the optical axis to find the sharpest point image at each
image height. If the best-focus locations form a curved surface, the lens
exhibits field curvature. Fine lines in different orientations can also
come into focus at different axial positions, giving two directional focus
surfaces. Chapter 13 explores this effect, astigmatism.

The Petzval sum expresses the contribution to field curvature in terms
of the individual refracting surfaces. For surface $j$, one common sign
convention gives

$$
\mathcal P=\sum_j
\frac{n_{j+1}-n_j}{n_j n_{j+1}R_j}.                      \tag{6.3}
$$

![Figure 6.4 A flat sensor and a curved best-focus surface](figures/numbered/06_curved_sensor.svg)

*Figure 6.4. The flat sensor lies at the on-axis focus. The off-axis rays
in this example cross their focus before reaching the flat sensor, where
the bundle has a finite width. A curved sensor that follows the best-focus
locus can intercept the bundles where they converge. The panel on the
right compares widths on the same longitudinal scale and uses color to
identify image height. The focus locus is shown schematically as a
parabola. Actual sensor curvature must be matched to the field curvature
and the two principal sections of astigmatism in the lens.*

The sign depends on the conventions for radius and direction of propagation.
The actual best-focus surface also depends on astigmatism. A flat sensor
can require extra lens elements and a different balance of aberrations to
flatten the field.

A sensor curved to a sphere near the best-focus surface can give the lens
designer more freedom to improve edge sharpness, relative illumination, or
lens size. In 2017, Guenter and colleagues formed thinned commercial CMOS
sensors pneumatically into precise curved surfaces and retained their
functionality. This demonstrated a fabrication technique whose optical
benefits depend on pairing the sensor with a suitable lens.

Match the curvature to the specific lens design. In an interchangeable-lens
system, field curvature and astigmatism vary from one lens to another. Fixed
sensor curvature can help one lens and hurt another. Wafer stress, packaging,
thermal cycling, yield, and calibration are also more complicated than with
a flat chip. A curved sensor can change light collection and imaging
indirectly through the optical designs it makes possible. Individual
photons retain their energy.

**Example 6.6 (Comparing sensor structures and measured performance).** Sensor
A uses BSI and a rolling shutter, with a measured scan time of 8 ms and read
noise of $2.0\ e^-$. Sensor B uses stacked BSI and a global shutter, with
synchronized exposure and read noise of $3.2\ e^-$. The structure tells us
that B exposes its pixels together more closely and has a separate logic
layer. The measured read noise is lower for A, and A's 8 ms offset between
first and last rows remains. Compare timing, read noise, full-well capacity,
and quantum efficiency as separate measurements.

### Matching Sensor Curvature to Two Directional Focus Surfaces

Use two specified synthetic focus surfaces. Let image-field coordinates be
$x,y\in[-1,1]$, with $u=(x^2+y^2)/2$. The best-focus surfaces in the two
directions are $z_\pm=(C\pm A)u+t_xx+t_yy$, and the sensor surface is
$z_0+Ku$. Use μm for lengths. $C$ sets the mean field curvature at the
corners, $2A$ is the separation of the two directional foci there, and
$t_x,t_y$ describe tilt. Changing $K$ can match the mean curvature while
$z_+$ and $z_-$ stay distinct.

Initially there is no additional tilt or observation noise, and the two
corner focus positions are 45 and 75 μm. Choose **Match mean curvature**,
which changes only the sensor sag from 0 to 60 μm. Observe one positive
and one negative defocus value. Then set the half-separation to zero to
see when the curvature match brings both directions into focus at once.

<div data-mb-component="focus-survey">

![Interactive diagram of two directional focus surfaces, sensor curvature, and focus bracketing at the four corners](figures/experiments/focus-survey/fallback.svg)

*Interactive diagram. The mean corner focus is +60 μm, with the two
directions offset by ±15 μm. The sensor initially lies flat. Local MTF
follows the specified Gaussian blur model. Focus bracketing uses
measurements at 5 μm increments and shows the known focus positions
separately. The surfaces are synthetic.*

</div>

Let the local defocus be $\Delta z=z_0+Ku-z_\pm$, and use
$\sigma^2=(1.8\ \mu\mathrm m)^2+(0.08\Delta z)^2$ to define the
Gaussian widths for the two directions. Their Fourier transforms give the
MTFs. The readouts at each point depend on the distances from the sensor
surface to both focus surfaces. Setting $K$ to $C$ reduces defocus from
mean field curvature and leaves the directional separation set by $2A$.
Chapter 17 uses this demonstration to distinguish a common focus setting,
the individual best-focus positions, and the effects of remounting.

## Exercises

<div data-mb-exercise="ex-6-1">

**Exercise 6.1.** A camera has 3,000 rows with a start-time difference of
$10\ \mu\mathrm s$ between adjacent rows. Calculate the difference between
the exposure start times of the first and last rows. For a subject
moving at $5000$ pixels/s in the image plane, how many pixels separate
its recorded positions in those rows?

</div>

<div data-mb-exercise="ex-6-2">

**Exercise 6.2.** Explain why an electronic shutter can be a rolling
shutter and why a mechanical shutter can also produce focal-plane scan
distortion.

</div>

<div data-mb-exercise="ex-6-3">

**Exercise 6.3.** For BSI, stacking, and a global shutter, state the
structural or timing characteristic each specifies directly. For each one,
identify a performance measure that needs additional information.

</div>

<div data-mb-exercise="ex-6-4">

**Exercise 6.4.** In the curved focus surface experiment, set $C=60$ μm,
$A=15$ μm, and global focus $z_0=0$, with no tilt. Turn off observation
noise and hold the mounting trial at 1. Predict the two directional
focus positions at the corner $u=1$ and their signed defocus values for a
flat sensor $K=0$. Then change only the sensor sag to $K=60$ μm. Check
the focus surface diagram and explain why matching the mean curvature leaves
defocus in both directions. For a static reading, use the formulas for
$z_\pm$ and $\Delta z$.

</div>

<div data-mb-exercise="ex-6-5">

**Exercise 6.5.** A rotor spins at 20 revolutions per second. The start times
of the first and last rows are 20 ms apart and each row exposes for 0.5 ms.
Calculate the angle spanned across the rows and the angle averaged over
within a row. Which quantity changes if the exposure is shortened to 0.125 ms?

</div>

<div data-mb-exercise="ex-6-6">

**Exercise 6.6.** A stationary uniform surface is lit by square-pulse PWM at
100 Hz and 25% duty cycle. The time-averaged irradiance is fixed at
$\bar E$, and the first on interval is 0–2.5 ms. Exposure is 2 ms per row
and the first and last rows start 8 ms apart. Calculate the radiant
exposure of each of those two rows, then repeat the calculation changing
only the exposure time to 10 ms.

Now use single-flash mode. The first and last rows still start 8 ms apart
and each row exposes for 12 ms. The ambient irradiance is
$0.2E_\mathrm{ref}$, and the flash delivers $8E_\mathrm{ref}\,\mathrm{ms}$
over 1 ms. Find the common window for the full frame and the total radiant
exposures of the first and last rows for a flash at 8.5–9.5 ms and at
11.5–12.5 ms. Check your results against the corresponding presets or
Equations (6.2d)–(6.2f) and explain why the two types of illumination
are normalized differently.

</div>
