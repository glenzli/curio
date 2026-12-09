# Glossary

| Term | Introduced in | Meaning |
|---|---|---|
| Radiance | Chapter 1 | Radiant power per projected area per solid angle. Spectral radiance also specifies the density per wavelength interval. |
| Solid angle | Chapter 1 | Area subtended on a sphere divided by the square of its radius, in steradians. |
| Irradiance | Chapter 1 | Radiant power per unit area of the receiving surface. |
| Radiant exposure | Chapter 1 | Irradiance integrated over the exposure interval. |
| f-number | Chapters 1 and 11 | Focal length divided by entrance pupil diameter. |
| T-stop | Chapters 1 and 16 | An effective aperture scale that accounts for transmission losses. |
| Quantum efficiency (QE) | Chapter 2 | Mean number of collected electrons per incident photon. |
| Beer–Lambert absorption | Chapter 2 | Exponential attenuation of intensity with depth in a uniform absorbing medium. |
| Responsivity | Chapter 2 | Photocurrent per incident optical power at a specified wavelength, in A/W. |
| Shot noise | Chapters 2 and 4 | Poisson fluctuations in discrete photon or electron counts. |
| Pinned photodiode (PPD) | Chapter 2 | A photodiode with a pinned surface potential used to collect photoelectrons. |
| Full-well capacity | Chapters 2 and 4 | Maximum signal electron count under a specified linearity criterion. |
| Correlated double sampling (CDS) | Chapter 2 | Sampling the reset and signal levels and taking their difference. |
| ADC and DN | Chapter 3 | An analog-to-digital converter maps voltage to digital numbers (DN). |
| System gain | Chapters 3 and 4 | The slope of mean digital number against mean electron count. |
| Effective number of bits (ENOB) | Chapter 3 | Converter performance expressed as equivalent resolution in bits. Photographic dynamic range uses separate criteria. |
| $kT/C$ reset noise | Chapter 3 | Reset-voltage fluctuations on a capacitive node in thermal equilibrium. |
| Dark signal nonuniformity (DSNU) | Chapter 4 | Spatial variation of the mean dark signal at fixed exposure and temperature. |
| Photoresponse nonuniformity (PRNU) | Chapter 4 | Pixel-to-pixel variation in response to uniform illumination. |
| Photon transfer curve (PTC) | Chapter 4 | A mean–variance relation used to estimate system gain and noise. |
| Root mean square error (RMSE) | Chapter 4 | The square root of the expected squared error, including both bias and variability. |
| Dynamic range | Chapter 4 | Signal ratio between specified upper and lower limits. |
| Exposure index (EI) | Chapters 5 and 9 | A calibration choice relating scene exposure to reference middle gray. |
| ISO invariance | Chapter 5 | A range over which in-camera gain and a digital adjustment in post produce similar noise. |
| Conversion gain and DCG | Chapters 2 and 5 | Charge-to-voltage gain in V/e$^-$. Dual conversion gain provides two settings, typically by changing floating-diffusion capacitance. |
| Dual gain output (DGO) | Chapters 5 and 8 | Read the same signal through high- and low-gain paths and combine the readings. |
| Rolling shutter | Chapter 6 | Rows integrate over windows that start at different times. |
| Global shutter | Chapter 6 | The entire frame starts and ends integration simultaneously within a tolerance. |
| Pulse-width modulation (PWM) | Chapter 6 | Control light output by varying the on-time within each period. A camera measures the light integrated over its exposure window. |
| Common exposure window | Chapter 6 | The intersection of all row exposure windows. A single flash must fit inside it to expose every row fully. |
| High-speed sync (HSS) | Chapter 6 | Flash illumination sustained throughout the travel of a focal-plane shutter, often by a rapid pulse train. |
| Backside illumination (BSI) | Chapter 6 | Light enters through the thinned back of the silicon. |
| Deep trench isolation (DTI) | Chapter 6 | Deep trenches reduce optical or electrical crosstalk between pixels. |
| Stacked CMOS | Chapter 6 | Pixel and logic layers fabricated separately and connected at high density. |
| Curved sensor | Chapters 6 and 13 | A sensor with a photosensitive surface shaped to match a curved focal surface. |
| Color filter array (CFA) and Bayer pattern | Chapter 7 | A filter mosaic that interleaves samples of different color channels. |
| Demosaicing | Chapters 7 and 10 | Estimating complete color channels at each location from the CFA samples. |
| Luther condition | Chapter 7 | Exact linear colorimetric conversion is possible when camera sensitivities and standard color-matching functions span the same three-dimensional space. |
| Noise covariance | Chapter 7 and Appendix A | The joint variation of noise components and its transformation under color matrices. |
| Aliasing | Chapters 7 and 12 | Sampling makes some frequencies above the sampling bandwidth appear as lower frequencies. |
| Spatial-frequency direction | Chapters 7 and 12 | The direction in which brightness varies, perpendicular to the stripes in Figure 12.4. |
| Optical low-pass filter (OLPF) | Chapters 7 and 12 | A filter that attenuates high spatial frequencies before sampling to reduce aliasing. |
| Birefringent image splitting | Chapter 12 | Ordinary and extraordinary rays form displaced copies of the image. Their displacement sets the frequency response. |
| High dynamic range (HDR) | Chapter 8 | Extending the usable range through multiple exposures, multiple gains, or increased charge capacity. |
| Lateral overflow integration capacitor (LOFIC) | Chapter 8 | A capacitor that stores additional charge from bright illumination through lateral overflow. |
| Gamma | Chapter 9 | Nonlinear encoding by a power law. |
| Log | Chapter 9 | Logarithmic encoding in which exposure stops occupy roughly equal code intervals. |
| Look-up table (LUT) | Chapter 9 | A transform represented by a one- or three-dimensional table. |
| RAW | Chapter 10 | Formats that preserve camera samples and information needed to develop them. The format and implementation determine what has already been processed. |
| Black and white levels | Chapters 3 and 10 | Digital reference values at the ends of the usable RAW range. |
| ColorMatrix and ForwardMatrix | Chapter 10 | DNG color matrices with distinct directions and conventions for white balance and reference white. |
| Entrance and exit pupils | Chapter 11 | Images of the aperture stop through the groups in front of and behind it, respectively. |
| Principal planes | Chapter 11 | The first-order reference planes of a thick optical system. |
| Back focal distance (BFD) | Chapter 11 | Vertex of the last optical surface to the rear focal point. Effective focal length uses the rear principal plane as its reference. |
| Point spread function (PSF) | Chapter 12 | The image intensity distribution produced by a point source. |
| OTF and MTF | Chapters 12 and 17 | The optical transfer function is the Fourier transform of the PSF. The modulation transfer function is its magnitude. |
| Nyquist frequency | Chapters 7 and 12 | Half the sampling frequency in one dimension. |
| Field curvature | Chapters 6 and 13 | Departure of the best-focus surface from a plane. |
| Sensor cover glass | Chapters 13 and 18 | A plane-parallel plate in a converging beam. Its thickness and refractive index affect focus and aberrations, so lens and sensor design must account for it. |
| Astigmatism | Chapter 13 | Two principal directions of an off-axis beam focus on different surfaces. |
| Zernike modes | Chapter 13 | Orthogonal basis functions on the unit disk for expanding wavefront aberrations. |
| Piston, tilt, and defocus | Chapter 13 | Constant, linear, and quadratic terms in the wavefront. State which terms have been removed when comparing RMS values. |
| Strehl ratio | Chapter 13 | Peak intensity in a fixed image plane relative to the matched aberration-free reference peak. The ratio at a fixed origin is denoted $S_0$. |
| Abbe number | Chapter 14 | A three-wavelength measure of relative dispersion. |
| Sellmeier equation | Chapter 14 | An empirical fit to refractive-index dispersion over a stated spectral range. |
| Anomalous partial dispersion | Chapter 14 | Departure from the empirical partial-dispersion relation for ordinary glasses. |
| Fluorite | Chapter 14 | Synthetic CaF$_2$ crystal with low dispersion and anomalous partial dispersion. |
| Polymer optical elements | Chapter 14 | Moldable elements made from polymers such as PMMA, PC, COP, and COC. |
| Asphere | Chapter 15 | A continuous refracting surface that departs from a sphere. |
| Sag | Chapter 15 | Axial distance from the vertex tangent plane to the surface. |
| Phase Fresnel (PF) | Chapter 15 | A diffractive phase element with dispersion opposite to that of a positive refractive lens. |
| Antireflection coating | Chapter 15 | A thin-film coating that uses interference to reduce interface reflection. |
| Thin-film characteristic matrix | Chapter 15 | A layer-by-layer representation of phase and optical admittance used to compute multilayer reflection. |
| Focus breathing | Chapter 16 | Change in field of view or magnification as focus moves. |
| Hyperfocal distance | Chapter 16 | Focus distance at which the blur circle for an object at infinity reaches the specified diameter. |
| Image-space telecentricity | Chapter 16 | Chief rays are approximately parallel to the optical axis in image space. |
| Slanted-edge method | Chapter 17 | Estimate system MTF by differentiating the ESF and taking a Fourier transform. |
| Edge spread function (ESF) | Chapter 17 | The image of an ideal step edge after passing through the system. |
| Line spread function (LSF) | Chapter 17 | A line integral of the two-dimensional PSF. It is also the derivative of the ideal ESF. |
| Edge spatial frequency response (e-SFR) | Chapter 17 | Frequency response measured under specified edge, sampling, and processing conditions. |
| Cooke triplet | Chapter 16 | Three separated elements in a positive–negative–positive power arrangement. |
| Tessar type | Chapter 16 | Typically four elements in three groups with a rear cemented doublet. |
| Double Gauss | Chapter 16 | A near-symmetrical layout around the aperture stop, with element and group counts that vary by design. |
| Sonnar type | Chapter 16 | A family of classic designs that distributes optical power with fewer air gaps and more cemented elements. |
| Retrofocus | Chapter 16 | A negative front section followed by a positive section to provide a long back focal distance. |
| Telephoto layout | Chapter 16 | A positive front section and a negative rear section shorten the axial image path. |
| Veiling glare | Chapter 15 | Stray light raises the background and reduces scene modulation. |
| Electronic image stabilization (EIS) | Chapter 16 | Remapping successive frames from a motion estimate and using crop margin. Blur accumulated during an exposure is modeled separately. |
| Digital breathing compensation | Chapter 16 | Scaling and cropping as focus changes to keep the output field of view steady. |
| Entrance pupil magnification | Chapters 11 and 18 | Absolute transverse magnification of the aperture stop as seen through the optics toward object space. |
| Teleconverter | Chapter 18 | A rear attachment that magnifies the main lens image. Ideally the same factor multiplies focal length and f-number. |
| Extension tube | Chapter 18 | An empty spacer that increases image distance to reach closer conjugates. |
| Reversing ring | Chapter 18 | An attachment that mounts the image side of the lens toward the subject. Magnification depends on the mounting distance and conjugates. |
| Minimum focus distance (MFD) | Chapter 18 | Distance from the sensor or film plane to the nearest object that can be focused. |
| Working distance (WD) | Chapter 18 | Distance from a stated reference at the front of the lens to the subject. Specify how attachments are treated. |
| Voice coil motor (VCM) | Chapter 18 | An actuator that produces linear force directly through current in a magnetic field. |
| Stepper motor | Chapter 18 | Changes rotor position with electrical phase and moves the lens group through a transmission. |
| Ultrasonic motor | Chapter 18 | A motor that converts piezoelectric ultrasonic vibration into rotary or linear motion through contact friction. |
| Backlash | Chapter 18 | Lost motion on reversal before the drive engages again. |
| Reverse-current braking | Chapter 18 | Reversing the force decelerates the moving group before its velocity reverses. |
| Traveling-wave ultrasonic drive | Chapter 18 | Two phased standing waves form a traveling wave. Local elliptical motion drives the rotor by friction. |
| Cemented interface | Chapter 16 | A material boundary between joined glass elements. Optical power depends on curvature and the refractive indices on both sides. |
| Telephoto ratio | Chapter 16 | In the prescription examples, the front vertex to the paraxial infinity image plane, divided by effective focal length. |
| CDS frequency response | Chapter 3 | Differencing two samples changes noise amplitude as a function of frequency. The sampling aperture also enters the variance calculation. |
| Master dark | Chapter 4 | An average of matched dark frames. Images calibrated with the same master share its calibration error. |
| Rolling shutter with rotation | Chapter 6 | The rows combine different intervals of a rotating subject, distorting the resulting image. |
| Parallax | Chapters 8 and 16 | Relative image displacement that depends on depth when the camera translates. |
| Occlusion | Chapter 8 | A nearer surface hides a scene point, leaving no measurement for a geometric remapping to recover. |
| Diffraction spikes | Chapter 12 | Faint directional diffraction structure produced by straight aperture edges or similar features. |
| Cat-eye bokeh | Chapter 13 | Off-axis clipping changes the effective pupil and hence the shape and throughput of a defocused highlight. |
| Three-tap sharpening | Chapter 17 | A discrete sharpening kernel with weights that sum to one. It produces frequency gain, overshoot, and noise amplification. |
| Phase-detection autofocus (PDAF) | Chapter 18 | Compare the signed shift between subpupil images to determine which direction to move. |
| Contrast-detection autofocus | Chapter 18 | Sample the image at several focus positions and maximize a specified sharpness measure. |
