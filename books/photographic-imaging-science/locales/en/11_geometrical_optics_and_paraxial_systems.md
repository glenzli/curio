# Chapter 11. Geometrical Optics, Paraxial Matrices, and Basic Lens Parameters

So far we have treated the optical image reaching the sensor as an input. We now return to the lens to calculate where that image forms. A 50 mm thin lens focused at two meters has an image distance about 1.28 mm greater than at infinity. A real internal-focusing lens may move only one internal group. The barrel of a telephoto lens can also be shorter than its nominal focal length. These differences arise from the distribution of optical power, the positions of the principal planes, and the spacing between groups. Combining paraxial matrices for the individual refracting surfaces gives a system matrix from which we can calculate the effective focal length, principal plane locations, and back focal distance, then compare them with mechanical dimensions.

## 11.1 Snell's Law and the Paraxial Approximation

At the interface between isotropic media, the angle of incidence $\theta_1$ and the angle of refraction $\theta_2$ are both measured from the surface normal. Snell's law states

$$
n_1\sin\theta_1=n_2\sin\theta_2.                         \tag{11.1}
$$

It follows from Fermat's principle by finding a stationary value of the optical path length $\int n\,ds$. For paraxial rays, angles are small and ray heights are small compared with the radius of curvature. Then $\sin\theta\approx\tan\theta\approx\theta$, and the refraction law becomes linear.

We use the ray vector

$$
\boldsymbol r=\begin{pmatrix}y\\u\end{pmatrix},
\qquad u=n\theta,
$$

where $y$ is the height relative to the optical axis and $u$ is the reduced angle. Propagation over distance $d$ in a homogeneous medium of refractive index $n$ gives

$$
\begin{pmatrix}y_2\\u_2\end{pmatrix}
=\begin{pmatrix}1&d/n\\0&1\end{pmatrix}
\begin{pmatrix}y_1\\u_1\end{pmatrix}.                   \tag{11.2}
$$

The matrix expresses two updates, $y_2=y_1+(d/n)u_1$ and $u_2=u_1$. The ray keeps its direction in a homogeneous medium, and its height changes with slope and distance. For example, in air with $y_1=1$ mm and $u_1=0.01$ rad, propagation by 20 mm gives $y_2=1.20$ mm. The products of matrices below carry out such updates in sequence.

For refraction by a spherical surface of radius $R$, take $R>0$ when its center of curvature lies to the right. The surface power is

$$
\Phi=\frac{n_2-n_1}{R},
$$

and the paraxial refraction matrix is

$$
\begin{pmatrix}y_2\\u_2\end{pmatrix}
=\begin{pmatrix}1&0\\-\Phi&1\end{pmatrix}
\begin{pmatrix}y_1\\u_1\end{pmatrix}.                   \tag{11.3}
$$

**Derivation 11.1.** The paraxial inclination of the surface normal is approximately $-y/R$. Convert the incident and refracted angles from the optical axis to the normal and substitute them into the linearized Snell's law. Rearranging gives $n_2\theta_2=n_1\theta_1-(n_2-n_1)y/R$, which is Eq. (11.3). The signs follow the stated curvature convention. A different convention requires corresponding changes to the formulas.

## 11.2 Thin Lenses and the Lensmaker's Equation

Consider a thin lens in air with refractive index $n$ and surface radii $R_1,R_2$. Neglect its thickness and multiply the two refraction matrices to obtain its power and focal length.

$$
\Phi=(n-1)\left(\frac1{R_1}-\frac1{R_2}\right),
\qquad f=\frac1\Phi.                                      \tag{11.4}
$$

This is the first-order lensmaker's equation for a thin lens. For a thick lens, include the propagation matrix inside the glass to find the equivalent focal length and principal planes. The error from omitting thickness depends on the thickness, refractive index, and powers of the two surfaces. Section 11.3 works through an example. Aberrations from rays at large apertures require a calculation beyond first-order matrices.

With object distance $s>0$ on the object side and image distance $s'>0$ on the image side, the thin-lens imaging equation and magnification are

$$
\frac1s+\frac1{s'}=\frac1f,
\qquad m=-\frac{s'}s.                                    \tag{11.5}
$$

![Figure 11.1. Three paraxial construction rays for a thin lens](figures/numbered/11_thin_lens_rays.svg)

*Figure 11.1. A parallel ray, a ray through the optical center that is approximately undeviated, and a ray through the front focal point provide a geometric construction in the thin-lens model. The figure uses an object distance and an image distance both equal to twice the focal length, giving magnification $-1$. The red ray passes straight through the optical center, and the green ray through the front focal point emerges parallel to the axis. Use the principal planes for the equivalent construction in a thick system.*

**Proof.** A paraxial ray from an object point of height $y_o$ propagates by $s$, passes through the thin lens with matrix $L=\left(\begin{smallmatrix}1&0\\-1/f&1\end{smallmatrix}\right)$, and propagates by $s'$. The upper-right entry of the total matrix is

$$
B=s+s'-\frac{ss'}f.
$$

Rays from the same object point with different input angles must converge at the image plane, so the output height must be independent of the initial angle. Setting $B=0$ yields Eq. (11.5). The upper-left entry is then $A=1-s'/f=-s'/s=m$. $\square$

**Example 11.2 (A 50 mm lens focused at 2 m).** Set $f=50$ mm and $s=2000$ mm.

$$
s'=\frac{fs}{s-f}
=\frac{50\times2000}{1950}
\approx51.282\ \mathrm{mm},
$$

The extension from the infinity position is $1.282$ mm and the magnification is $m\approx-0.02564$. Moving an internal group in a real lens can also change the equivalent focal length and principal planes. Recalculate both from the new group positions.

## 11.3 Thick Systems, Principal Planes, and Focal Length

Surfaces and gaps act on light in the order in which it encounters them. The matrices are read from right to left. If a ray undergoes $M_1$ first and $M_2$ second, the total action is $M_2M_1$. For any axisymmetric paraxial system, combining the individual actions reduces the entire optical path to four coefficients.

$$
M=\begin{pmatrix}A&B\\C&D\end{pmatrix},
\qquad AD-BC=1
$$

Each propagation and refraction matrix has determinant one. With the reduced angle, this holds even when the input and output media have different indices. The entries $A,D$ are dimensionless, $B$ has units of length, and $C$ has units of inverse length. For $C\ne0$, the effective optical power is $\Phi=-C$. From here assume the input and output media are air, so the effective focal length is $f=-1/C$. If the common refractive index is $n\ne1$, the physical focal length is $f=-n/C$. The matrix can be factored into propagation to the front principal plane, an ideal thin lens, and propagation from the rear principal plane. This construction defines the two principal planes. The physical lens length can be less than or greater than the focal length, which is measured from a principal plane independently of the front element or mount.

When $C=0$, a parallel input bundle stays parallel at the output. The system is afocal and the finite-focal-length factorization does not apply. A telescope objective combined with its eyepiece is a familiar example.

The front and rear focal points, nodal points, and principal points are the cardinal points. With air at both ends, the nodal points coincide with their corresponding principal points. They separate when the input and output media have different indices. The nominal focal length in a lens specification is usually the paraxial effective focal length at infinity. Internal focusing at close range can cause focus breathing, a change in angle of view with focus.

When both reference planes lie in air, any system with $C\ne0$ can be factored as

$$
M=T(\ell_2)L(f)T(\ell_1),\qquad
f=-\frac1C,\quad
\ell_1=f(1-D),\quad \ell_2=f(1-A),                        \tag{11.6}
$$

Here $\ell_1$ is the signed distance from the input reference plane to the front principal plane, and $\ell_2$ is the signed distance from the rear principal plane to the output reference plane. Multiplying directly gives

$$
T(\ell_2)L(f)T(\ell_1)=
\begin{pmatrix}
1-\ell_2/f & \ell_1+\ell_2-\ell_1\ell_2/f\\
-1/f & 1-\ell_1/f
\end{pmatrix};
$$

The lower-left, upper-left, and lower-right entries give Eq. (11.6). The upper-right entry then agrees because $AD-BC=1$.

**Example 11.3 (Focal length, principal planes, and back focal distance of a thick biconvex lens).** A glass lens in air has refractive index $1.5$, center thickness 5 mm, and radii $R_1=+50$ mm and $R_2=-50$ mm. Using the reduced-angle coordinate gives the matrix

$$
\begin{aligned}
M&=
\begin{pmatrix}1&0\\-0.01&1\end{pmatrix}
\begin{pmatrix}1&5/1.5\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\-0.01&1\end{pmatrix}\\
&=
\begin{pmatrix}
29/30&10/3\\
-59/3000&29/30
\end{pmatrix}.
\end{aligned}
$$

The effective focal length is $f=3000/59\approx50.847$ mm. Also, $\ell_1=\ell_2=f/30=100/59\approx1.695$ mm, so each principal plane lies approximately 1.695 mm inward from its corresponding vertex. For parallel incident light, the back focal distance measured from the second vertex is

$$
\mathrm{BFD}=-\frac AC=\frac{2900}{59}\approx49.153\ \mathrm{mm},
$$

which differs from the effective focal length. Dropping the thickness gives 50 mm from the thin-lens equation and loses the displacement of the principal planes.

Choose **Telephoto · textbook example** and locate the rear group, principal planes, and image plane. Check the 200 mm effective focal length and the 100 mm back focal distance. Then choose **40 mm Spacing · Fixed Image Plane** and examine why the image becomes defocused when the rear group moves. **Finite Object Distance** keeps the groups in place and changes only the imaging conjugate.

<div data-mb-component="paraxial">

![Figure 11.2. Principal planes and effective focal length of a thick system](figures/numbered/11_principal_planes.svg)

*Figure 11.2. The effective focal length is measured from the rear principal plane and the back focal distance from the last optical surface vertex. Their difference comes from the principal plane position. The purple scale runs from $H'$ to $F'$, and the red scale from the back surface to $F'$. The dashed internal lines connect the equivalent principal planes. The actual ray paths inside the glass are not part of this construction.*

</div>

The interactive uses two thin groups in air, changing ray slopes and propagating rays group by group while using the system matrix to calculate principal planes and intersections. Its prescription differs from that of the thick glass lens above, and the ray paths are computed separately. Switch between telephoto and retrofocus to compare effective focal length, back focal distance from the rear group, and principal plane coordinates from the front group. The afocal configuration has no finite focal length or principal plane readout.

The same matrix also gives finite conjugates. Let the object point be $s>0$ to the left of the input reference plane, and let $q$ be the signed distance from the output reference plane to the image plane. The upper-right entry of $T(q)MT(s)$ is $As+B+q(Cs+D)$. Setting it to zero gives

$$
q=-\frac{As+B}{Cs+D},\qquad m=A+qC,\quad Cs+D\ne0.       \tag{11.6a}
$$

Here $s$ is measured from the input reference plane. For $q<0$, the backward extensions of the emerging rays intersect, shown as dashed lines. If $Cs+D=0$, rays from that point are parallel at the output and there is no finite image distance. An afocal system, $C=0$, is a property of the system. Parallel output for a particular object point is a property of that conjugate. An afocal system can still form a finite image of a finite object. The interactive compares the matrix image distance with the intersection from surface-by-surface tracing.

### Refraction and Propagation in a Thick Lens

The preceding interactive illustrates an equivalent system with two thin groups in air. This one uses the thick glass lens from Example 11.3. The surface powers are $\Phi_1=(n-1)/R_1$ and $\Phi_2=(1-n)/R_2$, and propagation inside the glass has matrix $T_g=\left(\begin{smallmatrix}1&d/n\\0&1\end{smallmatrix}\right)$. Multiplying in propagation order, the lower-left entry of $M=S_2T_gS_1$ gives

$$
\Phi=-C=\Phi_1+\Phi_2-\frac d n\Phi_1\Phi_2
=(n-1)\left[\frac1{R_1}-\frac1{R_2}
+\frac{(n-1)d}{nR_1R_2}\right].
$$

This thick-lens lensmaker's equation follows from the same matrix multiplication. The interactive cross-checks ray intersections by updating angles independently at each surface. Inside the glass the physical slope is the reduced angle divided by $n$, so propagation through thickness $d$ uses that slope.

Switch from **Book Example · Thick Biconvex Lens** to **Remove Thickness**. Compare the effective focal length, back focal distance, and positions of the two principal planes. Then select **Thicker Glass** to change just the center thickness and see why the two focal distances separate. The thickness is a propagation interval inside the glass, so its effect on the focal distances comes through the system matrix.

<div data-mb-component="thick-lens">

![Interactive illustration of propagation through a spherical thick lens, its principal planes, and its back focal distance](figures/experiments/thick-lens/fallback.svg)

*Interactive illustration with n = 1.5, thickness 5 mm, R₁ = +50 mm, and R₂ = −50 mm. Propagation between the vertices uses the glass refractive index. Blue lines locate the surface vertices, dashed purple lines mark the principal planes, and the blue fill shows the glass interval between the vertices.*

</div>

Remove the thickness and the effective focal length returns to 50 mm, with both principal planes coincident. Keep the thickness and Example 11.3 gives 50.847 mm effective focal length and 49.153 mm back focal distance. The paraxial model gives first-order focal lengths and principal planes. To calculate spherical aberration at large apertures, find the exact intersections with the spheres and trace the rays using Snell's law without linearizing it.

## 11.4 Aperture Stops, Pupils, and f-Number

The aperture stop is the physical element that limits the angular spread of an on-axis ray bundle. Its image through the front groups as seen from object space is the entrance pupil. Its image through the rear groups as seen from image space is the exit pupil. The entrance pupil diameter $D_\mathrm{EP}$ determines the f-number at infinity.

$$
N=\frac f{D_\mathrm{EP}}.                                \tag{11.7}
$$

![Figure 11.3. Aperture stop, entrance pupil, and exit pupil](figures/numbered/11_pupils.svg)

*Figure 11.3. The entrance and exit pupils are images of the aperture stop formed by the front and rear groups, respectively. Thin lenses represent both groups. The gap between the black baffles is the stop opening. Orange and cyan rays image the upper edge of the opening on the two sides. The entrance pupil construction traces from the stop toward object space, with the rays bending at the lens.*

The front element diameter can differ from the entrance pupil diameter because the front groups can magnify or reduce the apparent stop. Off-axis bundles can also be cut off by the barrel and element rims, producing mechanical vignetting and cat's-eye bokeh.

The image-side numerical aperture is

$$
\mathrm{NA}'=n'\sin\alpha',
$$

In air, at infinity and in the paraxial limit, $\mathrm{NA}'\approx1/(2N)$. At high numerical aperture, use the sine rather than the small-angle approximation. Macro imaging also requires the working f-number and pupil magnification.

### The Two Conjugate Images of the Stop

Take the optical axis as the $z$ coordinate, positive to the right. Place the front and rear thin groups at $0,d$ and the stop at $s\in(0,d)$. Let their powers in air be $\phi_1,\phi_2$, in mm$^{-1}$, and the actual stop diameter be $D_s>0$. Treat the stop as an object viewed through the front group toward the left and through the rear group toward the right. The thin-lens conjugate conditions give the positions and signed transverse magnifications of the finite pupil images.

$$
z_\mathrm{EP}=\frac{s}{1-s\phi_1},\qquad
m_\mathrm{EP}=\frac{1}{1-s\phi_1},\qquad
z_\mathrm{XP}=d-\frac{d-s}{1-(d-s)\phi_2},\qquad
m_\mathrm{XP}=\frac{1}{1-(d-s)\phi_2}.                 \tag{11.9a}
$$

For the front group, write $T(q)L(\phi_1)T(s)$ in a local propagation coordinate directed to the left. Its upper-right entry is $B=s+q(1-s\phi_1)$. Setting $B=0$ gives $q=-s/(1-s\phi_1)$, which converts to the common coordinate $z=-q$. The matrix entry $A$ is then the $m_\mathrm{EP}$ above. For the rear group, use distance $d-s$ in the same calculation and convert back via $z=d+q$. The two pupil diameters are therefore $|m_\mathrm{EP}|D_s$ and $|m_\mathrm{XP}|D_s$. Negative magnification means the image of the stop is inverted. The diameter remains positive.

When the front pupil lies at $z<0$, the rays emerging to the left meet and form a real image. For $z>0$, their backward extensions meet at a virtual image. At the rear, $z>d$ gives a real image and $z<d$ a virtual image. When a denominator vanishes, the construction rays are parallel and the corresponding pupil is at infinity. It has no finite circle to draw. With zero power in the relevant group, the pupil coincides with the stop. This model assumes the middle element is the aperture stop and the other groups do not clip the rays.

The starting preset is **One Virtual Pupil, One Real Pupil**. Find the actual stop in the construction, then follow the front group's ray extensions to the entrance pupil and the rear group's rays to the exit pupil. Select **Entrance Pupil at Infinity** and see how the bundle becomes parallel in place of an intersection. Varying the stop diameter changes only pupil size. Moving the stop also changes its conjugates and whether the pupils are real or virtual.

<div data-mb-component="pupils">

![Interactive construction of entrance and exit pupils formed by two thin groups](figures/experiments/pupils/fallback.svg)

*Interactive illustration with group spacing 100 mm, front group power 10 D, and rear group power 20 D. A 2 mm stop lies at $z=25$ mm. The entrance pupil is a virtual image at $z=33.333$ mm, diameter 2.667 mm. The exit pupil is a real image at $z=250$ mm, diameter 4 mm. Dashed lines show backward extensions. The horizontal and vertical scales differ.*

</div>

The demonstration compares matrix conjugates with intersections from independent surface-by-surface ray tracing. Playback steps through the construction. The infinity preset shows parallel rays and no finite pupil diameter. The f-number at infinity is reported only for positive total power and a finite entrance pupil. Predicting actual clipping also requires the positions and radii of every opening. The next example supplies finite apertures, while the pupil construction above assumes no clipping by the other groups.

### Finding the First Aperture That Blocks a Ray

Use two thin groups in air at $z=0,60$ mm, with powers 0.01 and 0.02 mm$^{-1}$, respectively. Place three circular openings at $z=0,25,60$ mm with radii $R_1,R_m,R_2$. The paraxial slope for an object point at infinity is $\boldsymbol u=(u,0)$, with $u=\theta$ in radians, and the entrance-plane coordinates are $\boldsymbol h=(h_x,h_y)$. Propagation to each opening gives its ray height. A transmitted ray must satisfy

$$
|\boldsymbol h|^2\le R_1^2,\qquad
|0.75\boldsymbol h+25\boldsymbol u|^2\le R_m^2,\qquad
|0.4\boldsymbol h+60\boldsymbol u|^2\le R_2^2.            \tag{11.9b}
$$

Use mm for lengths and rad for slopes. The first group changes the slope to $\boldsymbol u-0.01\boldsymbol h$. Propagation by 25 or 60 mm gives the last two expressions. A ray arrives at the rear opening before refraction by the rear group, so the test at that opening is independent of the second group's power. A ray that passes is then refracted by the rear group. For an on-axis object at infinity, the focal plane lies at $z=60+200/9$ mm. A ray stops at the first opening whose inequality it fails.

An independent matrix calculation also gives the transmitted area. The height at opening $i$ is $A_i\boldsymbol h+B_i\boldsymbol u$. In this example, the pairs $(A_i,B_i)$ are $(1,0),(0.75,25\ \mathrm{mm}),(0.4,60\ \mathrm{mm})$. Referred back to the entrance plane, each inequality defines a disk.

$$
\left(h_x+\frac{B_i}{A_i}u\right)^2+h_y^2
\le\left(\frac{R_i}{|A_i|}\right)^2.                   \tag{11.9c}
$$

The intersection of the three disks is the transmitting entrance area for the chosen direction. On axis, the centers coincide and the smallest $R_i/|A_i|$ identifies the aperture stop. Tied minima limit transmission jointly. Changing the apertures can move the limiting surface, so which stop limits the bundle is a result of the calculation. Off axis, the centers separate along $h_x$ and their intersection can shrink even though the openings have fixed radii.

The centers are collinear, which lets us calculate the area analytically. Let the center and radius of each circle be $c_i,r_i$, respectively. The common $h_x$ interval is $[\max_i(c_i-r_i),\min_i(c_i+r_i)]$. An empty interval gives zero area. Otherwise, the full width of the intersection is $2\min_i\sqrt{r_i^2-(h_x-c_i)^2}$. Split the integral at the points where two arcs have the same height. On each segment integrate the lowest arc, using the antiderivative $(h_x-c_i)\sqrt{r_i^2-(h_x-c_i)^2}+r_i^2\arcsin[(h_x-c_i)/r_i]$. This gives an analytical result independent of the ray-grid count.

Start with **Off-Axis Clipping** and use the entrance-area plot to see which surface first stops each ray. Then select **Enlarge Rear Opening** and check whether the transmitting area grows. For an on-axis comparison, return to **Off-Axis Clipping** before choosing **On-Axis Comparison**, so all three openings retain the same radii. Playback traces each surface to locate obstructions. It uses the same computed transmitting area throughout.

<div data-mb-component="apertures">

![Interactive illustration of clipping at physical apertures and the intersection of three disks on the entrance plane](figures/experiments/apertures/fallback.svg)

*Interactive illustration with two thin groups 60 mm apart, a 2° incident paraxial angle, and opening radii 4, 1.5, and 1.2 mm. In the upper plot, each ray ends at the first obstruction. The lower plot maps the three openings back to the entrance plane, with their intersection in blue. The ray diagram uses different horizontal and vertical scales. The disk plot uses the same scale for both transverse coordinates.*

</div>

The demonstration counts transmitted rays on a uniform two-dimensional grid and compares the result with the analytical area of the three-disk intersection. Playback reveals the fixed ray paths in propagation order and keeps the first obstruction of each ray. The readout gives geometric area and its ratio to the on-axis area. Illumination projection from Chapter 1, diffraction, pixel response, and the brightness distribution of a defocused image require more than this entrance-area calculation. The first-order geometry uses thin groups. Propagation through thick glass and pupil distortion in a real lens require a separate prescription.

## 11.5 Angle of View, Format, and Equivalence

For a sensor dimension $d$, at infinity and with negligible distortion, the corresponding angle of view is approximately

$$
\Theta=2\arctan\frac{d}{2f}.                              \tag{11.8}
$$

To keep the same angle of view on a smaller sensor from the same camera position, scale the focal length in proportion to the format. If focus distance and final viewing size stay the same and the acceptable circle of confusion scales with the format, reducing the f-number by the same factor gives approximately the same depth of field in the paraxial model. At the same shutter speed, spectrum, and transmittance, these settings also bring entrance pupil diameter and total light collection close together. Holding only the f-number fixed gives the same image-plane exposure per unit area. The sensor areas differ, so the total photon counts differ.

**Example 11.4.** A 50 mm lens on a 36 mm-wide full-frame sensor gives a horizontal angle of view of $2\arctan(36/100)\approx39.6^\circ$. A 24 mm-wide APS-C sensor needs about $33.3$ mm for that angle. The 50 mm lens on full frame at $f/4$ has a 12.5 mm entrance pupil. Using approximately $f/2.67$ with 33.3 mm on APS-C gives the same 12.5 mm entrance pupil and brings depth of field and total light collection close together.

The transmitting area can also serve as input to a wave-optics model for the shape and energy of a defocused point image. The [off-axis cat's-eye demonstration in Chapter 13](13_aberrations_and_field_behavior.md#off-axis-clipping-and-cats-eye-bokeh) uses the geometry of intersecting apertures and distinguishes aperture clipping, quadratic defocus phase, and flux under fixed illumination.

## Exercises

<div data-mb-exercise="ex-11-1">

**Exercise 11.1.** Use Eq. (11.4) to calculate the focal length of a thin biconvex lens with $n=1.5$, $R_1=100$ mm, and $R_2=-100$ mm.

</div>

<div data-mb-exercise="ex-11-2">

**Exercise 11.2.** An 85 mm thin lens is focused at 1 m. Find its image distance, extension from infinity focus, and transverse magnification.

</div>

<div data-mb-exercise="ex-11-3">

**Exercise 11.3.** Show that two propagation matrices in the same homogeneous medium satisfy $T(d_2)T(d_1)=T(d_1+d_2)$.

</div>

<div data-mb-exercise="ex-11-4">

**Exercise 11.4.** A thick system in air has the vertex-to-vertex matrix $M=\left(\begin{smallmatrix}0.9&20\\-0.005&1.0\end{smallmatrix}\right)$, with mm as the unit of length. Verify the determinant. Find the effective focal length, $\ell_1,\ell_2$ in Eq. (11.6), and the back focal distance measured from the rear surface vertex.

</div>
