# Sources

The text uses the book's own derivations and wording. Standards, white papers, and manufacturers' technical pages establish terminology, versions of formulas, and details of specific implementations. Product marketing cannot establish a general law of physics.

## Imaging Physics and Sensors

- Basler, [Line Source — Flash Window](https://docs.baslerweb.com/line-source#flash-window),
  “Rolling Shutter Cameras”, checked 22 October 2026. The common window runs from
  the last row's exposure start to the first row's exposure end. Chapter 6 derives
  this interval intersection and the exposure from a finite rectangular flash;
  its fixed-mean PWM calculation is a separate teaching model.
- Nikon, [High Speed Sync](https://www.nikonusa.com/learn-and-explore/c/tips-and-techniques/high-speed-sync-a-flash-technique-to-add-a-pro-touch-to-your-photographs),
  “How It Works”; Canon, [Speedlite EL-5 (Ver.2) — High-Speed Sync](https://cam.start.canon/en/A014/manual/html/UG-02_Advanced_Flash_0050.html),
  document D461-021, “Caution”, checked 22 October 2026. Nikon describes the pulse
  train during shutter travel; Canon states that the guide number decreases at
  faster shutter speeds. Chapter 6 uses ideal pulses to explain timing, while
  leaving device waveforms, output and trigger tolerances to the product documentation.

- John Tsitsiklis and Patrick Jaillet, MIT *Introduction to Probability*, Spring 2018,
  [Lecture 22: The Poisson Process](https://ocw.mit.edu/courses/res-6-012-introduction-to-probability-spring-2018/d92a00a2bc9d20d84ad11d43be0e7ae0_MITRES_6_012S18_L22.pdf)
  and [Lecture 23: More on the Poisson Process](https://ocw.mit.edu/courses/res-6-012-introduction-to-probability-spring-2018/5dc3b904bffcf92b4e5ec6c67d603414_MITRES_6_012S18_L23.pdf),
  topics “Distribution of interarrival times” and “Merging and splitting”. Chapter 2
  derives thinning and conditional variance in the text; the simulation samples
  independent exponential waiting times and Bernoulli marks rather than Gaussian counts.
- Stuart Kleinfelder, SukHwan Lim, Xinqiao Liu and Abbas El Gamal,
  [A 10k FPS 0.18 µm CMOS Digital Pixel Sensor with Pixel-Level Memory](https://isl.stanford.edu/~abbas/group/papers_and_pub/isscc2001slides.pdf),
  ISSCC 2001 slides, slide 7, “Single Slope ADC Operation”. The source fixes the ramp,
  comparator and latch mechanism. It describes pixel-level ADCs with Gray counters;
  Chapter 3's shared-column drawing and binary counter are an ideal teaching model,
  not a reproduction of that architecture or its measured performance.

- James R. Janesick, *Photon Transfer*, SPIE Press, 2007.
- James R. Janesick, *Scientific Charge-Coupled Devices*, SPIE Press, 2001.
- Gerald C. Holst and Terrence S. Lomheim, *CMOS/CCD Sensors and Camera
  Systems*, 2nd ed., JCD Publishing/SPIE Press, 2011.
- Eric R. Fossum, “CMOS Image Sensors: Electronic Camera-on-a-Chip,”
  *IEEE Transactions on Electron Devices* 44(10), 1997, pp. 1689--1698.
- Eric R. Fossum and Donald B. Hondongwa, [“A Review of the Pinned Photodiode
  for CCD and CMOS Image Sensors”](https://digitalcommons.dartmouth.edu/facoa/2423/),
  *IEEE Journal of the Electron Devices Society* 2(3), 2014, pp. 33--43,
  DOI 10.1109/JEDS.2014.2306412. Background for the functional 4T/PPD sequence;
  the interactive readout model is an idealized calculation, not a circuit simulation.
- Albert J. P. Theuwissen, *Solid-State Imaging with Charge-Coupled Devices*,
  Kluwer, 1995.
- European Machine Vision Association, [EMVA Standard 1288, Release 4.0 Linear](https://www.emva.org/wp-content/uploads/EMVA1288Linear_4.0Release.pdf),
  16 June 2021, §§2.1, 2.4--2.5 and 3.1, especially the photon transfer
  relation, Eq. (15), and dark-current variance, Eq. (30). The official PDF was
  read on 17 October 2026. Chapter 4 uses this linear model. The separate
  [Release 4.0 General](https://www.emva.org/wp-content/uploads/EMVA1288General_4.0Release.pdf)
  addresses broader camera responses; it must not be cited as if it were the same derivation.
  The paired-flat-field interactive also uses §2.5, Eqs. (16)--(18), for mean
  subtraction and half the difference variance. It uses the N−1 sample denominator
  for its small ROI and declares its own simulation and fit-selection conditions.
  The repeated-PTC lesson uses the same recorded moments across 24 independently
  resampled acquisitions conditional on one fixed ROI response map. Its parameter
  sample SD, observed-only refitting and known-truth comparisons are book-local
  calculations, not confidence intervals or a standard conformity evaluation.
  The correlation/calibration tab is a separate Gaussian random-effects teaching
  model. Its per-frame row/column noise, two-way variance estimates and shared-dark
  covariance are derived in Chapter 4; they are not presented as the standard's
  fixed spatial-nonuniformity measurement or a conformity implementation.
- Hamamatsu Photonics, [Photon Number Resolving Camera Technology](https://camera.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/sys/SCAS0149E_qCMOS_whitepaper.pdf),
  sections on BSI, DTI, QE, noise and MTF.
- Sony Semiconductor Solutions, [Pregius/Pregius S Global Shutter Technology](https://www.sony-semicon.com/en/technology/industry/pregius.html).
- Sony Corporation, [Next-generation Back-Illuminated CMOS Image Sensor](https://www.sony.com/en/SonyInfo/News/Press/201201/12-009E/),
  23 January 2012, “About stacked CMOS image sensors”; and Sony Semiconductor
  Solutions, [Pregius S development interview](https://www.sony-semicon.com/en/feature/2021020201.html),
  2 February 2021, “Schematic cross section of chip”. Checked 18 October 2026.
  These fix the depicted light-entry side, front-side wiring and separate pixel/
  logic chip relation in Chapter 6. The animated cross sections are functional
  teaching drawings, not process masks, measured optical paths or performance models.
- Brian Guenter et al., [“Highly curved image sensors: a practical approach for
  improved optical performance”](https://www.microsoft.com/en-us/research/publication/highly-curved-image-sensors-practical-approach-improved-optical-performance/),
  *Optics Express* 25(12), 2017, pp. 13010--13023.

## Exposure, ISO, and Computational Imaging

- Bartlomiej Wronski et al., [“Handheld Multi-Frame Super-Resolution”](https://arxiv.org/abs/1905.03277),
  *ACM Transactions on Graphics* 38(4), 2019, Article 28, DOI
  [10.1145/3306346.3323024](https://doi.org/10.1145/3306346.3323024);
  [author project](https://sites.google.com/view/handheld-super-res/).
  Background for obtaining complementary samples from shifted CFA bursts. Chapter 8's
  finite one-dimensional Fourier problem, Gaussian/box forward model, rank witnesses
  and least-squares solver are derived separately; they do not reproduce the paper's
  raw alignment, reconstruction or robustness pipeline. Public author summary and
  bibliographic record checked 18 October 2026.
- ISO, [ISO 12232:2019, Photography -- Digital still cameras -- Determination
  of exposure index, ISO speed ratings, standard output sensitivity, and
  recommended exposure index](https://www.iso.org/standard/73758.html), edition 3,
  together with [Amendment 1:2020, determination of encoding-relative sensitivity
  (ERS)](https://www.iso.org/standard/79168.html). The base standard was confirmed
  in 2024 and remained published when checked on 17 October 2026. This check
  covers the public catalogue and scope, not the purchased conformity text.
- Samuel W. Hasinoff et al., [“Burst photography for high dynamic range and
  low-light imaging on mobile cameras”](https://research.google/pubs/burst-photography-for-high-dynamic-range-and-low-light-imaging-on-mobile-cameras/),
  *ACM Transactions on Graphics* 35(6), 2016.
  The book's horizontal gradient-correlation example is a separate teaching algorithm;
  it does not reproduce this paper's constant-exposure FFT alignment and burst pipeline.
  The added two-dimensional example directly searches normalized intensity correlation
  on a fixed common support, with bilinear observation sampling. Equation (8.2b),
  sign conventions, failure cases and known-shift comparisons are derived and checked
  in this book; it is not an implementation of the paper's alignment method.
- Paul E. Debevec and Jitendra Malik, [“Recovering High Dynamic Range Radiance
  Maps from Photographs”](https://people.eecs.berkeley.edu/~malik/papers/debevec-malik97.pdf),
  SIGGRAPH 1997.
- Sony Semiconductor Solutions, [Hybrid Frame-HDR](https://www.sony-semicon.com/en/technology/mobile/hf-hdr.html),
  for a concrete combination of conversion-gain and multi-frame HDR.
- Canon, [Dual Gain Output Sensor White Paper](https://downloads.canon.com/cinemaeos/DGO-Sensor-White-Paper.pdf),
  2020, printed pp. 3–5, especially Figure 4 and “Implementation of the Dual Gain
  Settings on Each Photodiode Output”, as a concrete sequential dual-readout
  implementation. Chapter 5 derives its own shared-charge covariance and fusion
  equations; its Gaussian noise levels, voltage limits and clipping selector are
  declared teaching assumptions, not measured Canon parameters.

## Log, RAW, and Color Encoding

- Bryce E. Bayer, [“Color imaging array”, US3971065A](https://patents.google.com/patent/US3971065A/en),
  published 20 July 1976, preferred interleaved green/red/blue layout.
  Chapter 7 derives its RGGB sampling cosets, reciprocal-lattice frequency cells
  and phase corrections directly; the neutral-sinusoid and bilinear examples
  do not reproduce a proprietary demosaicing pipeline.
  The multi-frequency extension superposes three declared sinusoidal components,
  derives Gaussian/box responses, and constructs channel-specific effective-image
  aliases after filtering. Equality is checked on every actual CFA sample, while
  interpolation error is evaluated separately on a common interior region.
- ARRI, [ARRI LogC4 Logarithmic Color Space Specification](https://www.arri.com/resource/blob/278790/db65b86066de1f74852edb8f15acf082/2023-05-arri-logc4-specification-data.pdf),
  23 January 2025 revision, §3.1 hardware EI gain and §4.1 EI-independent decoding curve.
- ARRI, [Dynamic Range White Paper](https://www.arri.com/resource/blob/295460/e10ff8a5b3abf26c33f8754379b57442/2022-09-28-arri-dynamic-range-whitepaper-data.pdf),
  28 September 2022, Table 4 and the Log C encoding section;
  includes the ALEXA 35 high-EI encoding limit described in that implementation.
- Sony, [Help Guide for Creators: Base ISO](https://helpguide.sony.net/di/pp/v1/en/contents/TP1000756719.html)
  and [Gamut](https://helpguide.sony.net/di/pp/v1/en/contents/TP1000756714.html).
- Adobe, [Digital Negative (DNG) Specification 1.7.1.0](https://helpx.adobe.com/content/dam/help/en/camera-raw/digital-negative/jcr_content/root/content/flex/items/position/position-par/download_section_733958301/download-1/DNG_Spec_1_7_1_0.pdf),
  September 2023; [official download page](https://helpx.adobe.com/camera-raw/desktop/dng-and-file-formats/digital-negative.html).
  The official PDF was read on 17 October 2026: ColorMatrix1/2, p. 33;
  ForwardMatrix1/2, pp. 52--53; raw linearization and normalization, Chapter 5,
  p. 99; colour processing, Chapter 6, pp. 100 onward. ColorMatrix maps XYZ to
  reference camera coordinates; ForwardMatrix maps white-balanced camera colours to D50 XYZ.
  Rechecked 18 October 2026 for the generated 32×32 teaching DNG: Chapters 3–5
  (uncompressed TIFF storage, CFA, version, black/white and normalization tags).
  Its virtual identity ColorMatrix is not a measured camera profile. LibRaw also
  independently decodes every stored sample; no SDK code or external image is redistributed.
- Yuteng Zhu and Graham D. Finlayson, [“Designing a Color Filter via Optimization
  of Vora-Value for Making a Camera more Colorimetric”](https://arxiv.org/abs/2005.06421),
  2020 preprint, introduction and §2, for the Luther condition and spectral
  sensitivity subspaces. Chapter 7 gives its own integral-form matrix criterion and proof.
  Its four-band metamerism example declares ideal box responses rather than borrowing
  measured sensitivities or CIE functions. Null-space construction, changed illuminant
  and response comparisons, and quadrature checks belong to this teaching model.
- ITU-R, [Recommendation BT.2100-3](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.2100-3-202502-I!!PDF-E.pdf),
  February 2025, Tables 4–5 and Annex 1: PQ display-light units, HLG relative
  scene encoding, and the roles of OETF, EOTF and OOTF. Chapter 9 distinguishes
  these signal paths without specifying a complete HDR mastering workflow.
- Apple, [Apple ProRes RAW White Paper](https://www.apple.com/final-cut-pro/docs/Apple_ProRes_RAW.pdf).
- Charles Poynton, *Digital Video and HD: Algorithms and Interfaces*, 2nd ed.,
  Morgan Kaufmann, 2012.
- R. W. G. Hunt and M. R. Pointer, *Measuring Colour*, 4th ed., Wiley, 2011.

- Nikon, [Moiré & False Colour](https://cdn-4.nikon-cdn.com/en_CA/o/CBTZ8ZQ3AzZ4Pm9E2GAU8EKdTa4/PDF/Moire_and_False_Colour.pdf),
  p. 3, Functions of Nikon D800/D800E optical low-pass filter. Two directional splitting
  stages and a wave plate illustrate four-image separation; the D800E diagram illustrates
  cancellation of the separation. Chapter 12 derives an ideal equal-weight incoherent
  translation kernel, not that camera's measured separation distances or polarization prescription.
- NDK, [Optical Component — Product Lineup](https://www.ndk.com/en/products/optics/products/),
  optical low-pass filter and quartz crystal wave plate entries. Birefringent separation
  into ordinary and extraordinary rays is the material mechanism; the book's numerical
  spacing and equal branch weights are declared teaching inputs.

## Mathematical Tools for Fourier Analysis

- MIT, [18.103 Fourier Integrals on L²(R) and L¹(R)](https://ocw.mit.edu/courses/18-103-fourier-analysis-fall-2013/d95e4644254e96ffe92a970c5ed65b0e_MIT18_103F13_fourierint1.pdf),
  Fall 2013, pp. 1–2, Corollaries 1–2 and Proposition 1: Plancherel extension and
  agreement with the integral transform on L¹∩L². The notes use angular frequency;
  Appendix A uses cycles per unit length, removing the 2π norm factor by a change
  of variable. Applying the one-dimensional result in both coordinates gives the
  two-dimensional identity used here; its inner-product form follows by polarization.
  The theorem is an external input. Chapter 12 derives pupil autocorrelation from
  it and the translation identity, with its own physical scaling and sign convention.

## Repeated Experiments and Statistics

- NIST/SEMATECH, *e-Handbook of Statistical Methods*,
  [§3.2.3.3 Two-Way Nested ANOVA](https://itl.nist.gov/div898/handbook/ppc/section2/ppc233.htm),
  model and nested sum-of-squares table; and
  [§7.4.4 What are variance components?](https://itl.nist.gov/div898/handbook/prc/section4/prc44.htm),
  random effects, expected mean squares and negative method-of-moments estimates.
  Read 18 October 2026. Chapter 17 states its balanced independent Gaussian model,
  derives its mean-variance budget and three moment estimates, and compares fresh
  complete synthetic studies with the known inputs. Raw negative estimates are
  displayed as estimates, not physical negative variances; no REML or confidence
  intervals are implemented. Focus selection uses the book's declared Gaussian
  response and a separate validation measurement, not measured lens data.

## Geometrical Optics, Fourier Optics, and Lenses

- Edmund Optics, [An In-Depth Look at Spherical Aberration Compensation Plates](https://www.edmundoptics.com/knowledge-center/application-notes/optics/an-in-depth-look-at-spherical-aberration-compensation-plates/),
  discussion surrounding Eq. (4), checked 22 October 2026. This supports the
  presence of plate-induced spherical aberration in a converging beam. Chapter 13
  derives its focus shift from exact two-interface Snell geometry and compares
  it with an independent direction-vector construction.
- Thomas J. Fellers and Michael W. Davidson, Nikon MicroscopyU,
  [Coverslip Correction](https://www.microscopyu.com/microscopy-basics/coverslip-correction),
  checked 22 October 2026. The dependence on glass thickness, refractive index
  and objective design provides a documented example of lens/medium matching.
  Chapters 13 and 18 use that principle without transferring microscope thickness
  or numerical-aperture limits to photographic lenses.

- Delft University of Technology, *Advanced Optical Imaging*,
  [Chapter 7: Coherent optical imaging](https://qiweb.tudelft.nl/aoi/coherentimaging/coherentimaging/),
  §§7.1–7.2, and [Chapter 8: Wavefield aberrations](https://qiweb.tudelft.nl/aoi/wavefieldaberrations/wavefieldaberrations/),
  §§8.1.1 and 8.3, checked 18 October 2026. Scalar propagation, pupil phase and
  Zernike background for the Chapter 13 aperture comparison. The book derives its
  own fixed-scale detector-displacement sign from propagation to f+Δz, rather than
  identifying it with the lecture's compensating-lens phase. Equal-area polygon
  boundaries, finite FFT normalization and independent polar quadrature are local
  calculations; no continuous PSF is claimed exact from Parseval alone.
- Matt Pharr, Wenzel Jakob and Greg Humphreys, *Physically Based Rendering*,
  4th ed., [§9.3: Specular Reflection and Transmission](https://www.pbr-book.org/4ed/Reflection_Models/Specular_Reflection_and_Transmission),
  checked 18 October 2026. Reflection, Snell and dielectric Fresnel relations for
  Chapter 15. The two-singlet prescription, selected double-reflection paths,
  cap intersections, aperture tests and global-slope paraxial comparisons are this
  book's own teaching construction. It is a discrete meridional power model,
  not a complete flare renderer or an irradiance estimate over a two-dimensional pupil.
- Max Born and Emil Wolf, *Principles of Optics*, 7th expanded ed., Cambridge
  University Press, 1999.
- Joseph W. Goodman, *Introduction to Fourier Optics*, 4th ed., W. H. Freeman,
  2017.
- MIT, [2.71/2.710 Optics, Lecture 25 review notes](https://live.ocw.mit.edu/courses/2-71-optics-spring-2014/ecd8b4c1c7717a31e961837de299879b_MIT2_71S14_lec25_notes.pdf),
  Nick Fang, 12 May 2014, §§C–E (pp. 5–8): negative-sign Fourier convention,
  Fraunhofer propagation, coherent amplitude and incoherent intensity transfer.
  Chapters 12–13 use this scalar framework; the disk normalization, four explicitly
  defined wavefront modes, defocus sinc-squared reference and finite-grid checks
  are worked out for this book. The staged display is a calculation sequence,
  not propagation time or a prescription-based lens simulation.
  The two-dimensional image extension fixes a 32-cell pupil, 4-fold padding and
  1.1 μm image grid, and declares its renormalized finite 33×33 PSF. Zero-padded
  linear convolution is compared with direct spatial sums. Pixel averages refer
  to the declared piecewise-constant fine grid, not exact continuous propagation;
  PSF truncation and the final image crop are reported separately.
- Warren J. Smith, *Modern Optical Engineering*, 4th ed., McGraw-Hill, 2008.
- Rudolf Kingslake and R. Barry Johnson, *Lens Design Fundamentals*, 2nd ed.,
  Academic Press, 2010.
- MIT, [6.161 Geometric Optics notes](https://web.mit.edu/6.161/www/Geometric-Optics-9-07.pdf),
  §§2.2--2.2.2: cascaded ray-transfer matrices, the B = 0 imaging condition and
  two-lens systems. Chapters 11 and 16 use height followed by reduced angle;
  the interactive independently traces thin-group angle kicks and translations in air.
- Zichao Fan et al., [Paraxial design of four-component zoom lens system with fixed
  distance between focal points by matrix optics](https://arxiv.org/abs/2102.09319),
  revised 2022. Background for constraining zoom trajectories by matrix elements;
  Chapter 16 derives a separate three-thin-group example and does not reproduce
  this paper's four-component design or aberration optimization.
- Nikon, [Image Stabilization: Technology Overview](https://www.nikon.com/company/technology/technology_fields/software_and_systems/image_stabilization/),
  for lens-shift and sensor-shift mechanisms and coordination. The interactive
  derives its own affine thin-group and delayed-sinusoid model; it uses no
  manufacturer controller parameters or claimed stabilization-stop figures.
- Ansys, [OpticStudio User Guide: Back Focal Length](https://ansyshelp.ansys.com/public/Views/Secured/Zemax/v251/en/OpticStudio_User_Guide/OpticStudio_Help/topics/Back_Focal_Length.html),
  for the last optical surface reference used for back focal length in Chapter 11.
- Edmund Optics, [Telecentric Design Topics](https://www.edmundoptics.co.uk/knowledge-center/application-notes/imaging/telecentric-design-topics/),
  for entrance and exit pupils as images of the aperture stop in Chapter 11,
  and the distinction between object-space, image-space and double telecentricity
  in Chapter 16. The two-lens interactive derives its own pupil conjugates and
  separates chief-ray scale from defocus; it uses no product accuracy claims.
- Virendra N. Mahajan, *Optical Imaging and Aberrations*, SPIE Press.
- Virendra N. Mahajan, [“Strehl ratio for primary aberrations: some analytical results
  for circular and annular pupils”](https://opg.optica.org/josa/abstract.cfm?uri=josa-72-9-1258),
  JOSA 72, 1258–1266 (1982), abstract and Table 1: small-aberration approximation
  and its reference-point/balancing conventions. Chapter 13 derives the on-axis
  second-order expansion and does not infer an exact peak search from RMS alone.
- Virendra N. Mahajan, [“Line of sight of an aberrated optical system”](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-2-6-833),
  JOSA A 2, 833–846 (1985), abstract and Table 1: peak, centroid and reference-origin
  irradiance are distinct for coma. Chapter 13 explicitly separates a fixed-plane
  peak-ratio convention from its fixed-origin readout S₀. Article tables/abstracts
  were checked; no claim is made to have accessed the paywalled full texts.
- Ansys, [OpticStudio 2025 R2 User Guide: Seidel Coefficients](https://ansyshelp.ansys.com/public/Views/Secured/Zemax/v252/en/OpticStudio_User_Guide/OpticStudio_Help/topics/Seidel_Coefficients.html),
  for the distinction and conversion between third-order ray and fourth-order
  wavefront aberration coefficients used in Chapter 13.
- Nikon, [NIKKOR Lens Glossary: Multi-focusing system](https://imaging.nikon.com/imaging/lineup/lens/glossary/),
  and Kouichi Ohshita, [NIKKOR Thousand and One Nights No. 84](https://imaging.nikon.com/imaging/information/story/0084/index.html),
  especially the close-range-correction discussion. Background for multiple
  independently moving groups and close-range aberration correction. Chapter 16
  derives a separate paraxial focus/angular-scale example; it does not reproduce
  the optical prescription or the reported lens rendering.
- Edmund Optics, [Depth of Field and Depth of Focus](https://www.edmundoptics.com/knowledge-center/application-notes/imaging/depth-of-field-and-depth-of-focus/).
  Background for geometric ray-cone acceptance versus resolution and diffraction.
  Chapter 16 derives its own thin-lens near/far/hyperfocal formulas and checks
  them using independent edge-ray roots; no product depth specification is used.
- H. Angus Macleod, *Thin-Film Optical Filters*, 4th ed., CRC Press, 2010.
- Steven J. Byrnes, [Multilayer optical calculations, arXiv:1603.02720v5](https://arxiv.org/abs/1603.02720v5),
  2020-12-30, §§2--4 and Appendix A: Snell angles, s/p Fresnel fields, coherent layers,
  Poynting normalization and the sign of reflected p amplitudes. Chapter 15 compares
  characteristic matrices for tangential E with a separate full-vector Fresnel recursion,
  at normal and oblique incidence. The book uses real constant indices, propagating waves
  and a semi-infinite substrate; TIR, absorption and evanescent layers are excluded.
  Its +i matrix follows exp(+iωt), conjugating the phase convention in the paper;
  p amplitudes are converted to the same tangential-field basis before comparison.
- I. A. Erteza, [Diffraction efficiency analysis for multi-level diffractive optical
  elements](https://digital.library.unt.edu/ark:/67531/metadc620317/m1/8/),
  Sandia report, November 1995, §2.1.2, p. 4: diffraction-order efficiencies from
  Fourier coefficients of a stepped phase grating. Chapter 15 derives its own
  constant-index, scalar local-grating model and compares exact interval integrals
  with midpoint quadrature; it does not model a manufactured radial PF lens.
- SCHOTT, optical glass data sheets for
  [N-BK7](https://media.schott.com/api/public/content/41e799d0bf874807a0bb8e702fbb75b5?v=54856406)
  and [N-F2](https://media.schott.com/api/public/content/061f3156c83a44ed9220770b0f65a869?v=d69b35e0),
  especially the Sellmeier constants, reference-line indices and relative partial
  dispersion. Chapter 14 stores the numerical coefficients locally, uses wavelengths
  in µm in the formula, and limits the demonstration to 435.83--700 nm. The catalog
  values are material inputs; the chosen lens powers do not reproduce a manufactured lens.
- Carl Zeiss Camera Lens Division, [How to Read MTF Curves](https://lenspire.zeiss.com/photo/app/uploads/2018/04/Article-MTF-2008-EN.pdf).
- ISO, [ISO 12233:2024, Digital cameras -- Resolution and spatial frequency
  responses](https://www.iso.org/standard/88626.html), edition 5.
- Peter D. Burns, [“Slanted-Edge MTF for Digital Camera and Scanner Analysis”](https://www.imaging.org/common/uploaded%20files/pdfs/Papers/2000/PICS-0-81/1621.pdf),
  IS&T PICS 2000, pp. 135--138, especially the discrete derivative and noise-bias
  sections. Used for the error analysis in Chapter 17, not as a substitute for
  the complete 2024 ISO test requirements.
  The edge-fitting interactive follows the derivative-centroid and linear-fit outline
  on pp. 135--136, with locally declared smoothing, support and rejection thresholds.
- Nikon, [Aberration Correction](https://www.nikon.com/company/technology/technology_fields/optics/aberration_correction/)
  and [Resin for Phase Fresnel Lenses](https://www.nikon.com/company/technology/technology_fields/materials/phase_fresnel_lens/).
- Nikon Research Report Vol. 4 (2022), [chromatic-aberration correction with
  glass maps and partial dispersion](https://www.nikon.com/company/technology/nrr/pdf/nrr_vol4_2022_04_e.pdf).
- Canon, [Interchangeable Lens Technologies](https://global.canon/en/technology/canon-tech/tech/iclenses/)
  and [Fluorite Lenses](https://global.canon/en/c-museum/special/exhibition2.html).
- Zeon (Japan), [Cyclo Olefin Polymer optical resin resources](https://www.zeon.co.jp/business/enterprise/resin/cop/).

## Scope of the Standards Coverage

Copyright or access restrictions apply to the full specifications of ISO 12232:2019/Amd 1:2020, ISO 12233:2024, CIE colorimetric standards, and several encoding standards. The book restates the definitions needed for the main text and other details readers can verify publicly, without reproducing standards text. Compliance testing, tolerances, and equipment certification require the full standards and fall outside the book's scope.

## Further Sources for Interactive Demonstrations

- Analog Devices, [MT-010: The Importance of Data Converter Static Specifications](https://www.analog.com/media/en/training-seminars/tutorials/mt-010.pdf),
  pp. 4–7, Figures 5–8: INL reference-line choices and DNL code widths. Chapter 3
  declares its own monotone quadratic ramp, fixed-endpoint threshold reference and
  column offsets, then derives exact code-width and threshold errors. No measured ADC
  performance or missing-code behavior is inferred from that example.
- ARRI, [ALEXA 35 SUP 1.1 User Manual](https://www.arri.com/resource/blob/282238/84d1df5e5269a799515446d37d10876a/user-manual-alexa-35-sup-1-0-data.pdf),
  §9.4, p. 39: EI, exposure normalization and middle-gray placement. Together with
  the January 2025 LogC4 specification §§3.1 and 4.1, this fixes the distinction between
  hardware gain and scene-linear decoding. Chapters 5/9 use a separate fixed-sensor,
  teaching-Log and hard-white Gamma chain; it is not an ARRI LUT or hardware reproduction.
- Irvine C. Gardner, [Validity of the Cosine-Fourth-Power Law of Illumination](https://nvlpubs.nist.gov/nistpubs/jres/39/jresv39n3p213_A1b.pdf),
  *Journal of Research of the National Bureau of Standards* 39 (1947), pp. 213–219,
  RP1824, especially §§II, IV.1 and Table 1. Finite uniform-pupil illumination and the
  limits imposed by pupil distortion and angle definitions. Chapter 1 derives its own
  disk and boundary integrals; the numerical test also checks the table's correction
  1.076 at 40° with sinα=0.25. The demonstration is not a real-lens vignetting prediction.
- MIT 2.71/2.710, [Lecture 6: Aperture stop, entrance and exit pupils](https://ocw.mit.edu/courses/2-71-optics-spring-2009/4579ef815b0fa56546a2c3861ff1a76b_MIT2_71S09_lec06.pdf), 2009-02-23, slides 3–6. The lecture covers aperture stops, pupil images on both sides of a system, and chief and marginal rays. Chapter 11 uses these definitions and derives the conjugate equations for two thin groups, constraints from physical apertures, and the intersection of disks at the entrance plane. The interactive generates ray paths from the book's model and uses original drawings.
- Ansys Optics, [How to model colored and Tristimulus Sources](https://optics.ansys.com/hc/en-us/articles/43071101853331-How-to-model-colored-and-Tristimulus-Sources), “Source modeling using measured spectra.” The source documents the use of multiple spectral lines and weights as input. Chapter 12 derives detector-signal weights, PSF and OTF superposition on a common image plane, and the phase of a lateral shift from Eqs. (12.9a)–(12.9b). The ray-tracing algorithm in the commercial software is outside the derivation.

## Further Sources on Lens Construction, Accessories, and Actuation

The technical pages and manuals below were checked on October 19, 2026. They establish the names of optical structures, the kinds of actuators actually used, and the conditions for compensation in particular products. The book specifies its own thin-group parameters, cropping models, and mass budgets in the chapters themselves.

- Nikon, Haruo Sato, [The Thousand and One Nights No.81: GN Auto NIKKOR
  45mm f/2.8](https://imaging.nikon.com/imaging/information/story/0081/),
  sections IV and VIII; [No.37: W-Nikkor 3.5cm f/2.5](https://imaging.nikon.com/imaging/information/story/0037/index.html),
  section II; and [No.89](https://imaging.nikon.com/imaging/information/story/0089/).
  Used for triplet/Tessar, six-element four-group double Gauss, and Sonnar/Gauss
  construction distinctions in Chapter 16. The interactive uses locally specified
  equivalent powers and spacings, without copying a glass prescription or claiming
  those groups predict the source lenses' aberrations.
- Nikon, [The Thousand and One Nights No.1: NIKKOR-O 2.1cm f/4](https://imaging.nikon.com/imaging/information/story/0001/).
  Construction background for the near-symmetric wide-angle discussion.
- Sony, [Breathing Compensation](https://helpguide.sony.net/ilc/2630/v1/en/contents/breathing.html)
  and [Catalyst Prepare: Lens breathing compensation](https://helpguide.sony.net/di-app/cpv3/v1/en/contents/0403_lens_breathing.html).
  The documented implementations use cropping and lens correction metadata, with
  model/mode limitations. Chapter 16 derives a separate planar affine example,
  provides estimation errors as controls, and distinguishes inverse image mapping
  from integration blur. It is not an implementation of either product's estimator.
- Nikon, [Using Teleconverters](https://www.nikonusa.com/learn-and-explore/c/tips-and-techniques/using-teleconverters);
  [Macro Adapter Ring BR-2A/BR-5 instruction sheet](https://cdn-1.nikon-cdn.com/kdb/lensacc/BR2ABR5UM.pdf),
  one page, English block. Used for multiplier/aperture conventions and reverse
  mounting. Chapter 18 derives its own negative thin-group converter and conjugate
  reversal; the parameters do not specify a manufactured accessory.
- Edmund Optics, [Schneider Macro Imaging Lenses](https://www.edmundoptics.com/f/schneider-macro-imaging-lenses/13668/)
  and [14.6 mm imaging-lens specification](https://www.edmundoptics.com/document/download/506550),
  fields “Focusing Range (image plane ~ object)” and “W.D (object ~ G1 lens)”.
  Used to distinguish sensor-referenced focusing distance, front-referenced working
  distance and conjugate-dependent macro use. Actual working distance needs its
  stated mechanical reference; it does not follow from focal length alone.
- Canon, [RF Lens World: Technology](https://files.canon-europe.com/files/webcontent/rf-lens-world/features/technology/index.html?pop=pop05),
  sections “Ring-type USM”, “Nano USM”, “STM”, “Voice Coil Motor (VCM)” and “DO Lenses”;
  [RF Super-telephoto Zoom Lens](https://global.canon/en/technology/canon-tech/tech/rf/),
  section “Achieving a faster, smoother AF drive”. Used for rotary versus linear
  ultrasonic output, leadscrew/geared STM and magnetic-force VCM, plus an example
  with independently driven focusing groups. No general brand ranking is inferred.
- Texas Instruments, [How to Improve Motion Smoothness and Accuracy of Stepper
  Motors, SLOA293A](https://www.ti.com/lit/an/sloa293a/sloa293a.pdf),
  September 2020, revised October 2021, §2.2.3, pp. 6–7. Used for microstep command
  resolution versus stopping accuracy and available incremental torque. The book's
  0.5 mm lead, 200 steps, 16 subdivisions and 8 μm backlash are teaching inputs.

- V. Bolborici, F. P. Dawson and M. C. Pugh,
  [A finite volume method and experimental study of a stator of a piezoelectric traveling wave rotary ultrasonic motor](https://www.math.utoronto.ca/mpugh/Prints/piezo_stator.pdf),
  *Ultrasonics* 54 (2014), pp. 809–820, DOI 10.1016/j.ultras.2013.10.005,
  §§1–2, especially p. 810 and Figures 1–3. Read 19 October 2026 for the piezoelectric/
  elastic ring, quadrature drive and friction-contact mechanism. Chapter 18 specifies
  its own six-order traveling wave and small-slope surface kinematics; it does not
  reproduce the paper's USR60 geometry, measured resonance or finite-volume model.
  Rotor motion uses a declared peak-contact no-slip reference, without a contact-load solver.

### Numerical Sources for the Lens Cross Sections in Chapter 16

The six examples below use the original tables' curvatures, center thicknesses, air gaps, and reference refractive indices. Calculate the focal length from each table first, then scale all lengths by the same factor to obtain 50 mm. The examples retain both the nominal focal lengths reported in the original tables and the focal lengths calculated from the published decimal values. The book specifies the clear apertures and any stops whose exact locations were unspecified, and lists them individually in the table.

- H. D. Taylor, [US568052A, *Lens*](https://patents.google.com/patent/US568052A/en),
  22 September 1896, Series IIIᵇ / Fig. 10, printed pp. 8–9. Three-element example,
  not the cemented four-element Fig. 8. Original convex/concave surface signs are
  converted to the book's centre-to-the-right-positive convention. The six radii
  become +17, −94.5, −56, +15.9, +362.3, −77 at the nominal 100-unit scale.
- P. Rudolph, [US721240A, *Photographic objective*](https://patents.google.com/patent/US721240A/en),
  24 February 1903, sole numerical example, printed p. 2. Four elements in three
  air-separated groups; the rear cemented pair retains its distinct indices and
  common curved interface. The table's b₁ and b₂ fix the stop location.
- J. G. Baker, [US2532751A, *Highly corrected objective having two inner divergent meniscus components between collective components*](https://patents.google.com/patent/US2532751A/en),
  5 December 1950, Example 2, printed p. 7. Six-element/four-group Gauss form;
  all lengths in the F=1 table are first multiplied by100. The book places its stop
  at the midpoint of the central air interval; no claim to reproduce the patent's
  complete full-field performance is made from this teaching aperture.
- L. Bertele, [US1998704A, *Photographic objective*](https://patents.google.com/patent/US1998704A/en),
  23 April 1935, Example I, printed p. 1. Six elements arranged as 1+3+2, rather
  than a seven-element Sonnar. The original scan confirms nD=1.6890 in the fourth
  glass and nD=1.5647 in the fifth; the middle cemented triplet remains intact.
- P. Angénieux, [US2649022A, *Wide-angle photographic objective lens assembly*](https://patents.google.com/patent/US2649022A/en),
  18 August 1953, Fig. 1 / Table I, printed p. 3. Six elements/five air-separated
  groups; the negative front meniscus and the remaining positive system are kept
  separate from the negative single element within that rear system.
- W. Merté, *Telephotographic objective*, US2171274, 29 August 1939, Fig. 1,
  [original patent reproduced in University of Arizona OPTI415 Homework1](https://wp.optics.arizona.edu/visualopticslab/wp-content/uploads/sites/52/2022/01/415HW1_2022.pdf),
  PDF p. 4, with stop placement specified in question3 on PDF p. 1. Five elements,
  three air-separated groups; the negative rear system includes a positive final
  singlet. The scan gives nD=1.55226 for L1 and1.58910 for L3.

Tables and relevant drawings read 19 October 2026. The book computes monochromatic
spherical-cap geometry, Snell paths and paraxial references from these inputs;
historical patent performance claims, tolerances, spectral data and product identity
are outside these calculations.


## Further Sources on Split Pupils, Off-Axis Pupils, and Discrete Processing

- Canon, July 2, 2013, [Dual Pixel CMOS AF technical description](https://global.canon/en/news/2013/jul02e.html). Background for paired photodiodes, phase detection with a split pupil, and contrast-detection scanning. Chapter 18 defines its own strip pupils, correlation search, and position-control parameters.
- Pharr, Jakob, and Humphreys, *Physically Based Rendering*, 3rd ed., [§6.4, especially §6.4.5](https://pbr-book.org/3ed-2018/Camera_Models/Realistic_Cameras). Background for clipping rays at each interface and finding the effective off-axis pupil. The book uses Goodman's framework for diffraction from a complex pupil formed by the intersection of two disks.
- VGG, [reference code for Hartley and Zisserman's *Multiple View Geometry*](https://www.robots.ox.ac.uk/~vgg/hzbook/code/). The routine for [deriving a homography from two cameras and a plane](https://www.robots.ox.ac.uk/~vgg/hzbook/code/vgg_multiview/vgg_H_from_2P_plane.m) provides a check on the planar mapping. The book gives its own pinhole projection, ray intersections, and occlusion tests.
- Imatest, [Sharpening](https://www.imatest.com/imaging/sharpening/). Measurement background for sharpening, response gain, overshoot, and noise. The book calculates the three-tap kernel, its discrete-time Fourier transform, and its noise variance directly.


## Continuous Aperture Integration

- Wuttke, 2021, [Numerically stable form factor of any polygon and polyhedron](https://pmc.ncbi.nlm.nih.gov/articles/PMC8056765/), §2. Background for reducing the continuous aperture Fourier integral to a sum over edges and handling removable singularities. The book derives and implements the result with its own Fourier sign convention.
- NIST DLMF, [§10.9, Eq. 10.9.2](https://dlmf.nist.gov/10.9#E2). The angular integral for the first-order Bessel function gives a stable continuous reference for the faint rings of a circular aperture. The demonstration also checks the power series, the small-argument limit, and an area integral taken over the aperture's chords.
