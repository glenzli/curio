# Chapter 8. Exposure Bracketing, Multiframe Noise Reduction, and Modern HDR Fusion

A portrait by a window often asks too much of a single exposure. Expose for the face indoors and the view outside may turn white. Preserve the view and the face falls into shadow. A long and a short exposure can measure those regions separately, while a burst at the same exposure reduces noise through averaging. The camera first has to align the frames spatially and put them on a common exposure scale. It can then decide which measurements to use in each region. Subject movement, highlight clipping, and read noise all affect the accuracy of the merge.

The interpolation in Chapter 7 uses existing samples from nearby sites to estimate missing channels. Multiple frames add observations. Whether those observations can add detail or reduce noise depends on whether they measure the same scene and how their sampling positions and exposures differ.

## 8.1 Noise Reduction from Stacking Equal Exposures

Let the linear observation in frame $i$ of a static scene be

$$
X_i=\mu+N_i,\qquad \mathbb E[N_i]=0,\qquad
\operatorname{Var}(N_i)=\sigma^2,
$$

with independent noise. The average of $m$ frames

$$
\bar X=\frac1m\sum_{i=1}^mX_i
$$

then satisfies

$$
\mathbb E[\bar X]=\mu,\qquad
\operatorname{Var}(\bar X)=\frac{\sigma^2}{m}.             \tag{8.1}
$$

The SNR increases by a factor of $\sqrt m$, doubling with four frames and quadrupling with sixteen. If total exposure time also increases by a factor of $m$, the shot-noise benefit is close to that of a single long exposure. Short frames offer the option to register the images, reject frames affected by motion, or avoid saturating highlights in a single frame, and each frame adds an instance of read noise.

Independence here also applies to calibration errors. When all frames use the same finite-precision dark calibration frame, the residual from dark subtraction is shared. Use Eq. (4.3b) for the error of the mean. Only the independent part of the variance scales inversely with the frame count.

![Figure 8.1. Square-root improvement from averaging independent frames](figures/numbered/08_stack_snr.svg)

*Figure 8.1. The $\sqrt m$ factor applies to random noise when the frames are correctly registered and correlations are negligible. Fixed-pattern errors, compression errors, and shared fluctuations in illumination follow different behavior.*

**Proposition 8.1 (Read-noise cost at fixed total exposure time).** Fix the total signal at $\mu_T$ electrons. One exposure has variance $\mu_T+\sigma_r^2$. Splitting it into $m$ frames and summing gives variance

$\mu_T+m\sigma_r^2$.

**Proof.** Frame $i$ has mean signal $\mu_T/m$, Poisson variance $\mu_T/m$, and additional read variance $\sigma_r^2$. Summing the independent contributions gives $m(\mu_T/m+\sigma_r^2)=\mu_T+m\sigma_r^2$. $\square$

For example, fix the total signal at 160 e⁻ and the read noise per exposure at 4 e⁻. A single exposure has total variance $160+4^2=176$ and SNR about 12.06. Split it into four exposures and each collects only 40 e⁻. The sum still gives 160 e⁻, but its variance is $4(40+4^2)=224$ and its SNR is about 10.69. The light collected is fixed in this comparison. In the previous comparison, each extra frame brought additional light at the original per-frame exposure. Splitting an exposure helps manage motion and saturation, while low read noise makes the extra readouts less costly.

## 8.2 Image Registration before Fusion

First estimate the geometric transform $W_i$ from reference coordinates to the coordinates in frame $i$, then resample the frame as $X_i(W_i\boldsymbol r)$. Subpixel misregistration can double or blur edges, and a single global transform may fail when a subject moves. Practical algorithms estimate motion from local blocks, optical flow, or frequency-domain information and reduce the weights of frames that disagree.

The merge can be written as a weighted estimate.

$$
\widehat\mu(\boldsymbol r)
=\frac{\sum_i w_i(\boldsymbol r)X_i(W_i\boldsymbol r)}
{\sum_i w_i(\boldsymbol r)}.                              \tag{8.2}
$$

Suppose the registered observations measure the same scene point and have independent, zero-mean noise with known variances $0<\sigma_i^2<\infty$. The fixed weights of the minimum-variance linear unbiased estimator satisfy $w_i\propto 1/\sigma_i^2$. Inconsistent motion, saturation, and occlusion introduce bias. The weights therefore have to account for the reliability of the image content as well as the noise. Let $\alpha_i=w_i/\sum_jw_j$ be the normalized weights. For fixed weights and independent noise, the variance of the merge is $\sum_i\alpha_i^2\sigma_i^2$. Appendix A.3 derives its minimum. Choosing weights or rejecting frames based on the observed values makes the weights depend on the noise and can bias the result. Practical algorithms balance noise reduction, detail preservation, and deghosting.

Write resampling as $\boldsymbol Z=A\boldsymbol X$. Its full covariance is $A\Sigma_XA^{\mathsf T}$. Even if the input pixels are independent, two output positions are correlated when they reuse the same input sample. Estimating the effect of averaging a region requires those correlations in addition to the lower pointwise variances after interpolation. Fix a scene point to be merged. If the cross-frame error covariance $\Sigma$ is positive definite, fixed linear unbiased weights must satisfy $\boldsymbol1^{\mathsf T}\boldsymbol\alpha=1$. Optimizing $\boldsymbol\alpha^{\mathsf T}\Sigma\boldsymbol\alpha$ with a Lagrange multiplier gives $\boldsymbol\alpha=\Sigma^{-1}\boldsymbol1/
(\boldsymbol1^{\mathsf T}\Sigma^{-1}\boldsymbol1)$, with minimum variance $(\boldsymbol1^{\mathsf T}\Sigma^{-1}\boldsymbol1)^{-1}$. These weights can be any real numbers. Enforcing nonnegativity requires solving the minimization with additional inequality constraints. Independent frames give a diagonal $\Sigma$ and reduce the solution to inverse-variance weighting. Shared dark-frame error, two readouts of the same charge, and estimation of registration or weights from the same noisy data all require further analysis. The fixed-matrix propagation formula assumes the transforms and weights are given.

The HDR demonstration in §8.3 restricts registration to global horizontal translation. It converts the observations to a common exposure scale, computes smoothed horizontal gradients of the compressed grayscale values, and averages the gradients by column in a selected band. Let $a_j$ be the reference column sequence and $b_j(s)$ the corresponding sequence at candidate displacement $s$. With respective means $\bar a$ and $\bar b(s)$ over the common valid columns, the demonstration compares candidates using

$$
\rho(s)=\frac{\sum_j(a_j-\bar a)(b_j(s)-\bar b(s))}
{\sqrt{\sum_j(a_j-\bar a)^2\sum_j(b_j(s)-\bar b(s))^2}}                 \tag{8.2a}
$$

Every candidate uses the same valid positions. This keeps displacements with very little overlap from winning on the basis of a few favorably placed pixels. A zero denominator means the grayscale values lack variation that could locate a match. A weak peak, a peak on the search boundary, or several peaks of similar height can also make the estimate unusable. The 0.25 px search step specifies the numerical grid. The actual displacement accuracy depends on the data. A single global displacement can also fail to account for subjects with different motion within the frame.

Two-dimensional translation requires retaining vertical information, so averaging over all the rows would discard necessary information. The following demonstration uses two relative linear grayscale observations $R,M$ to isolate registration from HDR fusion. Image coordinates increase to the right and downward. With no noise or occlusion, the observations are generated as $R(x,y)=F(x,y)$ and $M(x,y)=F(x-d_x,y-d_y)$. For each candidate $\boldsymbol s=(s_x,s_y)$, bilinear interpolation gives $B_{\boldsymbol s}(\boldsymbol r)
=M(\boldsymbol r+\boldsymbol s)$. The comparison uses a fixed set of common points $\Omega$.

$$
\rho(\boldsymbol s)=
\frac{\sum_{\boldsymbol r\in\Omega}
(R(\boldsymbol r)-\bar R)(B_{\boldsymbol s}(\boldsymbol r)-\bar B_{\boldsymbol s})}
{\sqrt{\sum_{\boldsymbol r\in\Omega}(R(\boldsymbol r)-\bar R)^2
\sum_{\boldsymbol r\in\Omega}(B_{\boldsymbol s}(\boldsymbol r)-\bar B_{\boldsymbol s})^2}}.
                                                               \tag{8.2b}
$$

Both means are taken over $\Omega$ alone. This is the normalized inner product of two mean-centered vectors, so Cauchy–Schwarz gives $|\rho|\le1$ whenever the denominator is nonzero. Every candidate must have a valid interpolation neighborhood at each point in the common set. That set stays fixed during the search. The sample offset has the same sign as the displacement used to generate the frame. When the estimate is $(s_x,s_y)=(d_x,d_y)$, $M(x+d_x,y+d_y)$ gives the sample at the reference position. When drawing the entire moving frame back into reference coordinates, the correction moves the image in the opposite direction. Integer displacements can be undone sample by sample in this example. Subpixel displacements still incur interpolation error.

Start with **Two-Dimensional Texture**. Compare the estimated displacement with the ground truth used to generate the pair, then play the overlay animation to see the correction. Select **Stripes in One Direction** and **Uniform Surface** in turn. Check which displacement component becomes unconstrained and why the estimate is rejected. The correlation surface shows the full search. Playback only changes how far the image has been shifted back.

<div data-mb-component="registration2d">

![Interactive illustration of known two-dimensional displacement, the correlation surface, registration estimated from observations, and ground-truth registration](figures/experiments/registration2d/fallback.svg)

*Interactive illustration of known two-dimensional displacement, the correlation surface, registration estimated from observations, and ground-truth registration. The estimator reads only the two observations. The ground truth is used separately for the comparison image and error measurements. The red and cyan overlay makes residual displacement visible, and purple marks points outside the image. A common display range leaves the linear grayscale observations used for registration unchanged. The static figure uses $(2.50,-1.75)$ px with no observation noise.*

</div>

The search uses a 0.25 px grid over $[-6,6]$ px in both directions. The independent comparison retains the true displacement, observation RMSE, and a ground-truth registration image generated with the same interpolation. Playback gradually moves the unregistered image to the accepted estimate, illustrating resampling alone. The correlation surface always shows the complete search. Observation noise is independent additive Gaussian noise with a specified standard deviation. This example omits the exposure-dependent shot noise needed to calculate the gains from combining different exposures.

With vertical stripes alone, a vertical shift can leave the pattern entirely unchanged. A repeating grid can yield several equally good positions. The demonstration includes uniform, one-directional, and periodic patterns and rejects low correlations, close competing peaks, and a lone peak on the boundary. These checks catch some failures. Even an accepted displacement needs to be checked against the image correspondences. Occlusion breaks the common translation model. Even the true displacement cannot recover hidden content. Using only the upper part of the image is useful if that region still follows the common motion. Rotation, parallax, local deformation, and rolling shutter call for more general models.

### Camera Translation Moves Near and Far Objects by Different Amounts

The previous two-dimensional translation acts on an entirely planar texture. In a scene with depth, a single planar transform may fail even when the camera pose is exactly known. For an ideal pinhole camera, the horizontal coordinate is $u=c_x+f_\mathrm{px}X/Z$. If the camera translates by $\Delta X$ sideways without turning, the same object point shifts in the image by $-f_\mathrm{px}\Delta X/Z$. The magnitude of the relative shift between two layers is

$$
|\Delta u_\mathrm{near}-\Delta u_\mathrm{far}|
=f_\mathrm{px}|\Delta X|
\left|\frac1{Z_\mathrm{near}}-\frac1{Z_\mathrm{far}}\right|. \tag{8.2c}
$$

For example, take $f_\mathrm{px}=80$ px, a translation of 0.15 m, and foreground and background depths of 2 m and 6 m. The image shifts differ by 4 px. Register the background and the foreground remains misaligned. Compensate at the foreground depth and the background shifts out of alignment. Under pure rotation about the center of projection, $\boldsymbol r'\sim KRK^{-1}\boldsymbol r$. Depth drops out, so all unoccluded layers can share the same transform. Here $K$ is the camera intrinsic matrix, $R$ is the rotation between views, and $\sim$ means equality up to scale in homogeneous coordinates.

Choose **Align Background**, then **Align Foreground**. The camera pose stays fixed while the calculation uses a different depth. Observe which layer comes into alignment and how much the other still differs. Next choose **Rotation Only** and see when global compensation works for both layers. Purple marks missing observations. Interpolation can only use available image data, so it cannot fill in occluded content.

<div data-mb-component="parallax">

![Interactive illustration of camera pose, compensation on one plane, and ground-truth compensation by depth in a layered scene](figures/experiments/parallax/fallback.svg)

*Interactive illustration with a foreground plane at 2 m and a background at 6 m. The three-dimensional positions correspond to the overhead view. Both compensation paths use the exact pose. The single-plane path uses one depth, and the ground-truth path also reads the known depth of every point. Purple marks missing data.*

</div>

The depth-aware comparison still interpolates the moving image, using no pixel values copied from the reference. It counts separately samples outside the four-point interpolation support, samples occluded by the foreground, and interpolation neighborhoods that span different depths. The two paths' errors are compared only where both have observations. This separates limitations of the geometric model, interpolation error, and missing observations. The global transforms for digital stabilization and focus-breathing compensation in Chapter 16 face the same limitation. HDR fusion also has to determine which frames are valid in these regions. The number of contributing observations can vary from one reference pixel to the next.

## 8.3 Estimating HDR Radiance from Different Exposures

For a linear response to a static scene, an unsaturated pixel with exposure time $t_i>0$ can be modeled as

$$
Y_i=B+gEt_i+N_i,                                           \tag{8.3}
$$

Here $B$ is the black level, $g>0$ is the gain in DN/e$^-$ in the same readout mode, and $E\ge0$ is the signal electron rate to be estimated, in e$^-$/s. For a fixed lens, spectrum, and pixel, this rate is proportional to the corresponding scene radiance. The noise $N_i$ has zero mean. Ignore dark current and calibration error for now. Below saturation, $\operatorname{Var}(N_i)=g^2(Et_i+\sigma_r^2)$. It follows that

$$
\widehat E_i=\frac{Y_i-B}{gt_i},\qquad
\operatorname{Var}(\widehat E_i)
=\frac{E}{t_i}+\frac{\sigma_r^2}{t_i^2}.                  \tag{8.3a}
$$

The first variance term comes from shot noise and the second from readout. Long exposures particularly help low signals because the contribution of read noise to the estimated rate falls as $t_i^{-2}$. At the high end, saturation arrives sooner. Write the merge as

$$
\widehat E
=\frac{\sum_i w(Y_i)\,(Y_i-B)/(g t_i)}{\sum_i w(Y_i)},   \tag{8.4}
$$

For independent, unclipped estimates of the same scene point, the ideal fixed weights are proportional to the inverse variance of the rate estimates in Eq. (8.3a). Using inverse raw-DN variance would weight a different quantity. The rate variance depends on the unknown $E$, so an implementation can start with a preliminary estimate and update it iteratively. The weights $w(Y_i)$ in Eq. (8.4) use the observations directly to assess reliability. Saturated samples receive zero weight, and samples near black or inconsistent with the others receive less weight. These estimates generally lose strict unbiasedness. If all weights vanish, mark the point as having no valid observation and skip the division. For a nonlinear camera response, the Debevec–Malik method also estimates the response function before establishing a common exposure scale.

![Figure 8.2. Long and short exposures cover different usable radiance intervals](figures/numbered/08_hdr_exposure_windows.svg)

*Figure 8.2. A short exposure moves saturation to a higher scene radiance, while a long exposure lifts shadows above the read-noise floor. Reliable overlap can calibrate an unknown relative response. If gain and exposure ratios have already been calibrated independently, that calibration can establish the scale.*

**Example 8.2 (Coverage with two frames).** Use a long exposure $t_L=16t_S$. A highlight saturates at the white point in the long exposure, while the short exposure records a linear code value of $2000$ DN. Only the short exposure can estimate this pixel's radiance. A shadow gives just $4\ e^-$ in the short exposure with read noise $3\ e^-$, while the long exposure gives $64\ e^-$. Its SNR increases from

$$
\frac4{\sqrt{4+9}}=1.11
$$

to

$$
\frac{64}{\sqrt{64+9}}=7.49.
$$

Each frame provides a usable observation where the other falls short. If an object moves between the exposures, the merge can produce ghosts along its edges. A common deghosting strategy falls back to a reference frame in moving regions. It can preserve the shape of the person there at the cost of the noise reduction available in the static background.

We can also calculate the ideal range covered by the two frames. Suppose the usable signal in each frame runs from $q_{\min}$ to $q_{\max}$. The electron-rate interval for exposure $t$ is then $[q_{\min}/t,q_{\max}/t]$. If the usable intervals for the long and short exposures overlap and their scale is known, the combined range extends from $q_{\min}/t_L$ to $q_{\max}/t_S$, adding $\log_2(t_L/t_S)$ stops over one frame. An exposure ratio of 16 adds four stops in this model. Motion, the transition into saturation, dark current, and fusion error can make the usable gain smaller.

Choose **Static Scene** and compare the unregistered, observation-based, and ground-truth registration paths. Then choose **Moving Subject** and see how ghosts persist around the subject after the background is aligned. When switching deghosting on and off, check both the number of valid samples at the subject and the benefit in the shadows. Falling back to the short frame gives up one of the two observations.

<div data-mb-component="hdr">

![Figure 8.3. Motion between exposures causes ghosting](figures/numbered/08_hdr_ghosting.svg)

*Figure 8.3. The first two images share the same background. The blue and red silhouettes mark the person's position at two different times. Directly combining the exposures gives the doubled outline on the right. Observations at one location can come from different objects, so deghosting has to select a time locally, adjust the weights, or reconstruct the motion. The colors identify the exposure times.*

</div>

The demonstration places three merges side by side, one unregistered, one registered from the estimated displacement, and one registered from the known displacement. The displacement used to generate the observations is reserved for the third image and error measurements. The correlation search never sees it. If no estimate is usable, the second image is left uncomputed. In the long exposure the subject moves relative to the background, so registering the background can leave the subject misaligned. The deghosting button applies a simple consistency threshold and falls back to the short exposure where the difference is too large. This keeps the moment recorded by the short frame and loses the long frame's noise reduction at that point. Purple hatching means none of the candidate samples is valid. A display transform has no highlight information to recover there.

The controls let you hold either the long exposure or the total integration time of the two frames fixed. The shadow SNR readout assumes an unsaturated, static scene and independent noise. The variance in the merged image uses the known scene electron rate as a model input. A real pipeline has to estimate that unknown. Deghosting that chooses samples based on observed differences forfeits the unbiasedness guarantee for fixed weights.

### Local Motion and Fusion Weights beyond Global Translation

Divide the scene into two fixed, separate regions, one for the background and one for the subject. Their integer displacements in the long frame can differ. Search $[-5,5]$ px independently in each region by minimizing the mean squared residual. All candidates use the same reference positions, excluding in advance any missing or saturated sample encountered by any candidate. This prevents a candidate from getting a lower residual simply because it is compared on a more favorable set of points. Flat inputs or several peaks with equal residuals prevent the search from reporting a unique displacement. A peak on the boundary also prompts the reader to widen the search.

If $Y_i\sim\operatorname{Poisson}(t_iL)+R_i$, with independent read noise of variance $\sigma_r^2$, then $Y_i/t_i$ has variance $v_i=L/t_i+\sigma_r^2/t_i^2$. If $L$ is known, the optimal fixed weight for the first of two frames is $w_1=v_2/(v_1+v_2)$. Substitution gives a fused variance of $v_1v_2/(v_1+v_2)$. In practice, $L$ is unknown. The example estimates it by averaging the two normalized readings and imposing a lower limit of zero, which gives observation-dependent weights. Because the weights depend on the same noisy observations they combine, this path can introduce bias. Compare mean error as well as variance.

Compare **Both Regions Move Together** with **Subject Moves in the Opposite Direction**. Only the subject displacement changes. Look at the estimates and fusion errors for the upper and lower regions, then select **Noise-Free Check** to verify the integer search. Read the error together with the number of common evaluation sites to see how much of the scene the comparison covers.

<div data-mb-component="local-motion">

![Interactive illustration of local motion in two regions, registration estimated from observations, and HDR fusion weights](figures/experiments/local-motion/fallback.svg)

*Interactive illustration with background displacement +2 px, subject displacement −2 px, and a long-to-short exposure ratio of 4. The global and local paths both estimate from observations. The ground-truth path uses the known displacements and variances. RMSE is computed where all three paths have valid results.*

</div>

With observation noise off, the local integer search should recover the known displacements. One global translation usually cannot match both regions at once. Turn noise back on and compare displacement errors, weights, and fusion errors. Here the regions are supplied in advance, so the example leaves motion segmentation, occlusion boundaries, deformation, and parallax to more general methods. Smaller regions are also more likely to lack enough texture to establish a match.

The **Common Evaluation Sites** count is the size of the intersection of the valid positions in the three paths, out of 88 fixed reference positions. Separate counts show each path's own valid positions, which can exceed the intersection. If the intersection is empty, no comparable three-way RMSE is reported. A curve can still be drawn where the known-displacement path has observations. When changing the exposure ratio, read the errors alongside the coverage counts. Rejecting difficult positions can reduce the reported error while leaving those parts of the image without an estimate.

## 8.4 Ways to Capture HDR with One Sensor

A single press of the shutter button can trigger HDR capture with several exposures at different times. Common approaches include the following.

- **Exposure bracketing or frame HDR.** Long and short exposures are taken in succession, giving broad coverage with a risk of motion artifacts.
- **Staggered or DOL HDR.** Long and short integrations are staggered within one frame period. This narrows the timing difference while leaving some temporal offset.
- **DCG HDR.** The same charge is read at high and low conversion gain. This extends the readout range up to the point where the collected charge itself saturates.
- **Dual-gain output.** Two gain paths carry the same signal and their outputs are combined.
- **Split pixels or subpixels with different exposures.** The design trades among spatial resolution, color sampling, and exposure range.
- **LOFIC.** Under strong illumination, overflow charge is directed to an additional integration capacitor, increasing the charge that can be recorded in one exposure.
- **Multiframe burst.** Many short frames are aligned and merged for handheld stability, noise reduction, and highlight protection.

Sony Hybrid Frame-HDR is one implementation that combines high- and low-conversion-gain readouts of the long exposure with an additional short exposure. In this name, “hybrid” describes the combination of observation mechanisms in that implementation.

Two gain readouts of the same charge have different statistics from independent exposures. After normalization, let $X_H=S+R_H$ and $X_L=S+R_L$. Both readouts contain the same photoelectron count $S$. Even with independent read noise, $\operatorname{Cov}(X_H,X_L)=\operatorname{Var}(S)=\mu$. Weights summing to one preserve that same realization of shot noise in the fused signal. Only the read-noise contribution can decrease. Applying the independent-frame benefit of $\sqrt2$ would count the same photons twice. In real hardware, the read noise of the two paths can also be correlated.

## 8.5 Multiframe Fusion and Subpixel Reconstruction

Multiframe super-resolution uses subpixel movement from camera shake to obtain different sampling phases across undersampled images. A denser image can be estimated when the optical image is stable, the displacements provide enough distinct sampling phases, and the forward model is identifiable in the recovery band. Repeated captures at identical positions provide only noise reduction. Frequencies beyond the lens cutoff or at a zero of the pixel aperture response remain absent no matter how many frames are added. Practical super-resolution also uses regularization and image priors, and misregistration can create spurious texture.

### Additional Observations from Different Sampling Phases

Set the image-plane pitch to 1 px, and consider static, monochromatic, linear intensity with a period of 16 px. The demonstration restricts the unknown pattern to a real Fourier space consisting of a constant plus sines and cosines for $k=1,\ldots,16$, for a total of 33 real coefficients $\boldsymbol c\in\mathbb R^{33}$. Once estimated, these coefficients specify the entire periodic curve at any position. The known input is

$$
\begin{aligned}
x(u)={}&0.5+0.12\cos(3\omega u)+0.14\cos(11\omega u)
 +0.04\sin(11\omega u)\\
 &-0.06\cos(15\omega u)+0.08\cos(16\omega u)
 +0.03\sin(16\omega u),\qquad \omega=2\pi/16.
\end{aligned}
$$

First blur it with a periodic Gaussian kernel of standard deviation $\sigma_o$ px, then average over a rectangular aperture $a$ px wide. In frame $i$, pixel $j$ is centered at $u=j+\delta_i$, with $j=0,\ldots,15$. The forward response at frequency $f=k/16$ cycles/px is

$$
H(f)=\exp(-2\pi^2\sigma_o^2f^2)\operatorname{sinc}(af),
\qquad \operatorname{sinc}(v)=\frac{\sin(\pi v)}{\pi v},\quad
\operatorname{sinc}(0)=1.
$$

Multiplying each basis function by $H(f)$ and evaluating it at the pixel centers of all frames gives a real matrix $A\in\mathbb R^{16m\times33}$. The observations are $\boldsymbol y=A\boldsymbol c+\boldsymbol\epsilon$, where the noise in the example is independent, zero-mean Gaussian with equal variance. The estimator receives only the observations and assumed displacements and minimizes $\|A\boldsymbol c-\boldsymbol y\|^2+\lambda\|\boldsymbol c\|^2$. When $\lambda=0$, it returns the minimum-norm solution. The true pattern is used only to check error after the solve.

With no noise, a correct model, and no regularization, the 33 coefficients can be recovered uniquely exactly when $A$ has full column rank. If $A\boldsymbol v=0$ with $\boldsymbol v\ne0$, then $\boldsymbol c$ and $\boldsymbol c+\boldsymbol v$ give the same observations. With a trivial null space, the difference between any two coefficient vectors that give the same observations must be zero, so the solution is unique. The numerical demonstration uses a relative threshold of $10^{-9}$ times the largest singular value. Small nonzero singular values can amplify noise, so a full-rank reconstruction can still be unstable.

The four starting frames use four sampling phases. Choose **Repeated Frames Remain Ambiguous** and compare matrix rank, observation residual, and RMSE against the original. Then return to **Four Phases · No Noise**. Change only the pixel integration width to 1. Even with different phases, the information eliminated at a zero of the aperture response stays missing.

<div data-mb-component="subpixel">

![Interactive illustration of subpixel shifts, rectangular pixel integration, the known pattern, and reconstruction residuals](figures/experiments/subpixel/fallback.svg)

*Interactive illustration of a known pattern with period 16 px after Gaussian optical blur and integration over a 0.8 px aperture, measured at four sampling phases. The defaults use no noise, registration error, or regularization. The reconstruction, original pattern, and observation residual use the same specified linear scale.*

</div>

The four default shifts are 0, 0.25, 0.5, and 0.75 px, giving matrix rank 33. Four repeated frames at the same position give rank 16. They fit the noiseless observations with almost no residual, yet the RMSE against the original is about 0.1055. Set the integration width to $a=1$. Then $H(1)=0$, so pixel averaging erases both the sine and cosine at 1 cycle/px. Even four different phases now give rank 31 and an RMSE of about 0.0604. The observations lack information that additional solver iterations cannot supply.

Choose **Repeated Frames Remain Ambiguous** and add the observations a frame at a time. Then restore distinct phases and introduce a 0.1 px displacement estimation error at the final frame. The error grows across the frames as $i/3$, while the true shifts stay fixed. Compare the **Estimated Displacement** and **Known Displacement** reconstructions to isolate the effect of registration error from the sampling conditions. Add noise and vary the regularization coefficient. Check whether a smaller observation residual always gives a closer reconstruction of the original. The periodic boundary, known blur, and one-dimensional band-limited space here simplify real handheld capture. For background on multiframe CFA methods in practice, see [Wronski et al.](SOURCES.md#exposure-iso-and-computational-imaging).

Local tone mapping changes contrast again. It can bring an HDR radiance map into the display range, and can also produce halos, unnatural local contrast, or flicker over time. Report capture dynamic range, fused radiance range, and local contrast in the displayed image as distinct quantities.

## Exercises

<div data-mb-exercise="ex-8-1">

**Exercise 8.1.** Eight independent frames made at the same exposure are averaged. By what factors do the noise standard deviation and SNR change relative to a single frame? Give numerical ratios and the gain in stops as the $\log_2$ of the SNR ratio. Explain how this differs from the additional stops of exposure.

</div>

<div data-mb-exercise="ex-8-2">

**Exercise 8.2.** The total signal is $160\ e^-$ and read noise per exposure is $4\ e^-$. Compare the total noise and SNR of one long exposure with those obtained by summing sixteen short frames.

</div>

<div data-mb-exercise="ex-8-3">

**Exercise 8.3.** Explain why low-gain DCG readout cannot recover highlights after the photodiode has overflowed, and how LOFIC can ideally extend the upper end.

</div>

<div data-mb-exercise="ex-8-4">

**Exercise 8.4.** In the local HDR experiment, fix background displacement at $+2$ px, subject displacement at $-2$ px, and read noise at 4 e⁻. Leave observation noise enabled and set the random seed to 8104. Predict how saturation will affect registration and error evaluation as the long-to-short exposure ratio rises. Then check the common evaluation count at ratios of 4, 7, and 8. The static inputs let you reproduce the results. Of 88 reference positions, the three ratios give 88, 78, and 0 common valid positions. At the latter two ratios, the known-displacement path still has 82 and 66 valid positions of its own, respectively. Why is a comparable three-way RMSE unavailable at the last ratio? Why do some data from the two frames remain usable?

</div>

<div data-mb-exercise="ex-8-5">

**Exercise 8.5.** A pinhole camera has a focal length of 80 px and translates sideways by 0.15 m. Two objects are at depths of 2 m and 6 m. Calculate each image displacement and their relative misalignment. Explain why a single plane cannot align both layers even when the pose is known exactly, and why a depth-aware transform cannot recover texture occluded in the moving image.

</div>
