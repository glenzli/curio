# Preface. From Exposure to Image

Take two photographs of the same night scene. Give one a short exposure and brighten it afterward, and leave the shutter open longer for the other. The two can look equally bright on screen and still have different amounts of grain in the shadows. A change of lens can make signs in the center easier to read while giving stars in the corners little tails. To explain what we see in these pictures, we need to follow both the statistics of light and the optics that form the image.

The lens projects light from the scene onto the sensor. Each pixel collects photons for a finite time and converts some of them into electrons. Readout circuits measure the resulting charge, and the camera stores the measurements in a file. Processing software estimates color, reduces noise, and adjusts tone. A display converts the processed numbers back into light. Exposure sets the photon budget. Readout gain sets the conversion from charge to digital values. RAW stores the samples. The modulation transfer function (MTF) tells us how well the imaging system preserves contrast at different scales of detail.

## 0.1 From exposure to display

The main stages of digital imaging can be written as a composition.

$$
\mathcal I
=\mathcal D\circ\mathcal C\circ\mathcal A\circ\mathcal Q\circ\mathcal O
(\mathcal L).
$$

Here $\mathcal L$ is the scene's spectral radiance field. The lens and aperture form the optical image through $\mathcal O$. The stochastic operation $\mathcal Q$ converts exposure at the image plane into a count of electrons. Readout, gain, and analog-to-digital conversion are grouped in $\mathcal A$. Demosaicing, white balance, color conversion, denoising, and tone mapping make up $\mathcal C$. The final operation $\mathcal D$ produces the displayed or printed image. The result $\mathcal I$ depends on the entire chain.

The same exposure repeated a hundred times still gives a succession of different electron counts and code values. Under fixed conditions and with independent repetitions, the sample average approaches the expected value as we collect more observations. At the lens output we measure irradiance, at the pixel we count electrons, and in the file we interpret numbers using the black level, gain, and white level. Keeping those scales separate makes the later calculations of noise and dynamic range much easier to follow.

**Convention 0.1 (Measurement conditions).** A performance figure comes with the input and output quantities, the controls held fixed, and the statistic being quoted. Quantum efficiency needs a wavelength, read noise needs a readout mode, and MTF needs a spatial frequency and image height. If a higher ISO setting makes a picture look brighter, determine where the change appears: in the RAW code, the monitoring preview, or the finished display image.

The demonstration follows a single exposure with a fixed wavelength and pixel area. It gives the energy, photon count, electron count, voltage, digital code, and display signal in their own units. The playback highlights successive stages. The count is an expectation for the full exposure.

Experiments remember their parameters and the step where you left them. Use **Reset parameters** to return to the starting settings. Some presets select a complete scenario. Others change one condition, choose a mode, or move to a particular step and leave the remaining settings in place. Static captions provide the inputs for working through the same calculations without opening a panel.

Use a slider to explore a range or type an exact value in the adjacent field and press Enter. Leaving the field also applies a valid entry. Use the units shown in the readout, such as seconds, meters, or an f-number. For distance, ∞ means infinity. Modes and stages have named choices, with the main results directly below the controls. Editing pauses playback so you can compare readings at the same instant. An invalid entry leaves the previous value in place. Esc cancels an unapplied edit.

Choose **Reference exposure** and compare the expected photon and electron counts. Then select **Raise gain at fixed exposure** and compare the electron count with the recorded code. Both presets use the same exposure listed below. The conversion to electrons is already complete when gain changes the readout scale.

<div data-mb-component="signal-chain">

![One exposure traced from energy to photon count, electron count, digital code, and display](figures/experiments/signal-chain/fallback.svg)

*Interactive figure. A 4 μm pixel receives 550 nm light at an exposure of 10⁻⁴ J/m² with 70% quantum efficiency. The calculation uses a fixed full-well capacity, voltage span, and 14-bit ADC. The voltage reading is taken before analog gain.*

</div>

Pause at **Signal electrons** and raise the analog gain. The electron count stays fixed. At **Recorded code**, the number rises. Once the photodiode saturates, later stages cannot distinguish stronger inputs. Chapters 1 through 5 explain the individual steps. [Chapter 9](09_gamma_log_exposure_index_and_display.md) separates recording from display, and [Chapter 10](10_still_raw_video_raw_and_compression.md) examines the samples stored in a file.

### A reference exposure for the worked examples

Several chapters use the exposure in Example 1.4. The table specifies a model monochrome camera. The exposure at the image plane already includes transmission through the lens, so it goes straight into the photon calculation.

| Stage | Fixed inputs and conventions |
|---|---|
| Incident light and pixel | Narrowband light at 550 nm, image-plane exposure $10^{-4}\ \mathrm{J/m^2}$, square pixel with a 4 μm pitch and a 4 μm sensitive width |
| Photoelectric conversion | External quantum efficiency 0.70. Photon counts in the fixed exposure window are Poisson, and each incident photon independently contributes zero or one electron. |
| Noise and capacity | Full well 32,000 e⁻ and input-referred read noise 4 e⁻ rms. Dark current and PRNU are set to zero. |
| Linear readout | Full well spans 1 V before gain. Analog gain is one by default. The 14-bit quantizer uses equally spaced levels with endpoints at black 0 DN and white 16,383 DN. |
| Display branch | Normalize between black and white to obtain $x$, then encode it as $x^{1/2.2}$. To express screen luminance, calibrate the display photometrically. |
| Spatial response | Use an aberration-free circular pupil at $f/8$ in air with distant focus, no optical low-pass filter, and no motion. Compare small modulations around the same mean exposure in a locally linear, shift-invariant model. |

The demonstration above uses the capture and readout settings in the table. Chapter 2 finds the electron-count distribution. Chapters 3 through 5 take up quantization, signal-to-noise ratio (SNR), and gain. Chapters 9 and 10 follow the signal into monitoring and the file. Chapters 12 and 17 calculate and report spatial response. A section labeled “reference exposure” uses this table. Other examples specify their own inputs.

## 0.2 Two paths through the book

To follow photons into the file, start with radiance, aperture, and exposure in Chapter 1. Chapters 2 through 4 put photon statistics, conversion in silicon, read noise, full well, and dynamic range on the same electron scale. Chapters 5 through 10 cover ISO and dual conversion gain, shutter and sensor architectures, color filter arrays, multiframe HDR, Log encoding, and still and video RAW. By the end of this path you should be able to say how much an exposure recorded and which later changes come from gain or encoding.

To follow the optical image, start in Chapter 11 with Snell's law, paraxial matrices, and principal planes. Chapters 12 through 15 develop diffraction, the point spread function, frequency response, aberrations, optical materials, aspheres, diffractive elements, and coatings. Chapters 16 and 17 cover the motion of lens groups and the measurement of whole imaging systems. Chapter 18 examines the engineering constraints behind lens size, weight, close-up and telephoto accessories, and focus drives.

The two paths meet at the sensor. Each pixel integrates the continuous optical image over its sensitive area, and the array samples the result at discrete locations. Aberrations, diffraction, and defocus determine what detail reaches the array. Pixel pitch, the color filter array, and processing determine how that detail appears in the file. Chapters 12 and 17 put the effects on a common spatial-frequency axis.

Choose either path to start. The exposure and noise quantities from Chapters 1 through 4 and the optical and frequency quantities from Chapters 11 and 12 are used throughout the book. Refer to the [notation](NOTATION.md) and [glossary](TERM_INDEX.md) as needed. The [solutions manual](SOLUTIONS.md) collects the answers.

### A first reading and a closer look

On a first pass, concentrate on what each quantity measures, the conditions under which the result applies, and the numerical outcome. Return to the derivations when you want to reproduce a result. The experiments are most useful immediately after the relevant idea has been introduced.

| Chapter | On a first reading | For a closer look |
|---|---|---|
| [1 Radiometry](01_radiometry_aperture_and_exposure.md) | Exposure, energy per pixel, photon count, the f-number square law, and the conditions for cos⁴θ falloff | Section 1.4 integrates over a finite exit pupil. Compare the numerical integration error with the error in the small-pupil approximation. |
| [2 Photoelectric conversion](02_photons_silicon_and_pixels.md), [3 Readout](03_cmos_pixels_readout_and_adc.md) | QE, Poisson counts, electrons, voltage, digital codes, and where clipping occurs | The thinning proof, CDS covariance, ramp ADCs, and column errors |
| [4 Noise](04_noise_snr_full_well_and_dynamic_range.md), [5 Gain](05_iso_exposure_index_and_gain.md) | Compare exposure, noise, gain, and highlight headroom on an electron scale | Paired flat fields, shared calibration, dual-readout covariance, and Exercise 4.5 |
| [6 Sensor architecture](06_shutters_bsi_stacking_and_curved_sensors.md) | Exposure windows, the side through which light enters, and the arrangement of functional layers | Shutter timing, curvature matching, and Exercise 6.4 |
| [7 Color and sampling](07_color_filter_sampling_and_demosaicing.md) | Camera channels, aliasing, white balance after black-level subtraction, and color matrices | The linear-space proof of the Luther condition and the interpolation covariance experiment in Exercise 7.4 |
| [8 HDR](08_computational_exposure_and_hdr.md) | Registration, valid unclipped samples, and fusion weights | Two-dimensional search, local motion, shared sample counts, and Exercise 8.4 |
| [9 Encoding](09_gamma_log_exposure_index_and_display.md), [10 RAW](10_still_raw_video_raw_and_compression.md) | Capture, recording, and monitoring limits, and decoding from metadata tags | Piecewise Log continuity, exact code inversion, and inspection of a miniature DNG |
| [11 Paraxial optics](11_geometrical_optics_and_paraxial_systems.md) | Object and image conjugates, principal planes, the stop, and the entrance and exit pupils | Matrix products, thick systems, and aperture clipping |
| [12 Diffraction](12_diffraction_psf_otf_mtf_and_sampling.md), [13 Aberrations](13_aberrations_and_field_behavior.md) | PSF width and shape, MTF frequency and orientation, and phase in the OTF | Pupil autocorrelation, the Bessel integral, on-axis and peak ratios, and Exercise 13.5 |
| [14 Materials](14_optical_materials_glass_resin_and_fluorite.md), [15 Elements](15_aspheres_fresnel_diffractive_optics_and_coatings.md) | The roles of dispersion, surface shape, diffraction, and coatings | Achromat conditions, thermal compensation, aspheric slopes, and Exercises 14.5 and 15.5 |
| [16 Lens-group motion](16_lens_architectures_focus_zoom_and_stabilization.md) | Focus, breathing, compensation, stabilization, depth of field, and telecentricity | Use the five comparisons at the start of the chapter to vary one condition at a time. |
| [17 System testing](17_lens_testing_and_system_analysis.md) | Distinguish a presampling model, a measurement from RAW, and a result from a processed image. | Slanted-edge fitting, remounting repeatability, the reference exposure report, and Exercise 17.5 |
| [18 Lens engineering](18_lens_size_accessories_and_focus_drives.md) | Entrance pupil and lens size, teleconverters and extension, reversed-lens conjugates, and minimum focus distance | Trace the required clear apertures and the accessory rays. Separate command resolution from actual position. |

[Appendix A](A_probability_fourier_and_units.md) provides the probability and Fourier tools as they are needed. The laboratory exercises provide enough data to reproduce the calculations, with [worked solutions](SOLUTIONS.md) for comparison. The panels include known inputs and reference results, and the static figures support the same reasoning.

## 0.3 What does “bigger pixels are less noisy” compare?

**Example 0.2 (Pixel area and comparison scale).**

Suppose two pixels receive the same irradiance for the same time and have the same quantum efficiency. With an area ratio of $4:1$, the larger pixel collects four times as many electrons on average. If shot noise dominates, their respective single-pixel SNRs are approximately

$$
\frac{4\mu}{\sqrt{4\mu}}=2\sqrt\mu,
\qquad
\frac{\mu}{\sqrt\mu}=\sqrt\mu.
$$

The larger pixel has twice the single-pixel SNR. Now cover the same total area with four small pixels and sum their independent samples at the same output resolution. The signal is $4\mu$ and the variance is $4\mu$, giving the same SNR of $2\sqrt\mu$. Read noise can change the outcome because the large pixel requires one read while the four small pixels require four. Chapter 4 works through that variance calculation. A 100% crop and an equal-size final image answer different questions.

## 0.4 What to record with a measurement

The number alone is rarely enough to reproduce a sensor measurement. Record the relevant conditions and the statistic you report.

1. Wavelength or illumination spectrum.
2. Exposure time, temperature, and readout speed.
3. Analog gain, conversion-gain mode, and bit depth.
4. The comparison scale: per pixel, per unit area, or at a fixed output size.
5. Temporal noise or total noise including fixed pattern.
6. Linear RAW, camera-processed output, or the displayed image.
7. Mean, standard deviation, quantile, or worst case.

For lens tests, record focal length, aperture, object distance, image height, orientation, wavelength, spatial frequency, and focus position. “Center MTF is 0.8” needs a spatial frequency and an aperture. A slanted edge measured in a sharpened JPEG reflects the lens, sensor, and processing together.

**Convention 0.3 (Equivalent comparisons).** Comparisons across sensor formats in this book start with the same scene, field of view, camera position, and final output size. The text states when depth of field, exposure time, or total incident photons are also held fixed. Matching focal length and f-number across sensor formats can give different fields of view, depths of field, and total numbers of photons.

To find out whether increasing ISO reduces read noise, hold aperture, shutter time, and illumination fixed, then convert the RAW data to the same electron scale. Shortening the exposure as well changes the number of photons. Both procedures are common in photography and answer different questions.

## 0.5 Models, standards, and product documentation

The book states the conditions for Poisson counting, paraxial optics, scalar diffraction, and its other models where they are introduced. Sensor fabrication and file formats also require implementation details. A stacked sensor has separately fabricated functional layers and interconnections. Its scan time comes from a timing specification or a measurement. A DNG decoder interprets samples using the definitions of the file's data tags. The [references](SOURCES.md) and [source notes](CHAPTER_SOURCE_NOTES.md) identify the standards, papers, and manufacturer documents used in each chapter.

## 0.6 Derivations and further reading

The text derives radiometric conversions, Poisson thinning and noise propagation, quantization, thin-lens relations, paraxial matrices, the pupil-to-OTF relation, sampling, basic chromatic correction, and several test formulas. It introduces silicon processing, lens optimization, modern demosaicing algorithms, color appearance models, and specific codecs through their roles and interfaces in the imaging chain. The references offer a route into each of those fields.

The examples give their inputs explicitly. Drawings depict structures or computed models. RAW samples, spectral calibration, and lens measurements provide the inputs for judging real equipment. The first chapter starts with an illuminated surface and calculates the energy and number of photons it receives.
