# Appendix B. Calculation Reference

## B.1 Physical constants

| Constant | Value |
|---|---:|
| $h$ | $6.62607015\times10^{-34}\ \mathrm{J\,s}$ (exact) |
| $c$ | $299792458\ \mathrm{m/s}$ (exact) |
| $q$ | $1.602176634\times10^{-19}\ \mathrm C$ (exact) |
| $k_{\mathrm B}$ | $1.380649\times10^{-23}\ \mathrm{J/K}$ (exact) |
| $hc$ | $1.98644586\times10^{-25}\ \mathrm{J\,m}$ |

To estimate the energy of one photon in electronvolts, use

$$
\varepsilon_\gamma[\mathrm{eV}]
\approx\frac{1240}{\lambda[\mathrm{nm}]}.
$$

## B.2 Stops, ratios, and decibels

| Stops $n$ | Exposure ratio $2^n$ | Intensity ratio in dB, $10\log_{10}$ | Electron-count ratio in the sensor DR convention, $20\log_{10}$ |
|---:|---:|---:|---:|
| 1 | 2 | 3.010 | 6.021 |
| 2 | 4 | 6.021 | 12.041 |
| 3 | 8 | 9.031 | 18.062 |
| 4 | 16 | 12.041 | 24.082 |
| 10 | 1024 | 30.103 | 60.206 |

Sensor specifications commonly give dynamic range as $20\log_{10}$ of the full-well-to-read-noise ratio, treating the electron-count ratio as an amplitude ratio. Stops use $\log_2$. Under this convention,

$$
1\ \mathrm{stop}=20\log_{10}2\approx6.0206\ \mathrm{dB}.
$$

## B.3 Whole-stop f-numbers

In the ideal sequence, $N_{k+1}=\sqrt2N_k$. Marked settings use rounded numbers.

~~~text
1.0  1.4  2.0  2.8  4.0  5.6  8  11  16  22  32
~~~

For distant focus in the paraxial model, hold transmission, scene, and shutter time fixed. Changing the f-number from $N_1$ to $N_2$ changes image-plane exposure by

$$
\Delta n=\log_2\frac{H_2}{H_1}=-2\log_2\frac{N_2}{N_1}.
$$

Positive values indicate an increase in exposure. Stopping down from $f/4$ to $f/8$ gives $\Delta n=-2$, a decrease of two stops. At close focus, use the effective f-number and account for pupil magnification as discussed in Chapter 18.

## B.4 Sensor sampling

For pixel pitch $p$ given in micrometers, the Nyquist frequency is

$$
\nu_N[\mathrm{lp/mm}]=\frac{500}{p[\mu\mathrm m]}.
$$

If the sensor is $w$ mm wide and has $M$ pixels across, then

$$
p[\mu\mathrm m]=1000\frac wM,
\qquad
\nu_N=\frac{M}{2w}.
$$

## B.5 Diffraction estimates

Use an aberration-free circular pupil in air, with distant focus and the paraxial approximation. At $\lambda=0.55\ \mu$m,

$$
d_\mathrm{Airy}[\mu\mathrm m]
\approx2.44\lambda N\approx1.342N,
$$

and

$$
\nu_c[\mathrm{lp/mm}]
=\frac{1000}{\lambda[\mu\mathrm m]N}
\approx\frac{1818}{N}.
$$

The Airy diameter equals the pixel pitch $p$ at about $N\approx p/(1.342\ \mu\mathrm m)$. This compares two scales. Diffraction also affects the image at wider apertures.

## B.6 Video bit rate

For uncompressed video with one sample per photosite, the bit rate is

$$
R=W\times H\times b\times F,
$$

where $W,H$ are the dimensions in samples, $b$ is the number of bits per sample, and $F$ is the frame rate. In decimal units, $1\ \mathrm{MB/s}=8\ \mathrm{Mbit/s}$. Line padding, packing, audio, and metadata contribute separately. The bit rate of compressed RAW depends on the encoder and the image content.

## B.7 Calculation order

For a sensor calculation, work from exposure through to encoding.

$$
H_{e,\lambda}
\rightarrow N_\gamma
\rightarrow N_e
\rightarrow \mathrm{SNR}_e
\rightarrow \mathrm{DN}
\rightarrow \text{encoded value}.
$$

For lenses and complete imaging systems, follow the spatial signal through optics, integration, and sampling.

$$
\text{Distance, field, aperture}
\rightarrow\text{Pupil and wavefront}
\rightarrow\mathrm{PSF/MTF}
\rightarrow\text{Pixel integration}
\rightarrow\text{Sampling and processing}.
$$

## B.8 Unit calculator

The calculator converts pixel pitch in μm and wavelength in nm to millimeters for image-plane frequency calculations. It uses SI area and photon energy for the photon budget. The separate outputs are Nyquist frequency, ideal optical cutoff, Airy diameter at the first zero, and the signal required for the specified SNR.

Select **Chapter 1 photon budget** and vary exposure. Watch the photon count while the lower signal limit stays fixed at the given read noise and SNR criterion. Then select **Chapter 12: 6 μm pixel** and compare Nyquist with the diffraction cutoff. The minimum SNR control only changes the lower signal limit.

<div data-mb-component="unit-calculator">

![Photon budget, sampling frequency, diffraction scale, and SNR conversions](figures/experiments/unit-calculator/fallback.svg)

*Interactive figure. A 4 μm pixel receives 550 nm light at f/8 and an exposure of 10⁻⁴ J/m². The optical calculation uses an ideal circular pupil. The SNR calculation uses a 32,000 e⁻ full well and 3 e⁻ read noise. The incident photon count is a separate reading from the measured electron signal.*

</div>
