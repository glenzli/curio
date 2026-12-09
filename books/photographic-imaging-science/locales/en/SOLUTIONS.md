# Solutions to the Exercises

The solutions use the models and sign conventions stated in the questions. Each solution links back to its exercise. Measurements of real equipment also depend on the spectrum, temperature, readout mode, and processing chain.

## Chapter 1

<div data-mb-solution="ans-1-1" data-mb-for="ex-1-1">

**Solution 1.1.** Integrate over the uniformly illuminated cone of half-angle $\alpha$.

$$
E=L\int_0^{2\pi}\int_0^\alpha
\cos\theta\sin\theta\,d\theta\,d\phi
=2\pi L\frac{\sin^2\alpha}{2}
=\pi L\sin^2\alpha.
$$

</div>

<div data-mb-solution="ans-1-2" data-mb-for="ex-1-2">

**Solution 1.2.** The radiant exposure ratio is

$$
\frac{H_{5.6}}{H_2}=\left(\frac2{5.6}\right)^2
\approx0.1276,
$$

or about $1/7.84$ of the original exposure. The decrease in stops is

$$
2\log_2(5.6/2)\approx2.97,
$$

which is nominally three stops.

</div>

<div data-mb-solution="ans-1-3" data-mb-for="ex-1-3">

**Solution 1.3.** The pixel area is $A=36\times10^{-12}\ \mathrm m^2$ and the
energy received is

$$
AH=7.2\times10^{-16}\ \mathrm J.
$$

A 650 nm photon has energy

$$
\frac{hc}{\lambda}\approx3.056\times10^{-19}\ \mathrm J,
$$

giving a mean photon count of about $2356$ and a mean electron count of about
$0.60\times2356=1414\ e^-$.

</div>

## Chapter 2

<div data-mb-solution="ans-2-1" data-mb-for="ex-2-1">

**Solution 2.1.** Poisson thinning gives

$$
\mu_e=0.5\times10^4=5000\ e^-,
\qquad
\sigma_\mathrm{shot}=\sqrt{5000}\approx70.71\ e^-.
$$

The shot-noise-limited SNR is also $\sqrt{5000}\approx70.71$.

</div>

<div data-mb-solution="ans-2-2" data-mb-for="ex-2-2">

**Solution 2.2.** By $K=q/C_\mathrm{FD}$, reducing the capacitance to $1/4$ of its
original value quadruples the conversion gain. If the allowable voltage swing
$\Delta V$ is fixed, the maximum electron count is $N_{\max}=C_\mathrm{FD}\Delta V/q$,
so it falls to $1/4$ of its original value.

</div>

<div data-mb-solution="ans-2-3" data-mb-for="ex-2-3">

**Solution 2.3.** Write the noise terms as $X,Y$. The correlation coefficient is
$\rho=\operatorname{Cov}(X,Y)/\sigma^2$, so

$$
\operatorname{Var}(X-Y)
=\sigma^2+\sigma^2-2\operatorname{Cov}(X,Y)
=2\sigma^2(1-\rho).
$$

A perfectly correlated noise term with $\rho=1$ cancels upon subtraction. For
independent noise, $\rho=0$ and the variances add.

</div>

<div data-mb-solution="ans-2-4" data-mb-for="ex-2-4">

**Solution 2.4.** Equation (2.3) gives

$$
\mathcal R
=0.70\frac{(1.602176634\times10^{-19})(550\times10^{-9})}
{(6.62607015\times10^{-34})(2.99792458\times10^8)}
\approx0.3105\ \mathrm{A/W}.
$$

For the required absorption fraction, solve $1-e^{-\alpha d}=0.90$.

$$
d=\frac{-\ln0.10}{\alpha}=\frac{\ln10}{\alpha}.
$$

External quantum efficiency also includes reflection and carrier collection
losses. The value $0.70$ therefore cannot determine the silicon absorption
fraction by itself.

</div>

## Chapter 3

<div data-mb-solution="ans-3-1" data-mb-for="ex-3-1">

**Solution 3.1.** For the 12-bit ADC,

$$
\Delta=\frac{1.2}{4096}\ \mathrm V
\approx2.930\times10^{-4}\ \mathrm V
=293.0\ \mu\mathrm V.
$$

The uniform quantization model gives $\Delta/\sqrt{12}\approx84.6\ \mu\mathrm V$ rms.

</div>

<div data-mb-solution="ans-3-2" data-mb-for="ex-3-2">

**Solution 3.2.** Subtract the black level from the white level to get the usable
digital span.

$$
15360-512=14848\ \mathrm{DN},
$$

which corresponds to

$$
14848/0.4=37120\ e^-.
$$

The linear full-well capacity is $30000\ e^-$. The photodiode thus reaches its
limit first in this model.

</div>

<div data-mb-solution="ans-3-3" data-mb-for="ex-3-3">

**Solution 3.3.** The input-referred read noise is

$$
\sigma_r(a)=\sqrt{2^2+(8/a)^2}\ e^-.
$$

The four gain settings give

$$
\begin{array}{c|cccc}
a&1&2&4&8\\\hline
\sigma_r[e^-]&8.246&4.472&2.828&2.236
\end{array}
$$

The limit is $2\ e^-$. The benefit of further gain diminishes as the read noise
approaches this value.

</div>

<div data-mb-solution="ans-3-4" data-mb-for="ex-3-4">

**Solution 3.4.** Use $k_{\mathrm B}=1.380649\times10^{-23}$ J/K and
$q=1.602176634\times10^{-19}$ C.

$$
\sigma_V=\sqrt{\frac{k_{\mathrm B}T}{C}}
=\sqrt{\frac{1.380649\times10^{-23}\times300}{10^{-14}}}
\approx6.436\times10^{-4}\ \mathrm V.
$$

This is about $0.644$ mV. On the electron scale,

$$
\sigma_N=\frac{\sqrt{k_{\mathrm B}TC}}q
\approx40.17\ e^-.
$$

This is the thermal noise at the capacitance at reset. CDS can remove the part
of that reset shared by the samples before and after charge transfer. Camera
read noise after CDS also includes contributions from the source follower,
column circuit, sampling, and ADC. Using $40.17\ e^-$ for the final noise
would miss both the cancellation and those further contributions.

</div>

<div data-mb-solution="ans-3-5" data-mb-for="ex-3-5">

**Solution 3.5.** The fraction of amplitude retained by rectangular averaging is
$\operatorname{sinc}(\pi\times50\,000\times2\times10^{-6})\approx0.983632$.
A 10 μs separation is half a period, giving a difference noise of
$2\times30\times0.983632\approx59.018$ μV rms. A 20 μs separation is a full
period and the single-frequency component cancels exactly. At half a period,
the two samples have opposite phases, giving a negative covariance that
increases the variance of the difference.

</div>

## Chapter 4

<div data-mb-solution="ans-4-1" data-mb-for="ex-4-1">

**Solution 4.1.** The total variance is $100+4+3^2=113\ (e^-)^2$, so

$$
\mathrm{SNR}=\frac{100}{\sqrt{113}}\approx9.407,
$$

$$
20\log_{10}(9.407)\approx19.47\ \mathrm{dB}.
$$

</div>

<div data-mb-solution="ans-4-2" data-mb-for="ex-4-2">

**Solution 4.2.** Comparing the fit with $s_Y^2=g\bar Y+\sigma_{R_Y}^2$, we
find $g=0.5\ \mathrm{DN}/e^-$ and $\sigma_{R_Y}=3$ DN. The input-referred read
noise is

$$
\sigma_r=3/0.5=6\ e^-.
$$

This uses the stated assumption of negligible dark current and includes
quantization noise. With appreciable dark current, part of the intercept
would instead be due to dark current shot noise.

</div>

<div data-mb-solution="ans-4-3" data-mb-for="ex-4-3">

**Solution 4.3.** For a required SNR of $k$, solve for the lower limit $\mu_k$.

$$
\frac\mu{\sqrt{\mu+\sigma_r^2}}=k
\quad\Rightarrow\quad
\mu_k=\frac{k^2+\sqrt{k^4+4k^2\sigma_r^2}}2.
$$

Use $\sigma_r=1.6$. For $k=1$, $\mu_1\approx2.176\ e^-$ and the dynamic range is

$$
\log_2(32000/2.176)\approx13.844\ \text{stops}.
$$

For $k=2$, $\mu_2\approx5.774\ e^-$ and the dynamic range is about
$12.436$ stops.

</div>

<div data-mb-solution="ans-4-4" data-mb-for="ex-4-4">

**Solution 4.4.** Compare with $v=gm+\sigma_{R_Y}^2$ to obtain
$g=0.20\ \mathrm{DN}/e^-$. Dark current is negligible by assumption. Including
quantization, the digital read noise is $\sqrt4=2$ DN rms, so

$$
\sigma_{r,e}=\frac2{0.20}=10\ e^-.
$$

If the 12,000 DN is after black-level subtraction and the linear pixel capacity
sets that limit, then

$$
Q_\mathrm{FW}\approx\frac{12000}{0.20}=60\,000\ e^-.
$$

If digital clipping or a camera range change occurs first, the converted
electron count identifies that boundary. The photodiode's full-well capacity
requires a separate determination.

</div>

<div data-mb-solution="ans-4-5" data-mb-for="ex-4-5">

**Solution 4.5.** Across repeated acquisitions of the entire sequence, the bias is
3 e⁻ and the random variance is $13/N+13/16$. For $N=8$, the variance is
2.4375 e⁻², the random standard deviation is about 1.561 e⁻, and
$\mathrm{RMSE}=\sqrt{9+2.4375}\approx3.382$ e⁻. For $N=32$, the corresponding
values are 1.21875 e⁻², 1.104 e⁻, and $\sqrt{10.21875}\approx3.197$ e⁻. The
limiting RMSE is $\sqrt{9+13/16}\approx3.132$ e⁻. It includes both fixed drift
and finite-sample calibration error.

The demonstration estimates these statistics from 8,192 independent runs of the
full sequence, so its finite-sample results can differ from the analytical
values. With a particular master dark held fixed, its realized error combines
with the drift to give the conditional bias. If only the target frames are
reacquired, their random variance is $13/N$. The calibration variance describes
variation across independently acquired master darks.

</div>

<div data-mb-solution="ans-4-6" data-mb-for="ex-4-6">

**Solution 4.6.** The variance per target frame is $40+80+3^2=129$ e⁻², and the
variance per dark frame is 89 e⁻². The correction error has variance
$129/4+89/8=43.375$ e⁻² and standard deviation about 6.586 e⁻.
The target acquisitions are independent and share one master dark, giving
covariance $89/8=11.125$ e⁻². As the number of target frames goes to infinity,
the standard deviation across repeated full acquisitions approaches
$\sqrt{89/8}\approx3.335$ e⁻. With the acquired master dark held fixed, its
error is a fixed bias at the pixel. Repeating the full acquisition is what
samples the calibration variance.

</div>

## Chapter 5

<div data-mb-solution="ans-5-1" data-mb-for="ex-5-1">

**Solution 5.1.** Substituting into

$$
\mathrm{SNR}(a)=\frac{25}{\sqrt{25+2^2+8^2/a^2}}
$$

gives

$$
\begin{array}{c|cccc}
a&1&2&4&8\\\hline
\mathrm{SNR}&2.592&3.727&4.352&4.564
\end{array}
$$

The limit is $25/\sqrt{29}=4.642$. At $a=8$, the SNR is already close to it.

</div>

<div data-mb-solution="ans-5-2" data-mb-for="ex-5-2">

**Solution 5.2.** The increase from ISO 400 to 1600 is two stops. Following the
meter by reducing exposure two stops gives $1/4$ of the original signal
electrons. In the shot-noise-dominated regime, $\mathrm{SNR}=\sqrt\mu$, so the
SNR falls to $\sqrt{1/4}=1/2$ of its original value.

</div>

<div data-mb-solution="ans-5-3" data-mb-for="ex-5-3">

**Solution 5.3.** Two base ISOs can correspond to different conversion gains,
analog gains, or exposure calibrations. HCG often reduces input-referred read
noise, and a smaller FD capacitance can also reduce the charge held within
the available voltage swing. The camera may use different ADC mappings in the
two modes. Comparing highlight headroom requires the full-well capacity,
white level, and middle-gray position in each mode.

</div>

## Chapter 6

<div data-mb-solution="ans-6-1" data-mb-for="ex-6-1">

**Solution 6.1.** Index the rows from $0,\ldots,2999$. The time between the first
and last exposure starts is

$$
2999\times10\ \mu\mathrm s=29.99\ \mathrm{ms}.
$$

The difference in recorded position is

$$
5000\ \mathrm{pixel/s}\times0.02999\ \mathrm s
=149.95\ \mathrm{pixel}.
$$

A specification that defines frame scan time as 3,000 complete row periods
will give 30.00 ms. The two conventions differ by one row period.

</div>

<div data-mb-solution="ans-6-2" data-mb-for="ex-6-2">

**Solution 6.2.** An electronic rolling shutter starts and ends the rows'
exposures electronically in sequence. At high shutter speeds, a mechanical
focal-plane shutter forms a slit between its leading and trailing curtains.
As the slit sweeps the focal plane, different positions are exposed at
different times. Both can produce skew in a moving subject, with the
scan direction and duration set by the implementation.

</div>

<div data-mb-solution="ans-6-3" data-mb-for="ex-6-3">

**Solution 6.3.** BSI specifies light entering from the back of the thinned silicon.
Readout speed depends on separate circuit and timing details. Stacking specifies
pixel and logic layers built separately and connected by interconnects. Read noise
depends on the circuits in that implementation. A global shutter specifies
simultaneous exposure windows across the image plane. Dynamic range and quantum
efficiency depend on other sensor properties.

</div>

<div data-mb-solution="ans-6-4" data-mb-for="ex-6-4">

**Solution 6.4.** At the corner, $z_+=75$ μm and $z_-=45$ μm. Defocus is the sensor
position minus the best-focus position. At $K=0$ the defocus values are
$-75,-45$ μm. At $K=60$ μm they are $-15,+15$ μm. The two focus surfaces are still separated by
$2A=30$ μm. A surface at one local position can match both focus surfaces only
if they coincide there. With all other conditions fixed, setting $A=0$ allows
the matched curvature to eliminate both defocus values. With observation noise
turned off, you can compare the focus estimates from discrete bracket positions
with the known focus surfaces. An actual mount's tilt would need to be
controlled separately.

</div>

<div data-mb-solution="ans-6-5" data-mb-for="ex-6-5">

**Solution 6.5.** The angle spanned across the rows is
$360^\circ\times20\times0.020=144^\circ$. The angle averaged within one row is
$360^\circ\times20\times0.0005=3.6^\circ$. It falls to 0.9° when exposure is
shortened to 0.125 ms. The first-to-last start-time difference is unchanged
and the angle across the rows remains 144°. Shortening the exposure reduces
motion blur within each row.

</div>

<div data-mb-solution="ans-6-6" data-mb-for="ex-6-6">

**Solution 6.6.** The PWM period is 10 ms and the on-state irradiance is
$\bar E/0.25=4\bar E$. The first row's 0–2 ms window lies entirely within the
on interval, giving radiant exposure $8\bar E\,\mathrm{ms}$. The last row's
8–10 ms window falls in the off interval, giving zero exposure. If only
exposure time is changed to 10 ms, every row integrates a full period.
Each receives $10\bar E\,\mathrm{ms}$ regardless of start time or phase.

For a single flash, the common window is $[8,12]$ ms, a duration of 4 ms.
With the flash at 8.5–9.5 ms, every row receives $8E_\mathrm{ref}\,\mathrm{ms}$
from the flash. The ambient contribution in every row is
$0.2E_\mathrm{ref}\times12\,\mathrm{ms}=2.4E_\mathrm{ref}\,\mathrm{ms}$.
Both the first and last rows thus receive a total of $10.4E_\mathrm{ref}\,\mathrm{ms}$.
Move the flash to 11.5–12.5 ms and its overlap with the first row drops to
0.5 ms. This halves the flash contribution, bringing the total to
$(2.4+4)E_\mathrm{ref}\,\mathrm{ms}=6.4E_\mathrm{ref}\,\mathrm{ms}$. The last row's
8–20 ms window still contains the complete flash and its total remains
$10.4E_\mathrm{ref}\,\mathrm{ms}$.

The PWM comparison holds mean irradiance per period fixed, so the on-state
peak must rise as duty cycle falls. The single-flash comparison fixes the total
radiant exposure of one finite pulse, so the peak must change with duration.
These normalizations isolate periodic sampling and interval overlap,
respectively. Holding peak irradiance fixed while changing duty cycle
or duration would also change the amount of light delivered.

</div>

## Chapter 7

<div data-mb-solution="ans-7-1" data-mb-for="ex-7-1">

**Answer 7.1.** The pixel pitch is $p=3.76\ \mu$m $=0.00376$ mm, so

$$
\nu_N=\frac1{2p}=\frac1{0.00752}\approx132.98\ \mathrm{lp/mm}.
$$

</div>

<div data-mb-solution="ans-7-2" data-mb-for="ex-7-2">

**Answer 7.2.** The inputs are linearized and black-subtracted and share a channel scale. Taking the green gain as one gives the fixed gains

$$
(w_R,w_G,w_B)=(1600/800,1,1600/640)=(2,1,2.5).
$$

The same factors multiply the RMS noise, giving white-balanced noise

$$
(40,30,45)\ \mathrm{DN}.
$$

If the supplied values were stored means including black level, first subtract the black level for each channel. For example, a 512 DN offset in all three original values would leave signal $(288,1088,128)$ DN and give gains of approximately $(3.778,1,8.5)$. The gains $(2,1,2.5)$ would no longer apply. The exercise gives noise after black-level subtraction and adds no separate uncertainty from a finite-precision dark frame.

</div>

<div data-mb-solution="ans-7-3" data-mb-for="ex-7-3">

**Answer 7.3.** The sampling frequency is $f_s=100$ cycles/mm. Frequencies of 70 and $|70-100|=30$ cycles/mm give the same sampled real sinusoid, with the phase or sign adjusted according to the sine or cosine convention. The input therefore folds to 30 cycles/mm.

</div>

<div data-mb-solution="ans-7-4" data-mb-for="ex-7-4">

**Answer 7.4.** Expanding the mean gives $\bar Y=(3/8)X_0+(1/2)X_1+(1/8)X_2$. Thus

$$
\operatorname{Var}(\bar Y)
=9\left[(3/8)^2+(1/2)^2+(1/8)^2\right]
=117/32=3.65625\ \mathrm{DN}^2.
$$

The marginal variances of the four outputs are $9,4.5,9,4.5$ DN². Treating them as independent gives $(9+4.5+9+4.5)/16=1.6875$ DN² and misses the positive covariance from shared input samples. Repeated trials should give a sample variance around 3.65625. Doubling the input standard deviation quadruples every covariance and both variance calculations, giving 14.625 and 6.75 DN², respectively. The interpolation weights and the ratio between the two results stay the same.

</div>

## Chapter 8

<div data-mb-solution="ans-8-1" data-mb-for="ex-8-1">

**Answer 8.1.** Averaging eight frames gives a standard deviation of $1/\sqrt8\approx0.3536$ times the single-frame value and an SNR of $\sqrt8\approx2.828$ times the single-frame value. The SNR gain is $\log_2\sqrt8=1.5$ stops. This is the logarithm of the SNR ratio. With per-frame exposure fixed, total integration time grows by a factor of eight, or three stops of exposure time. When shot noise dominates, SNR grows with the square root of exposure, so the two stop counts measure different quantities.

</div>

<div data-mb-solution="ans-8-2" data-mb-for="ex-8-2">

**Answer 8.2.** The variance for one long exposure is

$$
160+4^2=176,
$$

giving noise $13.266\ e^-$ and SNR $160/13.266=12.060$. The variance of the sum of sixteen frames is

$$
160+16\times4^2=416,
$$

giving noise $20.396\ e^-$ and SNR $7.845$. At fixed total exposure, the extra readouts add more read-noise variance.

</div>

<div data-mb-solution="ans-8-3" data-mb-for="ex-8-3">

**Answer 8.3.** DCG reads the same transferred charge with different gains in V/e$^-$. If the photodiode fills during the exposure and loses additional electrons, those electrons are absent from both gain paths. When the main node approaches saturation, LOFIC directs additional electrons to a larger integration capacitor. It raises the maximum storable charge and can ideally retain highlight charge that would otherwise overflow.

</div>

<div data-mb-solution="ans-8-4" data-mb-for="ex-8-4">

**Answer 8.4.** As the long exposure increases, more observations reach the white point. The search uses a fixed unclipped support for every candidate displacement, and that support can become insufficient to estimate a displacement. Each fusion path must also reject saturated samples at the positions it uses. For the observations in this exercise, common coverage is 100%, about 88.64%, and 0%, respectively.

Comparable RMSEs require the same evaluation positions for all three paths. At the final ratio the common set is empty, so all three common RMSEs are undefined. The known-displacement path still has 66 valid positions, and the plot can show their data. At an exposure ratio of 7, the RMSE also covers only the 78 common positions. A smaller error there alone does not establish improved reconstruction across the whole image.

</div>

<div data-mb-solution="ans-8-5" data-mb-for="ex-8-5">

**Answer 8.5.** The near object shifts by $-80\times0.15/2=-6$ px and the far one by −2 px, a difference of 4 px. Knowing the pose gives the projection for each depth. Two different depths still require different corrections for this translation. The depth-aware comparison can read only points visible in the moving image. Filling background texture hidden by the foreground requires additional frames or prior information. Under pure rotation about the same center of projection, depth drops out of the mapping.

</div>

## Chapter 9

<div data-mb-solution="ans-9-1" data-mb-for="ex-9-1">

**Answer 9.1.** If $x_2=2^nx_1$, then

$$
v(x_2)-v(x_1)
=a[\log_2(2^nx_1)-\log_2x_1]
=an.
$$

</div>

<div data-mb-solution="ans-9-2" data-mb-for="ex-9-2">

**Answer 9.2.** With 8 of the 14 stops allocated above middle gray, $14-8=6$ stops remain below it. Reducing actual exposure by two stops leaves $1/4$ of the electrons. With shot noise dominant, the SNR is $1/2$ of its original value.

</div>

<div data-mb-solution="ans-9-3" data-mb-for="ex-9-3">

**Answer 9.3.** Log redistributes tone codes to make precision more uniform from one exposure stop to another. A wide gamut specifies the range of colors represented by the RGB primaries and coordinates. A bit depth of 10 bits sets the number of discrete codes per channel. These are properties of the transfer function, the color coordinate system, and quantization precision, respectively.

</div>

<div data-mb-solution="ans-9-4" data-mb-for="ex-9-4">

**Answer 9.4.** Equation (9.4) gives

$$
m=\frac{0.18}{(0.01+0.01)\ln2}
\approx12.9843,
$$

$$
c=0.18\log_2(0.02)+1.20-12.9843\times0.01
\approx0.05426.
$$

At the join, the linear branch gives $mx_t+c\approx0.18411$ and the logarithmic branch gives $0.18\log_2(0.02)+1.20\approx0.18411$. The values agree, and the choice of $m$ makes their slopes agree as well.

</div>

## Chapter 10

<div data-mb-solution="ans-10-1" data-mb-for="ex-10-1">

**Answer 10.1.** The usable span is $15000-1024=13976$ and the signal above black is $4500-1024=3476$. Thus

$$
x=3476/13976\approx0.2487.
$$

</div>

<div data-mb-solution="ans-10-2" data-mb-for="ex-10-2">

**Answer 10.2.** The bit rate is

$$
3840\times2160\times12\times60
=5.971968\times10^9\ \mathrm{bit/s},
$$

or about $5.972$ Gbit/s, equivalent to $5.971968\times10^9/8/10^6=746.496$ MB/s.

</div>

<div data-mb-solution="ans-10-3" data-mb-for="ex-10-3">

**Answer 10.3.** The suggested white balance can usually be changed because the mosaiced channels have not been irreversibly mixed. Development software can choose channel gains again. The conversion gain and exposure time, by contrast, are fixed at capture. These settings govern the electrons actually collected, read noise, and saturation, as applicable. File metadata cannot redo the exposure. If a particular RAW has white balance or HDR baked in, consult its data contract.

</div>

<div data-mb-solution="ans-10-4" data-mb-for="ex-10-4">

**Answer 10.4.** The low byte and the low nibble of the middle byte give

$$
A=\mathtt{0x45}+2^8\mathtt{0x7}
=\mathtt{0x745}.
$$

The high nibble of the middle byte gives the low four bits of $B$, and the third byte gives its high eight bits. Thus

$$
B=\mathtt{0xa}+2^4\mathtt{0x3c}
=\mathtt{0x3ca}.
$$

</div>

## Chapter 11

<div data-mb-solution="ans-11-1" data-mb-for="ex-11-1">

**Answer 11.1.** The lensmaker's equation gives

$$
\Phi=(1.5-1)\left(\frac1{100}-\frac1{-100}\right)
=0.01\ \mathrm{mm}^{-1},
$$

so $f=100$ mm.

</div>

<div data-mb-solution="ans-11-2" data-mb-for="ex-11-2">

**Answer 11.2.**

$$
s'=\frac{fs}{s-f}
=\frac{85\times1000}{915}
\approx92.896\ \mathrm{mm}.
$$

The extension from infinity focus is $92.896-85=7.896$ mm, and the transverse magnification is $m=-s'/s\approx-0.09290$.

</div>

<div data-mb-solution="ans-11-3" data-mb-for="ex-11-3">

**Answer 11.3.**

$$
\begin{pmatrix}1&d_2/n\\0&1\end{pmatrix}
\begin{pmatrix}1&d_1/n\\0&1\end{pmatrix}
=\begin{pmatrix}1&(d_1+d_2)/n\\0&1\end{pmatrix}
=T(d_1+d_2).
$$

</div>

<div data-mb-solution="ans-11-4" data-mb-for="ex-11-4">

**Answer 11.4.** The determinant is

$$
AD-BC=0.9\times1.0-20(-0.005)=1.
$$

as required in the reduced-angle coordinates used in this chapter. Both reference planes are in air, so Eq. (11.6) gives

$$
f=-1/C=200\ \mathrm{mm},\qquad
\ell_1=f(1-D)=0,\qquad \ell_2=f(1-A)=20\ \mathrm{mm}.
$$

For parallel incident light, the back focal distance measured from the rear vertex, which is the output reference plane, is

$$
\mathrm{BFD}=-A/C=180\ \mathrm{mm}.
$$

Equivalently, $\mathrm{BFD}=f-\ell_2$. The rear principal plane is 20 mm before the output reference plane.

</div>

## Chapter 12

<div data-mb-solution="ans-12-1" data-mb-for="ex-12-1">

**Solution 12.1.** Use $d=2.44\lambda N$ and $\nu_c=1/(\lambda N)$ with $\lambda=0.00055$ mm.

$$
\begin{array}{c|ccc}
N&4&8&16\\\hline
d_\mathrm{Airy}[\mu\mathrm m]&5.368&10.736&21.472\\
\nu_c[\mathrm{lp/mm}]&454.55&227.27&113.64
\end{array}
$$

</div>

<div data-mb-solution="ans-12-2" data-mb-for="ex-12-2">

**Solution 12.2.** The pitch is $p=0.004$ mm, so

$$
\nu_N=\frac1{2p}=125\ \mathrm{lp/mm}.
$$

For a full-fill rectangular pixel, the MTF at Nyquist is

$$
\left|\frac{\sin(\pi/2)}{\pi/2}\right|
=\frac2\pi\approx0.6366.
$$

</div>

<div data-mb-solution="ans-12-3" data-mb-for="ex-12-3">

**Solution 12.3.** The product is

$$
0.60\times0.85\times0.64=0.3264.
$$

Sharpening applies frequency-dependent gain and can be nonlinear. It can cause overshoot and produce an MTF above the optical product. Content-adaptive denoising and demosaicing may also fail to act like fixed shift-invariant convolutions. The three presampling MTFs are therefore insufficient to predict the final response.

</div>

<div data-mb-solution="ans-12-4" data-mb-for="ex-12-4">

**Solution 12.4.** In Eq. (12.4) the relative shift between the two rectangular pupils is $\delta=\lambda f\nu$. If $|\delta|<D$, their overlap has length $D-|\delta|$. If $|\delta|\ge D$, they do not overlap. The overlap at zero frequency is $D$, giving

$$
H(\nu)=
\begin{cases}
1-\dfrac{|\lambda f\nu|}{D},&|\lambda f\nu|<D,\\
0,&|\lambda f\nu|\ge D.
\end{cases}
$$

The cutoff is $\nu_c=D/(\lambda f)$. If the one-dimensional aperture ratio is $N=f/D$, then $\nu_c=1/(\lambda N)$.

</div>

<div data-mb-solution="ans-12-5" data-mb-for="ex-12-5">

**Solution 12.5.** A pentagon gives 10 normal ray directions. A hexagon gives 6 because the directions of parallel opposite edges coincide. The aperture and point image rotate by 15° together. For fixed aperture shape, the characteristic diffraction length scales with $\lambda N$, so doubling the f-number doubles the scale. At equal total flux, the peak of the two-dimensional pattern becomes one-quarter as high. At fixed incident illumination, also account for changes in aperture area and transmitted flux before drawing conclusions about exposure.

</div>

<div data-mb-solution="ans-12-6" data-mb-for="ex-12-6">

**Solution 12.6.** Here $f_x=p\nu_x=1.25$ and $f_y=0$. The splitting and pixel factors are

$$
H_4=\cos(1.25\pi)=-\frac{\sqrt2}{2},\qquad
H_\mathrm{pixel}=\frac{\sin(1.25\pi)}{1.25\pi}
=-\frac{2\sqrt2}{5\pi}.
$$

The presampling OTF is therefore $2/(5\pi)\approx0.127324$, and its magnitude gives MTF 0.127324. The output modulation is $0.8\times2/(5\pi)\approx0.101859$. Each negative factor reverses the grating by half a period. Together they shift it by a full period, so the product is positive. At integer pixel positions, 1.25 and 0.25 cycle/px differ by 1 cycle/px, so gratings with those two frequencies, the same phase, and the same signed amplitude give identical samples. The splitting cosine is zero at 0.5 cycle/px and becomes nonzero again at higher frequencies. A finite set of replicas therefore does not impose ideal bandlimiting.

</div>

## Chapter 13

<div data-mb-solution="ans-13-1" data-mb-for="ex-13-1">

**Solution 13.1.** Hold image height fixed and use the original aperture radius as the normalization scale. The stopped-down edge then corresponds to $\rho\mapsto\rho/2$. The spherical aberration term $\rho^4$ becomes $1/16$ of the original, and the coma term $h\rho^3$ becomes $1/8$ of the original.

</div>

<div data-mb-solution="ans-13-2" data-mb-for="ex-13-2">

**Solution 13.2.** One length unit in the original is expanded to $1.2$ length units after correction. Spatial frequency scales inversely, so the equivalent upper limit is about

$$
100/1.2=83.33\ \mathrm{lp/mm}.
$$

Interpolation and local orientation can further change the actual MTF.

</div>

<div data-mb-solution="ans-13-3" data-mb-for="ex-13-3">

**Solution 13.3.** Fix the camera and a flat test target. Focus precisely at the center and test across the field. Without changing the camera position, bracket focus in small increments for an edge region and find its maximum MTF. Substantial recovery after refocusing points to a contribution from field curvature. If the response remains low at best focus and has a strong directional dependence or coma-like shape, local aberrations are present. Check that the target is parallel to the sensor so that tilt is not mistaken for field curvature.

</div>

<div data-mb-solution="ans-13-4" data-mb-for="ex-13-4">

**Solution 13.4.** Substitution in Eq. (13.3) gives

$$
S_{0,\lambda/20}
=\exp[-(2\pi/20)^2]\approx0.9060,
$$

$$
S_{0,\lambda/10}
=\exp[-(2\pi/10)^2]\approx0.6738.
$$

The Maréchal relation comes from a small-phase-error approximation. Large aberrations and highly structured phase errors can give different results. Comparisons also require the same pupil shape, wavelength, weights, and rules for removing piston, tilt, and defocus. The approximations to the on-axis ratio also approximate this book's Strehl peak ratio only when the peak under comparison lies at the reference origin.

</div>

<div data-mb-solution="ans-13-5" data-mb-for="ex-13-5">

**Solution 13.5.** For pure defocus, the on-axis ratio is $S_0=[\sin(2\pi\sqrt3c)/(2\pi\sqrt3c)]^2$. At $c=0.12$, it is about 0.54617. The exponential approximation $\exp[-(2\pi c)^2]\approx0.56638$ is higher by about 0.02021. The small difference is approximation error relative to the exact propagation result.

Reversing the sign of pure coma mirrors the point image about the origin. Since the intensity PSF is real, the OTF along a fixed direction becomes its complex conjugate. The real part stays fixed, the imaginary part changes sign, and the MTF stays fixed. The origin maps to itself, so $S_0$ stays fixed as well. At frequencies where the imaginary part is zero, there is no observable sign change. The demonstration evaluates the on-axis integral at the origin every time, without searching for a shifted peak or refocusing. Equal on-axis ratios do not determine the peak positions or aberration shapes.

</div>

<div data-mb-solution="ans-13-6" data-mb-for="ex-13-6">

**Solution 13.6.** Each disk contributes a 120° sector minus its corresponding triangle. The intersection has area $2\pi/3-\sqrt3/2$ and is a fraction $2/3-\sqrt3/(2\pi)\approx0.391002$ of the full circle. With unit flux through the full aperture and fixed incident illumination, the integral of the point image over the whole image plane is 0.391002. A discrete calculation can have some boundary approximation error. Scaling each image to its peak changes the common intensity scale and makes energy loss difficult to distinguish from changes in point-image shape.

</div>

<div data-mb-solution="ans-13-7" data-mb-for="ex-13-7">

**Solution 13.7.** Put the reference pupil at z = 0 and take incident ray slope $u=-y_0/L$. The front plate surface is at $z_p$ and the refracted slope is $u_g=u\tan r/\tan i$. The ray heights at the two interfaces are $y_1=y_0+z_pu$ and $y_2=y_1+tu_g$. The emerging slope is again $u$, giving $z_f=z_p+t-y_2/u=L+t(1-\tan r/\tan i)$. From $\sin r=\sin i/n$, $\tan r/\tan i=[n^2+(n^2-1)u^2]^{-1/2}$. The continuous on-axis limit gives $\Delta_0=t(1-1/n)$.

At the margin, $|u|=1/(2N)=1/2.8$, so the paraxial focus moves back 0.68421 mm and the marginal focus moves back about 0.72937 mm, a difference of 45.16 μm. Halving the thickness halves the shift for every ray. With the same normalized pupil heights and weights, it also halves the best-plane shift and minimum meridional RMS. Stopping down reduces $|u|$ while leaving the paraxial limit fixed. The leading term of $\Delta(i)-\Delta_0$ shrinks with $u^2$, and the leading transverse residual in the paraxial focal plane shrinks with $u^3$. After reoptimizing the image plane, calculate the residual for the same ray samples.

This example uses 81 equally spaced, equally weighted meridional pupil heights. The RMS is the standard deviation of the intersections about their mean. It includes neither weighting by circular pupil area nor a two-dimensional intensity distribution or complex phase. Finding the diffraction PSF and Strehl ratio also requires the wavefront, pupil amplitude, wavelength, propagation model, and conventions for the image plane and peak location.

</div>

## Chapter 14

<div data-mb-solution="ans-14-1" data-mb-for="ex-14-1">

**Solution 14.1.**

$$
V_d=\frac{1.60-1}{1.615-1.593}
=\frac{0.60}{0.022}
\approx27.27.
$$

</div>

<div data-mb-solution="ans-14-2" data-mb-for="ex-14-2">

**Solution 14.2.** The total optical power is $\Phi=1/200=0.005\ \mathrm{mm}^{-1}$. Equation (14.5) gives

$$
\Phi_1=0.005\frac{70}{70-35}=0.010,
\qquad
\Phi_2=-0.005\frac{35}{35}=-0.005.
$$

Therefore $f_1=100$ mm and $f_2=-200$ mm.

</div>

<div data-mb-solution="ans-14-3" data-mb-for="ex-14-3">

**Solution 14.3.** One advantage is that injection molding can form complex resin aspheres with integrated locating features. These parts are light and suited to high-volume production. One trade-off is that thermal expansion and the temperature dependence of refractive index are often greater than in glass, which can cause focus drift. MTF depends on surface accuracy, material homogeneity, the distribution of optical power, and the complete design. High-quality tooling and compensation can let a resin element play an important role in aberration correction. Material category alone therefore does not imply poor MTF.

</div>

<div data-mb-solution="ans-14-4" data-mb-for="ex-14-4">

**Solution 14.4.** The first-order chromatic term is

$$
\frac{\Phi_1}{V_1}+\frac{\Phi_2}{V_2}
=\frac{0.020}{60}-\frac{0.010}{30}=0,
$$

This satisfies the F–C achromatization condition. Equation (14.5c) gives

$$
\Delta\Phi_{gF}
=\frac{0.020}{60}(0.64-0.61)
=1.0\times10^{-5}\ \mathrm{mm}^{-1}.
$$

The nonzero result shows that differences in partial dispersion leave a secondary spectrum after the two lines share a focus.

</div>

<div data-mb-solution="ans-14-5" data-mb-for="ex-14-5">

**Solution 14.5.** The first-order fractional change in focal length is $8-2/(1.5-1)=4$ ppm/K, so a 20 K rise increases focal length by about 8 μm. A 12 ppm/K barrel moves the sensor back 24 μm, leaving a defocus of about $8-24=-16$ μm. The first-order compensation coefficient for the barrel is therefore 4 ppm/K.

The finite-temperature-change formula gives $f(T)=100(1+8\times10^{-6}\times20)/(1+4\times10^{-6}\times20)$ mm, an actual increase of about 7.99936 μm in the model. With a 4 ppm/K barrel, the sensor moves back 8 μm, leaving about $-0.00064$ μm of defocus. First-order compensation cancels the linear term and leaves the higher-order remainder of the model. This remainder follows from the given thermal parameters. Actual focus drift also depends on parameter accuracy and measurement uncertainty.

</div>

## Chapter 15

<div data-mb-solution="ans-15-1" data-mb-for="ex-15-1">

**Solution 15.1.**

$$
R=\left(\frac{1-1.8}{1+1.8}\right)^2
=\left(\frac{-0.8}{2.8}\right)^2
\approx0.08163.
$$

Each uncoated surface therefore reflects about $8.16\%$ at normal incidence.

</div>

<div data-mb-solution="ans-15-2" data-mb-for="ex-15-2">

**Solution 15.2.**

$$
d=\frac{\lambda_0}{4n_c}
=\frac{550}{4\times1.38}\ \mathrm{nm}
\approx99.64\ \mathrm{nm}.
$$

</div>

<div data-mb-solution="ans-15-3" data-mb-for="ex-15-3">

**Solution 15.3.** For the diffractive element, $f(\lambda)\propto1/\lambda$, so longer wavelengths have shorter focal lengths and stronger positive power. In a conventional positive refractive lens, $n$ generally decreases as wavelength increases. Blue light is refracted more strongly and has the shorter focal length. The two elements put the red and blue foci in opposite orders, so a combination can cancel first-order axial chromatic aberration.

</div>

<div data-mb-solution="ans-15-4" data-mb-for="ex-15-4">

**Solution 15.4.** By Eq. (15.3a),

$$
\eta_1(4)=
\left[\frac{\sin(\pi/4)}{\pi/4}\right]^2
\approx0.8106,
$$

$$
\eta_1(8)=
\left[\frac{\sin(\pi/8)}{\pi/8}\right]^2
\approx0.9496.
$$

Operating away from the design wavelength, oblique incidence, errors in step height or width, material absorption, Fresnel reflection, scattering at the zone edges, and energy in other orders can reduce actual efficiency.

</div>

<div data-mb-solution="ans-15-5" data-mb-for="ex-15-5">

**Solution 15.5.** At $k=-1$ the conic term is $r^2/(2R)$. Thus $z=144/100-10^{-6}\times12^4=1.419264$ mm and $z'=12/50-4\times10^{-6}\times12^3=0.233088$, with dimensionless slope. The reference sphere has sag $50-\sqrt{2500-144}\approx1.461356$ mm, so the sag difference is about $-42.092$ μm. Setting $A_4$ to zero increases sag by 20.736 μm and slope by 0.006912. At $k=-1$ the remaining conic is still a paraboloid.

The finite difference should approach the analytical slope within the error for the stated step size. Computing aberrations or MTF also requires refractive indices, the other surfaces and spacings, the stop, the object distance, and a propagation or wavefront model. The profile of one surface does not supply those inputs.

</div>

## Chapter 16

<div data-mb-solution="ans-16-1" data-mb-for="ex-16-1">

**Solution 16.1.**

$$
\Phi_1=0.01,\qquad \Phi_2=-0.005\ \mathrm{mm}^{-1},
$$

$$
\Phi=0.01-0.005-20(0.01)(-0.005)
=0.006\ \mathrm{mm}^{-1}.
$$

The equivalent focal length is therefore about $166.67$ mm.

</div>

<div data-mb-solution="ans-16-2" data-mb-for="ex-16-2">

**Solution 16.2.**

$$
H=\frac{50^2}{8\times0.03}+50
=10466.67\ \mathrm{mm}
\approx10.467\ \mathrm m.
$$

With $s_0=10000$ mm,

$$
s_N=\frac{(10466.6667-50)\times10000}{10466.6667+10000-100}
\approx5114.57\ \mathrm{mm},
$$

$$
s_F=\frac{(10466.6667-50)\times10000}{10466.6667-10000}
\approx223214.29\ \mathrm{mm}.
$$

The range is about $5.11$ m to $223.2$ m. Keep the unrounded hyperfocal distance during the calculation. In the far-limit expression, a denominator close to zero amplifies early rounding. Substituting either boundary into Eq. (16.2) gives a circle of confusion of about 0.03 mm.

</div>

<div data-mb-solution="ans-16-3" data-mb-for="ex-16-3">

**Solution 16.3.**

$$
\theta=0.01^\circ\frac\pi{180}
\approx1.7453\times10^{-4}\ \mathrm{rad}.
$$

The image-plane displacement is

$$
\Delta x=200\ \mathrm{mm}\times1.7453\times10^{-4}
\approx0.03491\ \mathrm{mm}=34.91\ \mu\mathrm m.
$$

For $4\ \mu$m pixels, this is about $8.73$ pixels.

</div>

<div data-mb-solution="ans-16-4" data-mb-for="ex-16-4">

**Solution 16.4.** The index difference is $\Delta n=0.09022$, giving $\Phi_s=0.09022/25.2\approx0.00358016$ mm$^{-1}$, or +3.58016 D. Swapping the materials at fixed curvature reverses the sign of $\Delta n$ and changes the optical power to −3.58016 D. The four-element, three-group Tessar has six air–glass interfaces and one cemented interface. The six-element, four-group Double Gauss has eight and two, respectively. The six-element, three-group Sonnar shown has six and three. In general, $N$ glass elements divided into $G$ air-spaced groups have $2G$ air–glass interfaces on the outside of groups and $N-G$ cemented interfaces within groups. This counts interfaces along the optical axis. It excludes element edges and separate interfaces in cement or coating layers.

</div>

<div data-mb-solution="ans-16-5" data-mb-for="ex-16-5">

**Solution 16.5.** The OTF of the constant-speed trajectory is $\sin(\pi\sqrt3/2)/(\pi\sqrt3/2)\approx0.150173$, and that of the two-position trajectory is $\cos(\pi/2)=0$. Adding 3 px to both multiplies the OTF by $e^{-2\pi i(0.125)(3)}=e^{-3\pi i/4}$ and leaves its magnitude fixed. A single RMS value cannot determine the full OTF.

</div>

## Chapter 17

<div data-mb-solution="ans-17-1" data-mb-for="ex-17-1">

**Answer 17.1.**

$$
\nu_N=\frac{6000}{2\times36}=83.33\ \mathrm{lp/mm}.
$$

The product model gives

$$
0.3\times0.637=0.1911.
$$

</div>

<div data-mb-solution="ans-17-2" data-mb-for="ex-17-2">

**Answer 17.2.** The picture height is 24 mm, so

$$
45\ \mathrm{lp/mm}\times24\ \mathrm{mm}
=1080\ \mathrm{lp/ph}.
$$

Each line pair contains two line widths, one black and one white. Therefore

$$
\mathrm{LW/PH}=2\times1080=2160.
$$

</div>

<div data-mb-solution="ans-17-3" data-mb-for="ex-17-3">

**Answer 17.3.** The report needs the frequency and threshold used to convert the measurement to 100 MP, the image format and image height, aperture, focal length, object distance, sharpening and noise reduction settings for RAW or JPEG, sensor pixel pitch, OLPF and demosaicing, performance away from the center, the focus bracket, the target's own MTF, the number of lens samples, and whether the figure was measured or extrapolated. A center measurement from a sharpened JPEG mixes the effect of the lens with the rest of the imaging system and its processing.

</div>

<div data-mb-solution="ans-17-4" data-mb-for="ex-17-4">

**Answer 17.4.** The Gaussian LSF gives

$$
\nu_{50}
=\frac{\sqrt{\ln2}}{\sqrt2\pi(0.70)}
\approx0.2677\ \mathrm{cycles/pixel}.
$$

With $p=3.76\ \mu\mathrm m=0.00376$ mm,

$$
\nu_{50}\approx\frac{0.2677}{0.00376}
=71.20\ \mathrm{lp/mm}.
$$

The ESF includes the target edge, lens, pixel aperture, CFA and demosaicing, and the specific linear processing. Calling this a lens-only MTF50 requires a verifiable deconvolution of those other effects and propagation of the associated uncertainty.

</div>

<div data-mb-solution="ans-17-5" data-mb-for="ex-17-5">

**Answer 17.5.** A suitable record is as follows. At 550 nm with image-plane exposure $10^{-4}$ J/m², a fully filled 4 μm monochrome pixel with QE 0.70 has mean signal 3101.02 e⁻. With zero dark current and PRNU and 4 e⁻ RMS read noise, the prequantization temporal SNR of one pixel is 55.54. At 32,000 e⁻ full-well capacity, unity gain, zero black level, and a 14-bit white point of 16,383, the mean-signal calculation gives 1588 DN. At distant focus, with an aberration-free circular pupil at $f/8$, no OLPF, and no motion, the local linear presampling MTF at 40 lp/mm is $0.7771\times0.9584\approx0.7448$. Input modulation 0.20 gives output modulation about 0.1490.

Halving exposure gives a mean of 1550.51 e⁻ and an SNR of about 39.17. The mean-signal calculation at unity gain gives code 794. Doubling the decoded linear signal gives a mean equivalent to code 1588, while doubling the noise as well and leaving the SNR at 39.17. A hardware test requires at least the RAW files and ROI, lighting and exposure records, black- and white-level calibration and gain, image height and direction, focus position, chart and mounting details, repeated captures, and development settings. The model inputs and analytical response cannot supply those observations.

</div>

<div data-mb-solution="ans-17-6" data-mb-for="ex-17-6">

**Answer 17.6.** At this frequency, $\cos(2\pi\times0.25)=0$, so the gain is 1.8. The output noise RMS is $0.015\sqrt{1.8^2+0.8^2/2}\approx0.028302$. Display clipping is nonlinear and changes the overshoot and noise distribution. The unclipped array is therefore needed to check the linear kernel's frequency gain and independent-noise budget directly. The fraction clipped can be reported separately to show the effect on the displayed image.

</div>

## Chapter 18

<div data-mb-solution="ans-18-1" data-mb-for="ex-18-1">

**Solution 18.1.** The entrance pupil is $400/4=100$ mm, and the physical stop is $100/1.5\approx66.67$ mm. The minimum opening in the empty front-space model is $100+80\tan8^\circ\approx111.243$ mm. The cylindrical blank has mass $2.5\pi(111.243)^2(10)/4000\approx242.98$ g. This is the mass of one solid cylinder before material is removed to shape the surfaces. It excludes the other elements, mechanisms, and barrel.

</div>

<div data-mb-solution="ans-18-2" data-mb-for="ex-18-2">

**Solution 18.2.** The combination is 200 mm f/8, with one-quarter of the original geometric exposure, requiring two stops of compensation. With $\delta=20$ mm and $M=2$, the negative group has focal length −40 mm and sits at 80 mm. The remaining image-side travel is 40 mm, placing the new image plane 120 mm behind the primary thin lens. The matrix back focal distance measured from the negative group is 40 mm.

</div>

<div data-mb-solution="ans-18-3" data-mb-for="ex-18-3">

**Solution 18.3.** Equations (18.6)–(18.7) give the following values.

| Added extension | Magnification magnitude | Object distance | Image distance | Sensor-to-object distance | Effective f-number |
|---|---|---|---|---|---|
| 25 mm | 0.5 | 150 mm | 75 mm | 225 mm | 6 |
| 50 mm | 1 | 100 mm | 100 mm | 200 mm | 8 |
| 100 mm | 2 | 75 mm | 150 mm | 225 mm | 12 |

The sensor-to-object distance is smallest at 1:1. These distances use a fixed, zero-thickness, symmetric thin lens. A real internal-focus lens requires checking principal planes, focal length, and pupils. Object distance is measured from an optical reference plane, whereas working distance is measured from the lens front.

</div>

<div data-mb-solution="ans-18-4" data-mb-for="ex-18-4">

**Solution 18.4.** The original magnification is −0.2. After the conjugates are exchanged and the lens is reversed, it is −5, with focal length still 50 mm. Flipping the ideal thin lens at its original position leaves its transfer relation unchanged and still gives a reduction at −0.2. Reaching −5 requires exchanging the larger and smaller conjugates. Actual reversing distances are set by the lens and adapter.

</div>

<div data-mb-solution="ans-18-5" data-mb-for="ex-18-5">

**Solution 18.5.** The command increment is $0.5/(200\times16)=0.00015625$ mm, or 0.15625 μm. The 8 μm backlash persists with microstepping, and the command resolution does not establish actual position accuracy. The voice coil force is 0.1 N in both cases. The 20 g and 10 g groups initially accelerate at 5 and 10 m/s², respectively. Total autofocus time also depends on actual resistance, travel, braking, vibration settling, position sensing, and remeasurement of image focus.

</div>

<div data-mb-solution="ans-18-6" data-mb-for="ex-18-6">

**Solution 18.6.** The period is $1/f_d=25$ μs, $\gamma=hn/(2R)=0.45$, and the tangential amplitude is $0.9$ μm. At the crest, tangential velocity is $-0.45(0.002)(2\pi)(40000)\approx-226.195$ mm/s. The reference angular speed is $-226.195/16\approx-14.1372$ rad/s, about −135 rpm, opposite the traveling wave. A material point returns to its initial position after one cycle. The rotor contacts successive material points, accumulating a reference rotation of −0.02025° rather than returning with one material point. The magnified reference angle in the display is −10.125°, while the readings still give the actual kinematic quantities. A prediction for a real rotor requires a contact and load model. The reference speed is a calculated quantity.

</div>

<div data-mb-solution="ans-18-7" data-mb-for="ex-18-7">

**Solution 18.7.** With $u=550.2$ mm and $v=54.8$ mm, Eq. (18.16) gives $d\approx4.500182$ px. The linear calibration near focus gives 4.50 px. Using the observed 4.50 px, the first position command is $0.20-0.8\times4.50/22.5=0.04$ mm. For a uniform image, the correlation denominator is nearly zero and the data carry little displacement information. A periodic grating can correlate strongly at several offsets separated by its period. Check texture strength, peak strength, competing peaks, and the search boundary before deciding whether to use the correction direction.

</div>
