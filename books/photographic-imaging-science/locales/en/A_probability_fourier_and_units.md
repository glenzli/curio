# Appendix A. Probability, Fourier Transforms, and Units

This appendix develops the tools used to combine noise sources, weight observations, and model imaging by convolution.

## A.1 Expectation, variance, and covariance

For a discrete random variable $X$, expectation and variance are defined by

$$
\mathbb E[X]=\sum_x x\,\Pr(X=x),
\qquad
\operatorname{Var}(X)=\mathbb E[(X-\mathbb E[X])^2].
$$

Expanding the square gives

$$
\operatorname{Var}(X)=\mathbb E[X^2]-(\mathbb E[X])^2.   \tag{A.1}
$$

Covariance measures how two centered variables vary together.

$$
\operatorname{Cov}(X,Y)
=\mathbb E[(X-\mathbb E[X])(Y-\mathbb E[Y])].
$$

**Proposition A.1.** For random variables with finite second moments and constants $a,b$,

$$
\operatorname{Var}(aX+bY)
=a^2\operatorname{Var}(X)+b^2\operatorname{Var}(Y)
+2ab\operatorname{Cov}(X,Y).                              \tag{A.2}
$$

**Proof.** Subtract the expectation from $aX+bY$, expand the square, and take the expectation of each term. If $X,Y$ are independent, $\mathbb E[XY]=\mathbb E[X]\mathbb E[Y]$ and covariance is zero. $\square$

Take $n\ge2$ variables of equal variance $\sigma^2>0$ with pairwise correlation $\rho$. Applying (A.2) to the sum of all variances and covariances gives the variance of their average.

$$
\operatorname{Var}(\bar X)
=\frac{\sigma^2}{n}[1+(n-1)\rho]
$$

The correlation must satisfy $-1/(n-1)\le\rho\le1$. The lower bound follows because the variance of the average is nonnegative. The upper bound follows from $\operatorname{Var}(X_i-X_j)=2\sigma^2(1-\rho)\ge0$.
A fixed negative correlation therefore imposes an upper bound on $n$. For $n=1$, the variance is simply that of the single variable.

## A.2 The Poisson distribution

If $N\sim\operatorname{Poisson}(\mu)$, then

$$
\Pr(N=k)=e^{-\mu}\frac{\mu^k}{k!},\qquad k=0,1,2,\ldots.
$$

Its probability generating function is

$$
G_N(z)=\mathbb E[z^N]=e^{\mu(z-1)}.
$$

It follows that $G_N'(1)=\mu$ and $G_N''(1)=\mathbb E[N(N-1)]=\mu^2$. Equation (A.1) gives

$$
\operatorname{Var}(N)
=\mathbb E[N(N-1)]+\mathbb E[N]-(\mathbb E[N])^2
=\mu.
$$

A sum of independent Poisson variables is again Poisson. For two summands the product of their generating functions is
$e^{\mu_1(z-1)}e^{\mu_2(z-1)}=e^{(\mu_1+\mu_2)(z-1)}$.

## A.3 Weighted averages

Suppose $n\ge1$ independent observations have the same mean $\mathbb E[X_i]=\mu$ and known finite variances $0<\sigma_i^2<\infty$. Choose fixed weights and form $\widehat\mu=\sum_i w_i X_i$ with $\sum_i w_i=1$. Its variance is $\sum_i w_i^2\sigma_i^2$. A Lagrange multiplier gives the candidate minimum.

$$
2 w_i\sigma_i^2-\lambda=0
\quad\Rightarrow\quad
w_i=\frac{\sigma_i^{-2}}{\sum_j \sigma_j^{-2}}.          \tag{A.3}
$$

Call these weights $w_i^*$. For any other weights summing to one, the excess variance is
$\sum_i\sigma_i^2(w_i-w_i^*)^2\ge0$. To see this, expand the square and use
$\sigma_i^2w_i^*=(\sum_j\sigma_j^{-2})^{-1}$ together with $\sum_i(w_i-w_i^*)=0$ to cancel the cross term. This establishes a global minimum of $(\sum_i\sigma_i^{-2})^{-1}$.
An observation with zero variance equals $\mu$ almost surely. Use it directly rather than substituting a zero in the denominator.

The weighting rule is optimal for unbiased, independent observations of known variance. In HDR, saturation, motion, and registration errors can violate those assumptions. The fusion rule therefore includes measures of reliability.

## A.4 Convolution and the Fourier transform

The two-dimensional convolution is

$$
(f*g)(\boldsymbol r)
=\int_{\mathbb R^2}f(\boldsymbol s)
g(\boldsymbol r-\boldsymbol s)\,d^2\boldsymbol s.
$$

The Fourier transform convention in this book is

$$
\widehat f(\boldsymbol\nu)
=\int f(\boldsymbol r)e^{-2\pi i\boldsymbol\nu\cdot\boldsymbol r}
\,d^2\boldsymbol r.
$$

**Proposition A.2 (Convolution theorem).** If the integrals are absolutely integrable and Fubini's theorem applies, then

$$
\widehat{f*g}=\widehat f\,\widehat g.
$$

**Proof.** Substitute the definition and let $\boldsymbol u=\boldsymbol r-\boldsymbol s$.

$$
\begin{aligned}
\widehat{f*g}(\boldsymbol\nu)
&=\iint f(\boldsymbol s)g(\boldsymbol r-\boldsymbol s)
e^{-2\pi i\boldsymbol\nu\cdot\boldsymbol r}
\,d^2\boldsymbol s\,d^2\boldsymbol r\\
&=\int f(\boldsymbol s)e^{-2\pi i\boldsymbol\nu\cdot\boldsymbol s}
\,d^2\boldsymbol s
\int g(\boldsymbol u)e^{-2\pi i\boldsymbol\nu\cdot\boldsymbol u}
\,d^2\boldsymbol u.
\end{aligned}
$$

This product is $\widehat f\widehat g$. $\square$

### Energy and inner products for square-integrable functions

We use Plancherel's theorem with the minus sign and factor of $2\pi$ specified above. It extends the Fourier transform from functions that are both integrable and square-integrable to $L^2(\mathbb R^2)$, preserving the inner product.

$$
\int \widehat f(\boldsymbol\nu)\widehat g^{\,*}(\boldsymbol\nu)\,d^2\boldsymbol\nu
=\int f(\boldsymbol r)g^*(\boldsymbol r)\,d^2\boldsymbol r.
$$

Setting $g=f$ gives the energy identity $\int|\widehat f|^2=\int|f|^2$. Cauchy–Schwarz ensures that both inner products are absolutely integrable. For a square-integrable pupil of finite area,
$\int|P|\le\sqrt{\text{pupil area}}\sqrt{\int|P|^2}<\infty$, so the integral definition agrees with the $L^2$ extension.
Chapter 12 uses these facts to derive the normalized PSF and the autocorrelation expression for the OTF. The [mathematical references](SOURCES.md#mathematical-tools-for-fourier-analysis) prove the theorem and explain how to convert between Fourier conventions.

A normalized rectangle of width $p$ and height $1/p$,
$a(x)=p^{-1}\mathbf1_{[-p/2,p/2]}(x)$, has Fourier transform

$$
\widehat a(\nu)
=\frac{\sin(\pi p\nu)}{\pi p\nu},
$$

which is the signed OTF of a rectangular aperture. The MTF is its magnitude. The two agree before the first zero. When the OTF is negative, the corresponding sinusoidal component is reversed in phase.

## A.5 Checking units

To propagate variance, you can work with the output covariance or trace the result back to independent sources. The [same-color interpolation experiment](07_color_filter_sampling_and_demosaicing.md) in Chapter 7 uses both approaches for a four-point average. The [calibration drift experiment](04_noise_snr_full_well_and_dynamic_range.md) distinguishes variability over repeated calibrations from the distribution conditional on one fixed master dark. Chapter 8 compares fixed weights from known variances with observation-dependent weights. Weights that depend on the observations can introduce bias even when they sum to one.

Use [Appendix B](B_calculation_reference.md) to work through the unit conversions. The three-wavelength experiment in Chapter 12 compares the images on a common micrometer scale. If each curve were rescaled by its own Airy radius, the different physical spot sizes would be obscured.

Dimensional analysis catches many errors before you put numbers into a formula.

- $hc/\lambda$ is measured in joules.
- $H_e A_p/(hc/\lambda)$ is dimensionless and counts photons.
- $1/(\lambda N)$ has units m$^{-1}$ and represents a spatial frequency.
- $Q_\mathrm{FW}/\sigma_r$ is a ratio of electron counts, so its logarithm is defined.
- $f/D$ is dimensionless.
- MTF is a ratio of modulations and has no units.

Before taking the logarithm of a dimensional quantity, divide by a reference in the same units. An exposure difference in stops is the $\log_2$ of the exposure ratio.
