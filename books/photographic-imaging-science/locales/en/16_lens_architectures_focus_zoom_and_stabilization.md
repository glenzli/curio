# Chapter 16. Lens Architectures, Focus, Zoom, Stabilization, and Telecentricity

Turn a zoom ring and several groups inside the lens may move at once. Some change the total focal length while others keep the sharp image near the sensor. Focusing and stabilization also change optical paths by moving groups. The same lens can therefore behave differently at different distances, focal lengths, and apertures. Building on the preceding chapters on materials and aberrations, this chapter studies how moving lens groups affects focal length, image scale during focusing, depth of field, and image displacement.

### Holding the Image Plane, a Distant Scene Direction, and a Blur Criterion Fixed

First identify the positive and negative powers in the architectures of §16.1, then compare group motions in the following order.

1. In the floating-focus demonstration, vary the distance of a nearby object point while keeping one distant scene direction fixed. Check separately whether the object point stays in focus and whether the image height of that distant direction changes. The two measurements track focus and the definition of focus breathing used here.
2. In the zoom demonstration, keep the sensor position fixed, turn compensation off, then restore the compensator solution. Check whether the rays still converge on the original image plane after the second group moves. When the compensation problem has no valid solution, stop at the mechanical limits of group travel.
3. In the depth-of-field demonstration, fix the lens and object distance and change only the permissible circle of confusion. The geometrical bundle remains fixed while the range of acceptable distances changes. Use the three-dimensional cone to compare cross-section sizes on either side of focus.
4. In the stabilization demonstration, first observe uncompensated displacement. Then enable lens-group or sensor compensation on its own and finally try applying both at full strength. Alignment at one instant during a frame can leave a large RMS residual over the exposure. Increasing the correction amplitude cannot remove latency. Next examine digital compensation, distinguishing within-exposure stabilization, repositioning between frames, and the available crop margin.
5. In the telecentric demonstration, move the object or image plane and read the chief-ray angle and lateral scale separately. Telecentricity requires checking off-axis object points and pupil conjugacy as well as the zero chief-ray angle on axis.

These demonstrations use first-order geometry, integration over an exposure, or an acceptable-blur criterion. Establishing how floating groups correct close-focus aberrations in a real lens requires prescription-based tracing or an explicit wavefront model. Group trajectories from the two-constraint solution alone are insufficient.

## 16.1 Common Distributions of Optical Power

In a lens cross section, the counts of elements and groups first tell you how the glass elements are separated by air. One group may be a single element or several cemented elements. To compute first-order conjugates, a thick group can also be replaced by an equivalent thin group. Counts of these equivalent groups can differ from the catalog counts. To understand a layout, locate the stop first and then identify how positive and negative power are distributed on either side.

| Common layout | Basic arrangement | Main design considerations |
|---|---|---|
| Cooke triplet | Three air-spaced elements with positive, negative, and positive powers, the negative one in the middle | Distributes power, chromatic correction, and field curvature among very few elements. Residual aberrations become harder to balance as aperture and field of view increase. |
| Tessar | Typically four elements in three groups, with a cemented rear doublet | Retains the overall positive–negative–positive layout and gains degrees of freedom from the cemented interface and choice of glass. |
| Double Gauss | Nearly symmetric about the stop, commonly six elements in four groups with cemented groups on the inside | Suits fast normal lenses and some moderate short-focus designs, balancing spherical, chromatic, and off-axis aberrations. |
| Sonnar | Distributes positive and negative power with fewer air spaces and more cemented elements | Historically combined a large aperture with a compact layout. Versions differ in element count and correction priorities. |
| Retrofocus | Negative front group and positive rear group | Provides a long back focal distance at short effective focal length while accommodating strongly off-axis bundles and correcting distortion. |
| Telephoto | Positive front group and negative rear group | Makes the distance from the first group to the image plane shorter than the effective focal length. Common in long-focus designs. |
| Nearly symmetric wide-angle | Similar optical sections on either side of the stop, with the rear section possibly close to the image plane | Balances some distortion and lateral chromatic aberration while managing edge chief-ray angles and sensor response. |
| Catadioptric | Mirrors fold the optical path, with refractive elements for correction | Shortens the axial length. Central obstruction, a fixed or limited aperture, and the resulting defocused shape also enter the design. |

Compared with the triplet, the Tessar gains a cemented interface with its own curvature and refractive-index pairing. That extra freedom can redistribute chromatic aberration and field curvature at the same total focal length. The near symmetry of the Double Gauss also serves an optical purpose. With a symmetric structure, matched conjugates, and the appropriate stop position, some off-axis aberrations can balance each other. Photographic lenses often work across conjugates from infinity to close focus, and designers can depart from strict symmetry to improve performance at a particular operating point. Actual cross sections appear in [Nikon's description of triplet and Tessar designs](https://imaging.nikon.com/imaging/information/story/0081/) and its [six-element, four-group Double Gauss example](https://imaging.nikon.com/imaging/information/story/0037/index.html). Its [historical design notes](https://imaging.nikon.com/imaging/information/story/0089/) discuss trade-offs between the Sonnar and Double Gauss.

Modern prime lenses often combine aspheres, low-dispersion materials, floating focus groups, and digital correction. Zoom lenses have more moving groups. A design name suggests an organizing principle. Image quality in use depends on the full prescription, stop, object distance, and focus setting.

Compare “Telephoto · textbook example” with “Retrofocus.” Measure focal length from the principal plane and back focal distance from the rear group. Return to the telephoto example and vary only the group spacing to see how the image plane and principal planes move. The real lens cross sections below add the glass interfaces. Here the two thin groups isolate the effect of positive and negative power on lens length.

<div data-mb-component="paraxial">

![Figure 16.1. Optical power layouts for Double Gauss, retrofocus, and telephoto lenses](figures/numbered/16_lens_architectures.svg)

*Figure 16.1. Outward arrows on a thin-group symbol indicate positive power, and inward arrows indicate negative power. The black opening is the stop. The symbols locate equivalent planes. The prescription specifies the actual curvatures and thicknesses. The retrofocus layout allows a longer back focal distance, and the telephoto layout allows a shorter physical length. Aberrations, the stop, and the principal planes still depend on the full group arrangement.*

</div>

This panel reuses the two-thin-group paraxial experiment from Chapter 11. The telephoto preset has front power $+10$ D, rear power $-10$ D, and 50 mm spacing. The retrofocus preset uses front power $-10$ D, rear power $+15$ D, and 50 mm spacing. Their effective focal lengths and back focal distances are 200 mm and 100 mm for the telephoto, and 80 mm and 120 mm for the retrofocus. Trace five rays from the same object point or in the same parallel bundle. Their height span at the image plane gives a measure of geometric defocus. See Chapter 12 for diffraction spots and spatial-frequency response. The cross sections below show real optical structures corresponding to these power layouts.

![Figure 16.2. Glass cross sections of six classic lens layouts](figures/numbered/16_classical_layouts.svg)

*Figure 16.2. Surfaces, thicknesses, and materials come from numerical examples in six public patents. Each example is uniformly scaled to a calculated focal length of 50 mm. G numbers identify groups separated by air, and curves within regions of the same color are cemented interfaces. The blue rays belong to one monochromatic bundle. Each panel is magnified independently, with equal horizontal and vertical scales and its own scale bar. Clear apertures and stop positions appear in the prescriptions below. Axial length is measured from the first surface vertex to the paraxial image plane.*

### Triplet with a Negative Element Between Two Positive Elements

The triplet shown comes from a numerical example by Taylor. G1 converges the bundle, G2 spreads it again, and G3 brings it back toward the image plane. The negative element and its two air gaps supply correction degrees of freedom beyond canceling part of the front element's power. At the common focal-length scale of 50 mm, the three group powers are about +82.19, −90.37, and +18.87 D. Their sum is about 10.69 D, while the complete system has power 20 D. Translation between groups changes the ray heights, so compute system power by tracing through the groups in sequence or multiplying their matrices.

Three separate singlets give a simple physical layout. Changing one curvature usually affects spherical, chromatic, and off-axis aberrations together. As the aperture and field grow, the low element count limits the number of conditions that can be met simultaneously.

### Refraction Inside the Tessar's Cemented Rear Group

In the Tessar example, L1 and L2 are separate and L3 and L4 are cemented, for four elements in three groups. The curved interface in the rear group joins different materials and has optical power of its own. Take light to travel from left to right, with $R>0$ if the center of curvature is to the right. Let $n_L,n_R>0$ be the refractive indices on the two sides, $y$ the ray height, and $\theta_L,\theta_R$ the ray inclinations in radians. In the paraxial limit, the surface normal angle is about $-y/R$. Linearizing Snell's law gives

$$
n_R\theta_R=n_L\theta_L-\Phi_s y,\qquad
\Phi_s=\frac{n_R-n_L}{R}.
$$

When $R,y$ are in mm, $\Phi_s$ is in mm$^{-1}$. At the original table's nominal 100 mm scale, $n_L=1.52110,n_R=1.61132,R=25.2$ mm, so

$$
\Phi_s=\frac{1.61132-1.52110}{25.2}
\approx0.00358016\ \mathrm{mm}^{-1}=3.58016\ \mathrm D.
$$

The cemented interface has positive optical power. If both materials had the same index, refraction of monochromatic light at the interface would vanish. The rear group's materials and internal interface are therefore important to understanding the difference between the Tessar and the triplet.

### Double Gauss with Two Meniscus Pairs Around the Stop

This example uses Baker's six-element, four-group prescription. G1 and G4 are the outer positive elements. G2 and G3 are cemented doublets, each with net negative power, with their concave surfaces facing each other. The stop is in the central air gap. Follow the rays to see how the four groups change convergence in sequence. Then compare the two sides to identify the Double Gauss layout.

With appropriate conjugates and a matching stop position, symmetry helps balance some off-axis aberrations. In ordinary photographic use, object and image distances are asymmetric. Actual designs can also change the front and rear curvatures, glasses, and thicknesses. The two sides differ numerically even in this nearly symmetric example. Spherical and axial chromatic correction still depend on the choice of materials and surfaces.

### Sonnar with a Cemented Central Triplet

Here Bertele's six-element, three-group version has a singlet at G1, a cemented triplet at G2, and a cemented doublet at G3. The overall arrangement is still positive–negative–positive, but the two internal interfaces in the negative middle group allow separate choices of curvature and material. Compared with the six-element, four-group Double Gauss, this example reduces air–glass interfaces from eight to six and increases cemented interfaces from two to three.

Fewer air-spaced groups change both reflection paths and assembly. Cementing puts some correction degrees of freedom at material interfaces. Coatings, aperture, and baffling still affect flare and transmission. The stray-light analysis of Chapter 15 must follow the complete paths.

### A Negative Element Within the Converging Rear Section of a Retrofocus Lens

In Angénieux's example, the negative front meniscus G1 expands a parallel ray bundle. After a relatively long air gap, the bundle enters the net converging section G2–G5. G4 itself is a negative element. The positive rear power in this layout refers to the rear section as a whole. The larger bundle near the front and the long gap also help explain the clear space needed in this kind of lens.

At the scaled size, the effective focal length is 50 mm, the back focal distance is about 52.52 mm, and the first surface to image plane distance is about 135.83 mm. Rear clearance comes from the overall layout and the principal plane locations. Trade-offs include a greater axial length and the challenge of correcting distortion, aberrations, and clipping over a large field. Retrofocus identifies the layout. Whether a lens is wide-angle depends on the matched format and field of view.

### A Positive Last Element Within the Negative Rear Section of a Telephoto Lens

In Merté's example, the front singlet is positive. The middle cemented triplet and the last element form a negative rear section together. The last element L5 is positive on its own, so its shape alone cannot identify the telephoto behavior. The interactive panel reports both the singlet power of G3 and the combined optical power of the rear four elements.

At a scale of 50 mm focal length, this early prescription measures about 49.24 mm from the first surface to the image plane, a modest reduction. The preceding two-thin-group example has a focal length of 200 mm and a first-surface-to-image-plane distance of 150 mm, for a telephoto ratio of 0.75. The amount of shortening must be calculated for each telephoto layout.

Start with the Double Gauss cross section. Select G3 in the Tessar and then G2 in the Sonnar. Match the highlighted glass to the group table and surface numbers. Keep the incident bundle at 1.5 mm while comparing layouts. Then widen only the bundle and see how the displacement plot departs from the paraxial reference. Changing the vertical-axis magnification rescales the error plot while leaving the rays fixed.

<div data-mb-component="lens-atlas">

![Interactive atlas of six classic lens layouts, cemented groups, and surface-by-surface Snell tracing](figures/experiments/lens-atlas/fallback.svg)

*Interactive demonstration. Selecting a G number synchronizes the highlighted elements, L numbers, group power, and explanation. Solid rays are intersected with each surface and refracted by Snell's law. Dashed lines give the paraxial reference. The ray diagram shows 5 of the 21 samples, while the image-plane displacement plot uses all transmitted samples and can use a fixed vertical scale. The prescription table gives coordinates, curvature, refractive indices on both sides, clear aperture, and original source for each S surface.*

</div>

Tessar group G3 contains two glass elements with the cemented interface S6. Sonnar group G2 contains three. Retrofocus G4 and telephoto G3 also illustrate how the sign of one element's power can differ from that of an entire functional section. Increasing the incident bundle half-width from 1.5 mm to 3 mm shows how the finite bundle departs from the paraxial reference. Changing the vertical axis of the displacement plot adjusts the display only. Clipped rays terminate before the image plane.

The cross-section experiment keeps the curvatures and group spacings of the public prescriptions. Now return to adjustable thin groups to isolate how spacing changes total focal length, back focal distance, and principal planes. The panel lists each group's inputs.

Compare “Retrofocus” and “Telephoto” to read the back focal distances and effective focal lengths. Return to “Double Gauss” and adjust only the group-spacing multiplier. The power list, principal planes, and image plane update together. The thin-group diagram illustrates the first-order layout. Full-field image quality requires more than the few in-focus rays shown here.

<div data-mb-component="lens-layouts">

![Interactive demonstration of equivalent ray paths for triplet, Tessar, Double Gauss, retrofocus, and telephoto layouts](figures/experiments/lens-layouts/fallback.svg)

*Interactive demonstration. The initial Double Gauss layout uses four thin groups with powers +25, −12, −12, and +25 D at positions 0, 12, 28, and 40 mm. A close-up preserves the group relationships. The full path extends to the paraxial image plane. The intersection of the same monochromatic ray bundle after passage through the groups gives an independent check against the matrix focal length.*

</div>

Switch to “Retrofocus” and “Telephoto” to reproduce the preceding two-group models and their respective focal lengths and back focal distances of 80/120 mm and 200/100 mm. Return to “Double Gauss” and vary the group spacing to see how total focal length and principal planes change together. The thin groups have no specified surface curvatures, material dispersion, or higher-order wavefront aberrations. This step explains conjugates and length. Use the wavefront model of Chapter 13 or an actual prescription to compare aberrations.

At larger group spacings, even a layout that originally converged can have negative back focal distance. For example, a spacing multiplier of 1.5 for the thin-group Double Gauss model gives a BFD of about −16.46 mm. The emerging rays diverge, and their backward extensions locate the virtual image reference plane. The dashed purple lines show those extensions. A physical sensor cannot receive an in-focus image at the virtual plane.

## 16.2 Focus, Floating Groups, and Focus Breathing

Unit extension focusing follows Eq. (11.5). The mechanism is simple, but long-focus and macro lenses can require substantial travel. Internal focusing moves an inner group and can reduce the mass that must move. Changing the group spacing also changes the system matrix, so effective focal length, aberrations, and entrance pupil position can vary with focus distance.

Floating systems move two or more groups along different trajectories to compensate for close-range spherical aberration, field curvature, and astigmatism. An infinity MTF chart does not predict close-focus MTF. If the manufacturer reports only infinity data, measure at the working distance of interest.

Focus breathing is a change in angle of view or magnification during focusing. With the camera and object stationary, the object stays fixed relative to the camera body, but its distance from a moving principal plane can change. Image scale depends on effective focal length and on the positions of the principal planes and image plane. Internal focusing can change these quantities enough to produce visible breathing. Cinema lenses often use compensation between groups to reduce it. The label “internal focusing” alone gives no measure of breathing.

**Example 16.1 (Image Scale During Focusing at Fixed Focal Length).** Take a thin lens of fixed focal length 50 mm, a stop in the lens plane, and a 36 mm-wide sensor. At infinity focus, the image distance is 50 mm. At an object distance of 2 m, the image distance from Chapter 11 is 51.282 mm. Rays from the lens center to the image-plane edges give the angular coverage

$$
2\arctan\frac{36}{2\times50}\approx39.60^\circ,\qquad
2\arctan\frac{36}{2\times51.282}\approx38.68^\circ.
$$

At the same distant scene direction, the image height of the chief ray changes in proportion to image distance, by a factor of about $51.282/50=1.0256$. At close focus, the background is defocused, but the angular scale measured from its point-image centers still changes. This thin-lens model focuses by changing the lens-to-image-plane spacing and shows how breathing can occur at fixed effective focal length. Real internal-focus systems also change focal length, pupils, and principal planes. Measure their actual images, since the infinity angle-of-view formula alone does not incorporate all of those changes.

A second moving group can satisfy another constraint. Use the three thin groups of the zoom example below, with powers $+10,-20,+20$ D. Fix the front group and stop at zero and the image plane at 200 mm. Groups 2 and 3 are at $v,c$, respectively. This is a first-order imaging model. A real floating group often uses the second degree of freedom for aberration correction, whereas here it maintains the angular scale of a fixed distant direction so that focus breathing can be compared directly. A paraxial ray diagram alone cannot evaluate the aberration correction.

Let $M_S=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$ be the matrix from immediately before the front group to the fixed image plane. An axial object point is at distance $s$ from the front group. A ray through the front group at height $h$ has incident inclination $h/s$, so its image-plane height is $h(A+B/s)$. The focus condition is $A+B/s=0$. A chief ray from a distant direction at inclination $\theta$ through the stop center has input $(0,\theta)$ and point-image center height $B\theta$. Coordinating the two groups therefore amounts to solving

$$
A+\frac Bs=0,\qquad B=K,\qquad K=100\ \mathrm{mm}.
$$

At $s=\infty$, set $1/s$ to zero. $K$ is the scale relating image height to incoming direction. Its value can differ from effective focal length at finite focus. Since the distant scene is blurred at close focus, measure the scale using the centers of its point images.

The equations can also be solved without tracing rays through the groups. Let $p_i$ be the group powers in mm$^{-1}$. The upper-left matrix entry after removing the front group is $a_u=A+p_1B=K(p_1-1/s)$. Set $q=1-p_3(200-c)$. Expanding the straight-line propagation between the rear two groups and their two refractions gives

$$
q=a_u(1-p_2v)+p_2K,\qquad
a_u=q-p_2\{q(c-v)+200-c\}.
$$

The first equation makes $c=200+(q-1)/p_3$ linear in $v$. Substitution into the second gives a quadratic in $v$. At the infinity reference, this reduces to a linear equation with solution $v=50,c=150$ mm. The interactive model solves directly using the traced image-plane heights of two rays. The elimination equations provide an independent ground-truth comparison.

Keep the object distance at 1 m and compare “Rear-group focus only” with “Coordinated two-group focus.” Confirm both bring the object into focus, then read the angular scale for the fixed distant direction. Next, move the object to 0.5 m and observe the new coordinated group positions. A preset outside the allowed travel should report that no solution exists and display the focus for the actual group positions.

<div data-mb-component="floating">

![Interactive demonstration of coordinated two-group focusing at finite distance with fixed distant-scene scale](figures/experiments/floating/fallback.svg)

*Interactive demonstration. For an object 1 m to the left of the front group, both rear-group-only motion and coordinated two-group motion can focus at the fixed image plane. The angular scales for a fixed distant direction differ. The rays represent an on-axis paraxial bundle. The scale compares point-image centers and does not represent close-focus aberrations.*

</div>

At $s=1$ m, moving only the rear group gives $c\approx142.116$ mm and an angular scale of about $78.835$ mm/rad. Coordinated motion gives $v\approx57.997,c\approx147.197$ mm. The angular scale stays at 100 mm/rad while the effective focal length is about 139.926 mm. Both solutions focus the object, but they show different breathing. Groups 2 and 3 are restricted to 10–70 mm and 90–190 mm, respectively. At 0.4 m, the travel limits prevent satisfying both constraints. The demonstration stops automatic motion and reports the defocus at the actual positions.

## 16.3 Variator and Compensator Groups

For two thin lenses with powers $\Phi_1,\Phi_2$ in air at separation $d$, the combined optical power is

$$
\Phi=\Phi_1+\Phi_2-d\Phi_1\Phi_2.                        \tag{16.1}
$$

Multiplying the lens matrices with the intervening translation matrix gives

$$
M=L_2T(d)L_1=
\begin{pmatrix}
1-d\Phi_1&d\\
-(\Phi_1+\Phi_2-d\Phi_1\Phi_2)&1-d\Phi_2
\end{pmatrix}.                                           \tag{16.1a}
$$

Reading $-C$ gives Eq. (16.1), and the back focal distance for parallel incident rays is $\mathrm{BFD}=(1-d\Phi_1)/\Phi$. For example, with focal lengths $+100$ mm and $-100$ mm for the front and rear groups and a spacing of 50 mm, the total focal length is 200 mm, the back focal distance is 100 mm, and the axial distance from the first group to the image plane is 150 mm. This is a paraxial example of a telephoto layout shorter than its effective focal length. Reducing the spacing to 40 mm increases the total focal length to 250 mm and the back focal distance to 150 mm. The original sensor position is then out of focus.

In a zoom lens, the variator mainly changes focal length, while the compensator moves to hold the image plane fixed. Modern multi-group designs use cams or electronic control to coordinate several trajectories. Aberrations, aperture, minimum focus distance, and physical length must be balanced across the zoom range. A constant-$f/2.8$ zoom is therefore much more complex than a prime with the corresponding specifications.

The interactive model uses three thin groups with powers $+10,-20,+20$ D. The front group is fixed at $z=0$, the variator is at $z=v$, the compensator is at $z=c$, and the image plane is fixed at $S=200$ mm. Control the motions separately. First lock the third group and move only the second. Then enable automatic compensation and observe how the third group brings the ray intersection back to the original image plane. The powers and positions define a paraxial compensation example. Curvatures, thicknesses, and aberration correction still require design.

Convert the powers to mm$^{-1}$. The three-group matrix and the matrix including translation to the image plane are

$$
M_3=L_3T(c-v)L_2T(v)L_1,\qquad
M_S=T(S-c)M_3.                                         \tag{16.1b}
$$

For on-axis parallel incidence, the initial angle is zero and focus requires a zero upper-left entry in $M_S$. Here the input consists of parallel rays at different heights, so the condition is $A_S=0$. The $B=0$ condition of Chapter 11 applies to the matrix from a finite object plane. You can also start with a ray at unit height and define $a=1-\Phi_1v$, $b=-\Phi_1-\Phi_2a$, and $k=a-bv$. The ray reaches the compensator at height $k+bc$, and its image-plane height is

$$
h_S=k+Sb-\Phi_3(S-c)(k+bc).                            \tag{16.1c}
$$

This is quadratic in $c$ and reduces to a linear equation when $b=0$. Automatic mode traces the ray and solves for a zero of $h_S$, keeping the analytical roots of Eq. (16.1c) as an independent comparison. The allowed range is $90\le c\le190$ mm. For example, at $v=50$ mm, $c=150$ mm and the effective focal length is 100 mm. At $v=20$ mm, the solution is $c\approx137.555$ mm and the effective focal length is about 41.482 mm. At $v=70$ mm, there is no in-focus solution within the allowed travel. The panel stops automatic compensation and displays the manual position and resulting defocus.

Enable “Auto compensation” and compare variator positions of 20, 50, and 60 mm. The focal length changes while the sensor stays fixed. Click “Auto compensation” again to turn it off, move the variator, and observe the ray intersection leave the sensor plane. Restore compensation and check whether the rays converge at the sensor again. At 70 mm the solution is outside the allowed travel, which continued playback cannot change.

<div data-mb-component="zoom">

![Interactive demonstration of the compensator position and fixed image plane in a three-group zoom](figures/experiments/zoom/fallback.svg)

*Interactive demonstration. With the variator at 20, 50, and 60 mm, Eq. (16.1c) determines the compensator positions and the image plane stays at 200 mm. The colored lines locate thin groups. The model does not specify element diameters or shapes.*

</div>

A constant-aperture zoom keeps the nominal f-number fixed, so its entrance pupil diameter must grow roughly in proportion to focal length. If actual transmission falls at the long end, the T-stop can still change. To assess video exposure consistency, check T-stops and adjustment increments as well as the f-number.

### Lens Group Motion During Focus and Zoom

The three-dimensional model uses the same ray solution and shows the direction of group travel with two parallel rails. During focusing, the front group and sensor stay fixed, and the two internal groups move separately. During zooming, the negative group changes the total power and the rear group adjusts convergence at the same time.

On the “Floating focus” tab, compare rear-group-only motion and coordinated two-group motion at 1 m. Identify which groups move in the barrel and check the focus and angular-scale readings. On the “Zoom compensation” tab, lock G3, drag G2, and restore compensation. The two tabs illustrate different changes, to object distance and focal length, respectively.

<div data-mb-component="lens-motion">

![Interactive demonstration of three-dimensional group motion during floating focus and zoom compensation, with a fixed image plane and paraxial ground truth](figures/experiments/lens-motion/fallback.svg)

*Interactive demonstration. The three equivalent groups retain powers of +10, −20, and +20 D, with the sensor fixed at 200 mm. The 3D view and meridional section below share the group coordinates, and radial dimensions are magnified 16 times. The rings and power signs locate the equivalent planes. Rotate the view and switch between floating focus and zoom compensation. Individual ray traces and analytical comparisons are still available.*

</div>

In “Floating focus,” keep the object at 1 m while comparing rear-group-only motion with coordinated two-group motion. In “Zoom compensation,” lock the rear group and then restore compensation. Check whether the rays converge at the fixed sensor. The playback computes one position at a time. Actual travel time and motor control require separate inputs.

## 16.4 Depth of Field and the Acceptable Blur Criterion

Take a positive thin lens in air with $f>0,N>0$. Measure the focus distance $s_0>f$ from the lens plane, and place the sensor at $v_0=fs_0/(s_0-f)$. A second object at distance $s$ has ideal image distance $v=fs/(s-f)$. The cone with diameter $D=f/N$ gives a circle of confusion at the sensor with approximate diameter

$$
c(s)=D\left|1-\frac{v_0}{v}\right|.                       \tag{16.2}
$$

Start with the object at 1 m, focus at 2 m, and aperture at f/4. The sensor cuts the cone in a nonzero circle of confusion. Stop down on its own and watch that cross section shrink. Then select “Focus on object” to bring the circle to zero. Changing the permissible diameter afterward changes the acceptance criterion. “Reset parameters” restores the initial settings and “Reset view” restores only the viewing direction.

<div data-mb-component="focus">

![Figure 16.3. Circles of confusion on either side of the focus plane](figures/numbered/16_depth_of_field.svg)

*Figure 16.3. The depth-of-field boundaries follow from the chosen permissible circle of confusion. Blur changes continuously across them. With a fixed positive lens, more distant objects focus closer to the lens and nearer objects focus farther away. Colored vertical lines mark the cone diameters on the same sensor plane. The cones omit aberration, diffraction, and mechanical vignetting.*

</div>

**Derivation 16.2.** The cone tapers linearly from the lens aperture diameter $D$ to zero at $z=v$. At distance $v_0$ from the lens, similar triangles give cross-section diameter $D|v-v_0|/v$, which is Eq. (16.2).

For a permissible circle of confusion diameter $c_0>0$, set the blur circle of an object at infinity to the limit $c(\infty)=c_0$. Substituting $v=f$ and $v_0=fs_0/(s_0-f)$ into Eq. (16.2) gives $c(\infty)=f^2/[N(s_0-f)]$. The hyperfocal distance is therefore

$$
H=\frac{f^2}{Nc_0}+f.                                    \tag{16.3}
$$

Substituting the image distance for a general object distance $s>f$ into Eq. (16.2) gives

$$
c(s)=\frac{f^2|s-s_0|}{Ns(s_0-f)}.                       \tag{16.2a}
$$

For the near limit, $s<s_0$. Solving $c(s)=c_0$ gives $s=s_0/[1+Nc_0(s_0-f)/f^2]$. For the far limit, replace the plus sign by a minus sign. Using $H-f=f^2/(Nc_0)$ gives

$$
s_N=\frac{(H-f)s_0}{H+s_0-2f},
\qquad
s_F=\frac{(H-f)s_0}{H-s_0}.                              \tag{16.4}
$$

The formula for the far limit applies when $s_0<H$. When $s_0\ge H$, infinity is already within the permissible blur and is taken as the far limit. The near-limit formula also requires the resulting object distance to be greater than $f$. If the chosen blur tolerance would take the solution outside the real-object, real-image region, use Eq. (16.2a) directly over its applicable interval. The usual photographic condition $c_0\ll f/N$ satisfies this requirement.

Some approximate formulas drop $+f$ from the hyperfocal distance and use $f^2/(Nc_0)$ as $H$. If you use that convention, use it consistently throughout the calculation. Equation (16.3) uses a different $H$. As a direct check, set $s_0=H$. The far limit should be infinity and the near limit exactly $H/2$.

**Example 16.3 (Numerical Effect of the Depth-of-Field Criterion).** Take $f=35$ mm, $N=4$, and $c_0=0.020$ mm. This gives

$$
H=\frac{35^2}{4\times0.020}+35
=15\,347.5\ \mathrm{mm}.
$$

At a focus distance of $s_0=5$ m, Eq. (16.4) gives $s_N\approx3.78$ m and $s_F\approx7.40$ m. Tightening the output criterion to $c_0=0.010$ mm approximately doubles the hyperfocal distance and narrows the depth of field considerably. The lens and focus setting are the same. The allowable blur has changed.

Start with “35 mm example.” Use “Probe near limit” and “Probe far limit” to verify that the circle of confusion exactly reaches the permissible value. Tighten only the diameter tolerance to 10 μm and see the boundaries move toward the focus plane. Finally, compare hyperfocal and infinity focus. They have different near limits.

<div data-mb-component="dof">

![Interactive demonstration of the circle-of-confusion threshold and the near and far depth-of-field limits](figures/experiments/dof/fallback.svg)

*Interactive demonstration. For 35 mm, f/4, and focus at 5 m, the circle of confusion changes continuously with object distance. With a 20 µm tolerance, the near and far limits are about 3.776 m and 7.399 m. Tightening the criterion to 10 µm narrows the accepted interval while leaving the rays fixed.*

</div>

The two-dimensional demonstration traces rays from opposite sides of the aperture and bisects on their separation at the image plane to find the near limit, far limit, and hyperfocal distance. It then compares these values with the formulas. At infinity focus, the incident rays are parallel and the sensor is at $f$, so the near limit is $f^2/(Nc_0)=H-f$. At hyperfocal focus, the near limit is $H/2$. Calling both ranges “half the hyperfocal distance to infinity” would confuse two different sensor positions. The three-dimensional cone above also lets you adjust the permissible diameter and gives an independent reading from tracing edge rays.

The appropriate circle of confusion depends on output size, viewing distance, eyesight, demosaicing, and sharpening. It is a choice tied to the viewing or measurement conditions. Pixel-level inspection at high resolution requires a stricter $c_0$. Within the depth of field, the blur stays below the chosen threshold and still varies with distance from the focus plane.

## 16.5 Optical and In-Body Stabilization

A small camera rotation $\theta$ displaces a point image at infinity by

$$
\Delta x\approx f\theta.                                 \tag{16.5}
$$

With the initial angular shake held fixed, compare compensation off, lens group only, sensor only, and half correction from each. Look at the residual-displacement curve and current image-plane position. Then select “Both at full correction” to see overcompensation. Compare the latency presets after enabling compensation. Alignment at one instant is only one point on the residual trajectory.

<div data-mb-component="stabilization">

![Figure 16.4. Angular shake, image displacement, and stabilization](figures/numbered/16_stabilization.svg)

*Figure 16.4. Incident light from the same direction misses the sensor center when compensation is off. In the middle, shifting the equivalent positive thin group brings the point image back to center. On the right, the optical path stays fixed and the sensor moves to follow the image. Lateral displacements are exaggerated. The translating thin group illustrates the principle, and the correction gain of a real stabilization group depends on its prescription. The figure shows one instant. Exposure blur also depends on the full residual path and the control loop.*

</div>

**Example 16.4 (Converting Angular Shake to Pixel Displacement).** At $f=100$ mm, a small rotation of $0.02^\circ=3.49\times10^{-4}$ rad produces an instantaneous image shift of about

$$
\Delta x=100\times3.49\times10^{-4}
=0.0349\ \mathrm{mm}=34.9\ \mu\mathrm m.
$$

For $4\ \mu\mathrm m$ pixels, this is 8.7 pixels. Keeping the instantaneous displacement below one pixel requires residual angular error smaller than $p/f=4.0\times10^{-5}$ rad, about $0.00229^\circ$. Actual blur depends on the angular trajectory throughout the exposure, including its time dependence as well as its peak.

At longer focal lengths, a given angular shake produces greater image-plane displacement. Lens stabilization moves a compensating group to change the outgoing ray angle. In-body stabilization translates or rotates the sensor to follow the image. Coordinated systems can divide correction by frequency and axis.

Lens-group displacement generally produces a different amount of image displacement. In a paraxial thin-group model, translate a group of optical power $\Phi$ transversely by $\delta$. The refracted ray angle and resulting image shift are

$$
\theta_\mathrm{out}=\theta_\mathrm{in}-\Phi(y-\delta),
\qquad \Delta x=B_s\Phi\delta,                         \tag{16.5a}
$$

$B_s$ is the upper-right entry of the transfer matrix from the output of that group to the image plane. The demonstration uses the telephoto scale from this chapter, with front group $+10$ D, rear group $-10$ D, 50 mm separation, and the image plane 100 mm behind the rear group. This gives $f=200$ mm and $B_s\Phi=-1$. Let $\theta$ be the change in incident direction in camera coordinates and $y_s$ the transverse shift of the sensor's reference center. The residual image shift relative to the sensor is

$$
e=200\theta-\delta-y_s,                                \tag{16.5b}
$$

Here lengths are in mm and angles in rad. Positive rear-group displacement produces negative image displacement in this prescription. The gain and sign must be recalculated for a different stabilization group. An incident direction change of $0.5$ mrad produces $0.1$ mm of image shift, or 25 pixels at a pitch of $4\ \mu$m. Ideally, it can be canceled by a lens-group shift of $0.1$ mm, a sensor shift of $0.1$ mm, or half the correction from each. Full correction by both mechanisms applies the correction twice.

Use the time trajectory $\theta(t)=\theta_a\sin\omega t$, with a common latency $\tau$ for both mechanisms and correction fractions $g_o,g_i$. In this fixed prescription, let $g=g_o+g_i$. The mean residual displacement over one full cycle is zero, with analytical root mean square

$$
e_\mathrm{RMS}=\frac{f|\theta_a|}{\sqrt2}
\sqrt{1+g^2-2g\cos(\omega\tau)}.                        \tag{16.5c}
$$

The demonstration uses 10 Hz motion and one full cycle, a 100 ms exposure. It computes the RMS from 512 traced midpoint samples and compares with Eq. (16.5c). The current instant, the whole trajectory, and the RMS are shown separately. RMS summarizes the displacement. The time integral below determines the full motion blur. The ideal latency model omits startup behavior, frequency allocation, noise, and actuator travel of a real controller, which are needed to estimate stabilization in stops.

A time average makes the exposure effect explicit. For a stationary scene subject only to translational image displacement $\boldsymbol x(t)$, the normalized motion OTF is

$$
H_\mathrm{motion}(\boldsymbol\nu)
=\frac1{T_e}\int_0^{T_e}
e^{-2\pi i\boldsymbol\nu\cdot\boldsymbol x(t)}\,dt.        \tag{16.6}
$$

This is the Fourier transform of the point image averaged over all translations along the trajectory during the exposure. For constant-speed motion in one dimension with total displacement $b$, integration gives magnitude $|\sin(\pi\nu b)/(\pi\nu b)|$. A fixed offset translates the image and changes OTF phase while preserving the MTF. Motion during the exposure causes blur. Stabilization must control the full residual trajectory, whose effect cannot be inferred from an instantaneous displacement alone.

### Comparing Motion Blur for Trajectories with the Same RMS

RMS displacement retains second-moment information. Equation (16.6) uses the time spent at every position over the exposure. Take two horizontal trajectories with the same mean-subtracted RMS $\sigma$. One sweeps through $[-\sqrt3\sigma,+\sqrt3\sigma]$ at constant speed. The other spends half the exposure at each of $\pm\sigma$, in the limit of zero transition time. Integration over the individual intervals gives

$$
H_\mathrm{uniform}(\nu)=\operatorname{sinc}(2\pi\sqrt3\sigma\nu),
\qquad H_\mathrm{two}(\nu)=\cos(2\pi\sigma\nu).        \tag{16.6a}
$$

The two curves have different zeros. At $\sigma=2$ px and $\nu=0.125$ cycles/pixel, for example, the two-position trajectory has zero OTF, while the uniform sweep still gives about 0.150. Equal RMS therefore allows different amounts of texture transfer.

Compare the two “Same RMS” presets. Both have RMS 2 px and differ only in how exposure time is distributed over positions. Examine the motion kernel, grating, and OTF zeros. Then increase only the mean position offset and distinguish OTF phase from MTF magnitude. During playback the image accumulates over the elapsed exposure, while the frequency curves always refer to the full exposure.

<div data-mb-component="motion-transfer">

![Interactive demonstration of within-exposure trajectories, motion PSFs, image integration, and complex OTF](figures/experiments/motion-transfer/fallback.svg)

*Interactive demonstration. The exposure duration is normalized to 1, and horizontal displacement is in px. The same continuous periodic pattern is integrated in time. Independent integrations check the uniform, two-position, and sinusoidal trajectories. The point-image histogram is for display only.*

</div>

Play a trajectory to see how the image accumulates, then switch between presets with the same RMS. A fixed offset changes the OTF phase and image position while preserving the magnitude. A sinusoidal trajectory spends longer near the endpoints and produces a different PSF from the constant-speed box kernel. Playback adds light only as exposure progresses. After completion, the weights of each motion kernel sum to one. The frequency curves represent the full exposure throughout so you can compare them while paused.

Stabilization addresses camera motion. Subject motion still blurs, and translation-induced parallax, rolling shutter, and shutter shock can be only partially corrected. At close focus, both camera translation and angular shake matter, so the infinity model of Eq. (16.5) is insufficient. A rating of several stops describes a statistical improvement in usable shutter speed at a stated success rate and under specific test conditions. An individual frame can differ.

### Digital Stabilization Between Frames

Electronic stabilization estimates motion from a gyroscope, image registration, or a combination of both, then remaps each frame into more stable output coordinates. Two-dimensional transforms can describe translation and rotation. Rolling shutter sometimes requires a row-dependent warp, and larger parallax requires a more local model. These methods need room at the frame edges or a smaller common angle of view.

Between-frame repositioning and within-exposure stabilization act at different stages. If the sensor has already integrated a point image along a trajectory, translating the completed frame moves the time-averaged image without removing the motion blur. This follows from the motion OTF above. Optical and sensor stabilization can change the residual trajectory during exposure, while digital warps typically act on recorded frames. Short exposures, faster readout, and more accurate motion estimation can work together to reduce blur and deformation from different causes.

### Digital Focus Breathing Compensation and a Fixed Angle of View

Optical focus breathing changes the image-height scale of a fixed distant scene with focus. Digital compensation uses lens calibration or metadata to scale and crop each frame so the output stays close to a common angle of view. The correction acts on recorded samples after optical capture. If refocusing also changes pupil position, parallax, local distortion, or defocus shape, a single scale factor cannot restore the original appearance at every depth. [Sony's breathing compensation guide](https://helpguide.sony.net/ilc/2630/v1/en/contents/breathing.html) describes electronic cropping, and its [postproduction compensation guide](https://helpguide.sony.net/di-app/cpv3/v1/en/contents/0403_lens_breathing.html) specifies calibration metadata, crop limits, and conditions for combining it with stabilization.

Model both corrections on a calculable planar scene. Measure all coordinates in pixel pitches, with the center of the original frame at the origin. Let $a_t>0$ be the true scale, $d_t$ the horizontal displacement, and $(X,Y)$ the reference scene coordinates. The native positions satisfy

$$
x=a_tX+d_t,\qquad y=a_tY.                               \tag{16.5d}
$$

The output coordinates $(u,v)$ should always show scene coordinates $X=u/K,Y=v/K$. A fixed $K>0$ sets the common crop. Given a positive scale estimate $\widehat a_t>0$ and displacement estimate $\widehat d_t$, the compensator samples the original frame at

$$
x_\mathrm{sample}=\frac{\widehat a_t}{K}u+\widehat d_t,
\qquad y_\mathrm{sample}=\frac{\widehat a_t}{K}v.          \tag{16.5e}
$$

Substitution into Eq. (16.5d) verifies that accurate estimates, no motion during the exposure, and continuous sampling give fixed output scene coordinates. Real discrete pixels introduce interpolation error. If bilinear samples are taken only inside the convex hull of the $W\times H$ original pixel centers, a complete output frame requires

$$
\frac{\widehat a_t}{K}\le1,\qquad
|\widehat d_t|\le\frac{W-1}{2}\left(1-\frac{\widehat a_t}{K}\right). \tag{16.5f}
$$

Substitute the left and right output endpoints into Eq. (16.5e) to obtain this condition. With no vertical translation in this model, only the first inequality applies vertically. Translation and focus breathing draw on the same crop margin. Test them together to determine whether the full output frame is supported.

Play “Translation only · exact estimate” and then “Breathing · fixed output angle of view” to see position and scale compensation separately. Return to translation only and select “Exposure smear after compensation,” adding only within-exposure blur. Check whether the grating can be recovered. Finally, inspect the missing regions when the crop margin is insufficient.

<div data-mb-component="digital-framing">

![Interactive ground-truth comparison of digital translation and scale correction for breathing, valid image area, and exposure smear](figures/experiments/digital-framing/fallback.svg)

*Interactive demonstration. The same known 160 × 100 pixel multifrequency texture begins with true displacement of 6 px, scale 1.10, and target scale K = 1.20. Samples are taken at pixel centers without pixel-aperture integration. The original frame, bilinearly compensated image, and ground truth for the fixed output angle of view appear side by side. Purple cells indicate unsupported image area. Errors are computed only in the valid region.*

</div>

Play the translation-only and breathing presets to see whether the compensated pattern stays steady. Then add a 10 px constant-speed image shift during the exposure. Even with an exact displacement estimate, a 0.10 cycles/pixel grating on the sensor falls at a zero of the box-integral response. Frame repositioning cannot recover it. Finally, select “Insufficient crop margin” or introduce estimation error and compare the missing regions with the residual misalignment. The blur-free ground truth serves only as a reference for evaluation. The compensator reads the original discrete frame.

## 16.6 Telecentricity, Chief-Ray Angle, and the Sensor

An image-space telecentric system has its exit pupil at infinity. Chief rays are nearly normal to the image plane, and magnification is insensitive to small displacements of that plane.

Object-space telecentricity requires the entrance pupil at infinity so that object-side chief rays are parallel to the optical axis. In a thin-group example, a stop in the back focal plane of the front group gives object-space telecentricity. A stop in the front focal plane of the rear group gives image-space telecentricity. Coincident focal planes can meet both conditions. To determine telecentricity, examine the stop and both optical groups, including their effect on off-axis chief rays.

The demonstration uses $f_1=50$ mm and $f_2=75$ mm with the front group at zero, the rear group at $g$, and the intervening stop at $z_a$. Imaging the stop through the front and rear groups separately with the thin-lens equation gives the axial coordinates of the entrance and exit pupils.

$$
\begin{aligned}
z_\mathrm{EP}&=\frac{f_1z_a}{f_1-z_a},\\
z_\mathrm{XP}&=g+\frac{f_2(g-z_a)}{g-z_a-f_2}.
\end{aligned}                                         \tag{16.7}
$$

When a denominator is zero, the corresponding pupil lies at infinity. An object point is at distance $s>0$ to the left of the front group and height $y_o$. Requiring the chief ray to pass through the stop center gives

$$
\theta_o=-\frac{(1-z_a/f_1)y_o}{s+z_a(1-s/f_1)}.        \tag{16.8}
$$

For a stop at $z_a=f_1$, the object-side chief-ray angle is zero. Let $\theta_m$ be the chief-ray inclination between the front and rear groups. Since it passes through the stop center, its height at the rear group is $(g-z_a)\theta_m$ and its emerging angle is

$$
\theta_i=\left(1-\frac{g-z_a}{f_2}\right)\theta_m.       \tag{16.9}
$$

Thus $g-z_a=f_2$ gives image-space telecentricity. To satisfy both conditions, use $g=f_1+f_2=125$ mm and $z_a=50$ mm. At an object distance $s=f_1$ and a rear-group-to-image-plane distance $f_2$, the in-focus magnification is $-f_2/f_1=-1.5$. Increasing the group spacing to 145 mm with the stop at 50 mm or 70 mm gives examples of object-side-only and image-side-only telecentricity, respectively.

Begin with both sides telecentric and select only “Move object plane 10 mm farther.” Check chief-ray angles, bundle center height, and marginal-ray span. Reset both planes and move only the image plane. When comparing “Object-side telecentric only” and “Image-side telecentric only,” identify the side with parallel chief rays using an off-axis object point.

<div data-mb-component="telecentric">

![Interactive demonstration of chief and marginal rays in a doubly telecentric relay](figures/experiments/telecentric/fallback.svg)

*Interactive demonstration. The blue ray passes through the stop center and gold rays pass through its edge at radius 0.5 mm. In the doubly telecentric preset, the chief ray is parallel to the optical axis in both object and image space. Axial defocus still changes the marginal-ray span at the image plane.*

</div>

Move the object and image planes independently and read the bundle-center height ratio, object- and image-side chief-ray angles, and marginal-ray span. The center height represents geometric scale, while the span shows convergence or divergence. A stationary center after displacement can still accompany defocus. The model uses the object-plane-to-stop matrix to select the chief ray and then traces it through each surface. Equations (16.8)–(16.9) provide an independent geometric check. When the object point is on axis, the chief ray also follows the axis in an ordinary system. Classify the system by the stop and focal plane locations.

Most photographic lenses depart from exact telecentricity, but digital sensors benefit from limiting chief-ray angle near the edges. Oblique incidence can reduce the response of the color filters, microlenses, and silicon or increase crosstalk. The short back-focus space available in mirrorless systems expands the options for wide-angle lens design and can call for offset microlenses or sensor-specific correction.

Mount diameter and flange distance are two constraints among several. A wide mount and a short flange distance can accommodate a larger rear group or more nearly normal edge rays. Achievable aperture and MTF also depend on the front element, entrance pupil, mechanical obstructions, and the rest of the lens design.

## 16.7 Reading a Lens Cross Section

Follow the light path to identify the role of each group.

1. Locate the stop and estimate how the optics before it form the entrance pupil.
2. Identify the main positive and negative groups and determine whether the layout is retrofocus, telephoto, or nearly symmetric.
3. Check which groups move for zooming, focusing, and stabilization.
4. Examine rear-group size and edge chief-ray angle along with the mount.
5. Identify the high-ray-height locations where the design uses aspheres, low-dispersion materials, and diffractive elements.
6. Check these inferences against MTF, distortion, vignetting, focus breathing, and close-focus data.

The cross section provides structural clues. Calculations require the curvature, material, position, and clear aperture of each surface. Measurements of an actual sample can then show the effects of manufacturing and alignment errors.

## Exercises

<div data-mb-exercise="ex-16-1">

**Exercise 16.1.** Two thin lenses have focal lengths of $100$ mm and $-200$ mm and are separated by 20 mm. Use Eq. (16.1) to find the combined optical power and equivalent focal length.

</div>

<div data-mb-exercise="ex-16-2">

**Exercise 16.2.** For a 50 mm $f/8$ lens and a permissible circle of confusion of 0.03 mm, calculate the hyperfocal distance. Find the near and far depth-of-field limits when focused at 10 m.

</div>

<div data-mb-exercise="ex-16-3">

**Exercise 16.3.** A 200 mm lens experiences $0.01^\circ$ of angular shake. Use Eq. (16.5) to calculate the image displacement and express it in $4\ \mu$m pixels.

</div>

<div data-mb-exercise="ex-16-4">

**Exercise 16.4.** A cemented interface in the original Tessar table has refractive indices 1.52110 and 1.61132 on its two sides and radius +25.2 mm. Find its paraxial optical power. What happens to the sign if you swap the materials at fixed curvature? Count the air–glass interfaces and cemented interfaces separately for the Tessar, Double Gauss, and Sonnar in Fig. 16.2.

</div>

<div data-mb-exercise="ex-16-5">

**Exercise 16.5.** A constant-speed trajectory and a trajectory that spends half the exposure at each endpoint both have mean-subtracted RMS of 2 px. Calculate their signed OTFs at 0.125 cycles/pixel. Then add a +3 px offset to both. How do the MTF and OTF change?

</div>
