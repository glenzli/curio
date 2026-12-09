# Chapter 10. Still RAW, Video RAW, Compression, and Metadata

Open the same RAW file in two applications and the initial colors, shadow grain, and edge sharpness may differ. The stored samples are identical. The RAW processors chose different white balance, color transforms, demosaicing, and noise reduction. Saturation at capture and any lossy compression already applied place limits on those choices. To understand a RAW file, you need to know what the stored numbers mean and which processing steps took place before writing. Chapter 9 held the file codes fixed while varying monitoring settings. Here we check the data against the samples, tags, and decoding steps themselves.

## 10.1 Six Properties That Describe RAW

**Definition 10.1 (RAW data contract).** In this book, RAW is a camera-specific data contract intended for later development. Describing a RAW file takes at least six pieces of information.

1. **Sampling state.** Mosaiced, binned, full RGB, or demosaiced linear.
2. **Response.** Linear sensor values, piecewise linear, Log, or nonlinear compression.
3. **Numeric representation.** Effective bit depth, packed bit depth, integer or floating-point representation, and black and white levels.
4. **Compression.** Uncompressed, lossless, or lossy, with intraframe or interframe coding as applicable.
5. **Processing already applied.** Defective-pixel correction, dark-frame correction, lens shading correction, noise reduction, sharpening, and HDR fusion.
6. **Metadata.** CFA, exposure, suggested white balance, color matrices, lens information, timecode, and integrity checks.

“12-bit RAW” answers only part of the third question.

## 10.2 The Structure of a Still RAW File

A typical Bayer RAW stores one value per photosite plus the metadata needed to interpret those values. A decoder typically follows this sequence.

$$
\begin{aligned}
\text{packed codes}
&\rightarrow \text{decompression and linearization}\\
&\rightarrow \text{black-level and bad-pixel correction}\\
&\rightarrow \text{demosaicing}\\
&\rightarrow \text{white balance and color matrix}\\
&\rightarrow \text{denoising, tone mapping, and output encoding}.
\end{aligned}
$$

DNG is built on the TIFF/EP structure and can store the CFA pattern, BlackLevel, WhiteLevel, a linearization table, color matrices, a noise model, previews, and more. It also supports demosaiced LinearRaw, so a `.dng` extension alone does not establish that the data are still a sensor mosaic.

![Figure 10.1. RAW development and the steps that can be chosen again](figures/numbered/10_raw_pipeline.svg)

*Figure 10.1. The arrows show a typical logical order. Individual cameras can perform steps at different points in the pipeline. If a step has already been applied irreversibly before writing, later processing can only adjust the result. The original samples are no longer available for rerunning that step.*

When reading DNG, check at least the following tag families. A tag gives the decoder a declared value. Calibration accuracy and any additional processing before writing still need to be considered.

| Tag or tag family | What it describes | Consequences if missing or misread |
|---|---|---|
| CFARepeatPatternDim, CFAPattern | Color-filter arrangement at the photosites | Misidentified channel positions and incorrect demosaicing |
| BlackLevel, BlackLevelRepeatDim | Per-channel or repeating black levels | Shadow color casts and incorrect linear ratios |
| WhiteLevel | Effective white point of the current samples | Incorrect normalization and highlight reconstruction |
| LinearizationTable | Lookup from stored codes to linearized samples | Nonlinear codes treated as linear exposures |
| ActiveArea, DefaultCrop | Optically masked area, active area, and recommended crop | Masked pixels included in the image or incorrect dimensions |
| AsShotNeutral | Recommended neutral channel ratios at capture | Loss of the starting white balance, while the RAW samples remain available |
| ColorMatrix1/2, CalibrationIlluminant1/2 | Matrix from XYZ to the reference camera's native channels under the specified calibration illuminant | Incorrect colorimetric transform if the direction is reversed |
| ForwardMatrix1/2 | Forward matrix from white-balanced camera channels to D50 XYZ | A direct substitution for ColorMatrix gives the wrong transform |
| NoiseProfile | Signal-dependent noise model | Loss of camera-specific guidance for noise reduction and uncertainty estimates |
| OpcodeList1/2/3 | Corrections at specified stages | Defective-pixel, gain-map, or geometric corrections may be skipped |

The name ColorMatrix is particularly easy to misread. In the Adobe DNG specification it maps XYZ to the reference camera's native space. ForwardMatrix maps white-balanced camera values to D50 XYZ. The full pipeline also involves CameraCalibration, AnalogBalance, white balance, and any required chromatic adaptation. The camera-to-XYZ matrix $M$ in Chapter 7 cannot simply be read from a ColorMatrix tag. The mapping direction, reference white point, and white balance state of the input all have to match. See the DNG entry in the [source references](SOURCES.md) for the relevant parts of the specification.

**Example 10.2 (Normalization using black and white levels).** Suppose a RAW sample has been linearized according to the specification and has value $y=5000$ DN, with channel black level $B=512$ and white level $W=15\,360$. Its normalized linear value is

$$
x=\frac{y-B}{W-B}
=\frac{4488}{14848}\approx0.3023.
$$

Dividing directly by $2^{14}-1$ would count the black offset as exposure and give incorrect shadows and channel ratios. For a file with a LinearizationTable, look up the sample first, then apply the black and white levels on the linearized scale specified by the format. Evaluate position-dependent row, column, or repeating black levels from the tags. A single constant can miss those variations.

When black level varies with position, the DNG normalization denominator is WhiteLevel minus the maximum computed black level for that sample plane. The denominator in Example 10.2 therefore generalizes to the plane's maximum computed black level even though the value subtracted from each pixel can vary. See Chapter 5, page 99, of DNG 1.7.1.0 for the processing order.

Small negative values after black-level subtraction are part of the noise distribution. Clipping them to zero early biases the shadow mean upward. For zero signal with Gaussian noise $Z\sim\mathcal N(0,\sigma^2)$, clipping gives

$$
\mathbb E[\max(Z,0)]
=\int_0^\infty\frac{z}{\sqrt{2\pi}\sigma}
e^{-z^2/(2\sigma^2)}\,dz
=\frac{\sigma}{\sqrt{2\pi}}>0.                           \tag{10.3}
$$

Keep signed or floating-point intermediates for noise measurements and multiframe averaging. How to handle the black end for display is a separate choice. Use the white-level tag for the current mode as well. The largest integer in the container can differ from the valid white code.

### A Small DNG You Can Verify Sample by Sample

[Download the sample DNG](../../interactives/dng-inspector/sample.dng). It was generated for this book and stores a 32×32 RGGB array as uncompressed 16-bit little-endian integers, with white level 4095 and black level 64. All 1024 codes are known. The first sample is 32, so signed normalization retains a value below black. The next two samples, 64 and 4095, check zero and white. The file is distributed under the book's license for examining the layout and sample values.

The experiment starts at sample 0, below black. Follow the highlighted bytes to its integer value, then check the signed result after black-level subtraction. Choose **White-Level Sample** to verify the white point. Finally, switch between **Wrong Byte Order** and **Ignore Black Level** and identify whether each error occurs when reading the integer or interpreting the sample.

<div data-mb-component="dng-inspector">

![Interactive inspection of IFD tags, CFA samples, and black and white levels in a miniature DNG](figures/experiments/dng-inspector/fallback.svg)

*Interactive inspection of a real TIFF byte stream. Read the image file directory (IFD), strip offsets, CFA, and black and white levels, then compare every value with the generated array. Cell colors and letters mark the CFA channels. Each number is the RAW sample value in DN at that site.*

</div>

The example sets ColorMatrix1 to the identity to make the tag layout easier to check. Real colorimetric conversion requires the camera's calibration. The tag definitions follow Chapters 3–5 of the [Adobe DNG 1.7.1.0 specification, September 2023](https://helpx.adobe.com/content/dam/help/en/camera-raw/digital-negative/jcr_content/root/content/flex/items/position/position-par/download_section_733958301/download-1/DNG_Spec_1_7_1_0.pdf), and the sample uses only compatible fields already present in earlier versions. Inspect the sample bytes, then enable **Wrong Byte Order**. The decoded integer changes. Ignoring black level changes normalization alone and leaves the file sample the same. These two errors occur at different stages even if both eventually affect RAW color.

This parser handles the sample's single IFD and single strip. Compressed DNG additionally requires the corresponding decoder. The parsed results can be compared code by code with the 1024 known samples. LibRaw was also used to read the same file independently.

### Running Example from Stored Integer to Electron Scale

Take the 1588 DN from the [same mean-signal example](00_preface_scope_and_measurement.md). In a 16-bit unsigned little-endian container, the two bytes are `34 06` in hexadecimal. The wider container still holds a 14-bit effective code range. With the example tags $B=0,W=16383$, linear normalization gives 0.09693 as before. Multiplying by 32,000 e⁻ gives about 3101.75 e⁻. With unrounded values, the difference from the unquantized mean is about 0.74 e⁻, within half a code step of about 0.977 e⁻.

This round-trip check concerns deterministic rounding. Estimating random read noise requires a different measurement. The downloadable DNG above uses its own black and white levels and sample array, so examine that file using its own tags. One exercise follows a signal through a round trip, and the other shows how to interpret a real file structure.

## 10.3 Bit Depth, Packing, and Effective Precision

Twelve-bit samples can be packed into a tight bitstream or stored in 16-bit words. A word occupies two bytes while holding just 12 bits of valid data. Conversely, a sensor ADC may deliver 14 bits with several low bits dominated by noise. Random dither can make some sub-code information accessible through averaging, even when the effective precision of one sample falls below its nominal bit depth.

![Figure 10.2. Two 12-bit samples packed into three bytes](figures/numbered/10_raw_bit_packing.svg)

*Figure 10.2. In the bit order defined by Example 10.3, Byte 0 holds the low eight bits of A. The high nibble of Byte 1 comes from B and its low nibble from A. Byte 2 holds the high eight bits of B. Each byte is drawn from bit 7 to bit 0, left to right. Blue marks A and red marks B. Consult each pixel format's own specification for its bit order and row padding.*

Hexadecimal makes it easy to check the packing bit by bit. The prefix `0x` denotes hexadecimal. Each digit represents four bits, a nibble. A byte has eight bits. The symbols $\mathbin{\&}$ and $\mathbin{|}$ denote bitwise AND and OR. The operators $\ll$ and $\gg$ shift bits left and right, respectively. For example, $A\mathbin{\&}\mathtt{0xff}$ keeps only the low eight bits, and $A\gg8$ shifts them out.

**Example 10.3 (One packing convention for pairs of 12-bit samples).** Pack two unsigned samples $A,B$ as follows.

$$
\begin{aligned}
b_0&=A\mathbin{\&}\mathtt{0xff},\\
b_1&=((B\mathbin{\&}\mathtt{0x0f})\ll4)
      \mathbin{|}((A\gg8)\mathbin{\&}\mathtt{0x0f}),\\
b_2&=(B\gg4)\mathbin{\&}\mathtt{0xff}
\end{aligned}                                             \tag{10.1}
$$

For $A=\mathtt{0xabc}$ and $B=\mathtt{0x123}$, this gives $(b_0,b_1,b_2)=(\mathtt{0xbc},\mathtt{0x3a},\mathtt{0x12})$. Unpack the bytes using

$$
A=b_0+2^8(b_1\mathbin{\&}\mathtt{0x0f}),\qquad
B=(b_1\gg4)+2^4b_2,                                      \tag{10.2}
$$

to recover $\mathtt{0xabc}$ and $\mathtt{0x123}$, respectively. Use the nibble order given here. Ordering the nibbles according to another format can yield wrong pixel values that still form a regular pattern.

Start with **Book Packing Example**. Step through the source samples, the three bytes, and the decoded values. Then choose **Wrong Nibble Order**. The bytes stay fixed while the decoded values change. Restore correct decoding and try dropping just the four low bits. Compare the samples before and after that operation. The video payload calculator below is independent, so changing frame rate leaves the three bytes intact.

<div data-mb-component="raw">

![Interactive illustration of packing and decoding two 12-bit samples in three bytes](figures/experiments/raw/fallback.svg)

*Interactive illustration with blue bits from sample A and gold bits from B. The middle byte places the low four bits of B in the high nibble and the high four bits of A in the low nibble. The decoder must use the same convention to recover the original values code by code.*

</div>

Playback shows the original samples, pre-write processing, the byte container, and decoding. Dropping low bits happens before packing. The subsequent packing can be perfectly reversible while recovering only the processed values. The three-byte container stays fixed in this example, so zeroing the low bits does not shorten it. The stored length depends on whatever encoding is chosen separately. Decoding with the wrong nibble order fails in a different way. Every byte remains intact, but the interpretation is wrong. The demonstration also includes an independent bit-string rearrangement, signed normalization after black-level subtraction, and the sample payload calculation from §10.5.

Lossless compression exploits statistical redundancy in code prediction errors and decodes to the same codes. Lossy RAW can use nonlinear quantization, prediction-error quantization, spatial transforms, or waveform coding. It can retain considerable grading latitude while giving up guaranteed recovery of the original sample codes.

**Proposition 10.4 (Lossless coding preserves sample recoverability).** Let the encoder be $C:X\to Z$ and the decoder $D:Z\to X$. Suppose $D(C(x))=x$ for every $x\in X$. Then $C$ is injective on $X$, and any deterministic process $F:X\to Y$ can be applied to the bitstream as $F\circ D$ to obtain the same result as from the original samples.

**Proof.** If $C(x_1)=C(x_2)$, applying $D$ to both sides gives $x_1=x_2$, so $C$ is injective. The second claim follows from $F(D(C(x)))=F(x)$. $\square$

Lossless compression uses redundancy in the distribution and structure of samples to reduce average code length. Any given file can grow. The criterion for losslessness here is exact recovery of every sample code after decoding.

## 10.4 White Balance and Postproduction Adjustments in RAW

For a mosaiced RAW that retains the color filter channels and has been properly linearized and had its black level subtracted, white balance is chiefly channel multiplication. The decoder can therefore apply a different white balance. If the file stores nonlinear or already merged samples, interpret them according to their data contract first. Changing white balance cannot recover information lost to any of the following.

- Saturation in a channel.
- Underexposure that leaves a channel buried in noise.
- Ambiguity in the camera's spectral response due to metamerism.
- Irreversible channel fusion or strong noise reduction before the camera writes the RAW.

The freedom to change color temperature in RAW is the freedom to choose development settings again. The captured spectrum and per-channel SNR were determined at acquisition.

### File Codes and the Developed Preview

The same RAW code can look dark or bright under different monitoring compensation. The following experiment reuses the monochromatic scene from Chapters 5 and 9 and separates the electron input, 14-bit RAW, model Log, and display. It isolates exposure and display from color filtering, white balance, and DNG color matrices.

Choose **Bright Window Clips Only in Monitoring**. Move the probe to two points outside the window and check their RAW and Log codes, then lower the additional monitoring compensation. If the pixel codes stay fixed while the display changes, the change is in the development path. Now choose **Bright Window Clips in Recording** and check why subsequent development cannot tell identical codes apart.

<div data-mb-component="capture-scene">

![Interactive illustration of capture, recording, and monitoring against unclipped ground truth for the same synthetic scene](figures/experiments/capture-scene/fallback.svg)

*Interactive illustration using the same static input across three chapters. File-code images show only code magnitude. Proper monitoring also requires decoding and a display mapping. The blue cross marks the same point in every image. The readout gives its mean electron count, RAW code, Log code, and linear display value after lowering the monitoring exposure.*

</div>

First hold capture and recording parameters fixed and vary only the additional monitoring compensation. Both RAW and Log codes should stay fixed. Then select pre-recording gain so that the leaves and the sky outside are mapped to the same file white point. Their outputs remain the same even after the monitoring exposure is reduced. The model Log is an additional recording path in this experiment. The miniature DNG above, for example, stores the declared uncompressed integer samples directly.

## 10.5 Bandwidth and Processing Constraints in Video RAW

For a 4K image of $4096\times2160$, at 12 bits per photosite and 24 fps, the bit rate excluding blanking and metadata is

$$
4096\times2160\times12\times24
\approx2.55\times10^9\ \mathrm{bit/s},
$$

or about $319$ MB/s. Ten minutes of image samples alone take about 191 GB in decimal units. Higher frame rates, greater bit depth, and 8K increase the demands on transmission and storage. Devices trade off full-width readout, cropping, binning, compression, and interface speed. With sufficient bandwidth, a system can store uncompressed RAW.

Video RAW also has to record per-frame black levels, exposure mode, suggested white balance, lens metadata, and timecode, while meeting decoding throughput requirements. Apple ProRes RAW applies ProRes-family compression to individual samples from a Bayer-type photosite array. Its white paper distinguishes those data rates from conventional ProRes 422 and 4444. The ProRes family includes both sensor mosaics and formats such as Y'CbCr 422.

Different cinema RAW formats can compress before or after demosaicing and may store linear sensor values or a manufacturer-defined nonlinear RAW encoding. An ISO control in postproduction often lets the decoder choose how to normalize exposure or interpret metadata. The analog gain used at capture can still be fixed.

The table compares typical states of several data contracts. Check the applicable specification version for a particular product.

| Data contract | Sampling state | Response | Compression stage | Typical irreversible steps already applied |
|---|---|---|---|---|
| Mosaiced DNG or CinemaDNG frame | CFA photosites | Often linear or linearized by a lookup table | Before demosaicing | Capture analog gain, saturation, and in-camera pre-correction |
| ProRes RAW-type sensor sample stream | Individual photosites before demosaicing | Codec-defined | Before demosaicing | Capture readout mode, clipping, and some sensor processing |
| LinearRaw DNG | Full-color linear samples | Linear | After demosaicing | Demosaicing and possibly defective-pixel or shading correction |
| In-camera Log RGB video | RGB or Y'CbCr | Log or OETF encoding | After demosaicing and color processing | Demosaicing, channel mixing, and usually white balance and noise reduction |

When a video RAW format offers ISO changes in post, ask two questions. Can the decoder choose a different exposure gain and middle-gray mapping? Were analog gain, conversion-gain mode, full well, and channel clipping already fixed at capture? The decoder can often change the first pair of settings. Metadata cannot rewrite the capture conditions.

## 10.6 How RAW, Log, and Conventional Video Relate

The three terms describe different states of the data.

- RAW retains camera-specific samples and postpones development decisions.
- Log typically encodes RGB video after demosaicing, white balance, and color conversion, using a logarithmic curve to preserve a broad luminance range.
- Conventional display-ready video typically has Rec.709-style tone rendering, sharpening, and noise reduction already applied, leaving less grading latitude.

High-quality 10- or 12-bit Log suffices in many situations and can give more consistent results than low-bit-rate lossy RAW. RAW offers more freedom to choose development steps again. To compare files, decode the same frame to linear data, apply the same white balance, output size, and display transform, then inspect noise, false color, and highlight transitions. This ties the observed differences to the actual sampling and encoding.

## 10.7 Reading a RAW Specification

When a specification says “8K 12-bit RAW,” check the following.

1. Whether 8K describes the photosite grid, demosaiced output, or upsampled dimensions.
2. Whether the sensor width is cropped, rows or columns are skipped, or pixels are binned.
3. Whether 12 bits describes effective linear data, Log-compressed data, or the container.
4. Whether the compression ratio is fixed, whether the encoding is lossy, and what bit rate the most demanding scenes require.
5. Whether the CFA mosaic is preserved and whether HDR, noise reduction, or lens correction has been baked in.
6. Which applications can read the files and whether the metadata and color management are documented publicly.

Together these details establish what the samples mean, how much processing latitude remains, and how to decode them.

## Exercises

<div data-mb-exercise="ex-10-1">

**Exercise 10.1.** A 14-bit RAW has black level 1024 and white level 15,000. Normalize a 4500 DN sample to $[0,1]$.

</div>

<div data-mb-exercise="ex-10-2">

**Exercise 10.2.** Calculate the uncompressed mosaic bit rate for $3840\times2160$ at 12 bits per photosite and 60 fps. Give the answer in Gbit/s and MB/s.

</div>

<div data-mb-exercise="ex-10-3">

**Exercise 10.3.** Give one example of a setting that can be changed in RAW development and one that is irreversibly fixed at capture. Explain the physical reason in each case.

</div>

<div data-mb-exercise="ex-10-4">

**Exercise 10.4.** Using the packing convention in Eqs. (10.1)–(10.2), unpack $(b_0,b_1,b_2)=(\mathtt{0x45},\mathtt{0xa7},\mathtt{0x3c})$ to recover the 12-bit samples $A,B$.

</div>
