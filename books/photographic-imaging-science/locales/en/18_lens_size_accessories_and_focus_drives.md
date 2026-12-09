# Chapter 18. Lens Size, Close-Up Accessories, and Focus Drives

A 400 mm f/4 lens needs a different entrance pupil size from a 400 mm f/8 lens. An empty extension tube on a 50 mm lens changes its object and image conjugates. USM, STM, and VCM drives move lens groups with different mechanisms. Clear apertures, close-focus range, and focusing motion are all limited by physical space and travel. The principal planes, pupils, and focal lengths of Chapter 11 and the group motion models of Chapter 16 let us calculate these optical and mechanical constraints.

## 18.1 Focal Length, F-Number, and Physical Aperture

Take a positive-focal-length imaging lens in air, with $f>0,N>0$. Its nominal f-number at infinity is set by focal length and entrance pupil diameter. Let $D_a$ be the diameter of the physical aperture stop and $M_\mathrm{EP}>0$ the magnitude of the lateral magnification with which the front optics image it into object space. Then

$$
D_\mathrm{EP}=\frac fN,
\qquad D_a=\frac{D_\mathrm{EP}}{M_\mathrm{EP}}.            \tag{18.1}
$$

A 50 mm f/2 lens, for example, has a 25 mm entrance pupil. If the front group magnifies the stop by 1.5, the physical opening only needs to be about 16.67 mm. At a magnification of 0.8, it needs to be 31.25 mm. The two layouts have the same entrance pupil diameter. The opening seen through the lens, the stop measured after disassembly, and the filter thread each describe a different dimension.

A 400 mm f/4 needs a 100 mm entrance pupil, a 400 mm f/2.8 needs about 142.86 mm, and an 800 mm f/4 needs 200 mm. Elements, barrel, and hood also have to accommodate off-axis ray bundles, mounting rims, and mechanical structures. These dimensions are additional to the entrance pupil requirement from $f/N$, which alone does not give the outside diameter of the finished lens.

### Off-Axis Field and Clear Aperture Allowance

Start with a simple front space. The front opening is a distance $\ell\ge0$ from the entrance pupil reference plane, with only air and no refracting surfaces between them. The entrance pupil diameter is $D_\mathrm{EP}$. Incident directions span $-\alpha$ to $+\alpha$ with $0\le\alpha<\pi/2$. The center of the bundle shifts transversely by $\ell\tan\alpha$ at the opening, so the diameter of a circular front opening must satisfy

$$
D_\mathrm{clear}\ge D_\mathrm{EP}+2\ell\tan\alpha.       \tag{18.2}
$$

**Derivation.** The outermost marginal ray reaches the front opening at height $D_\mathrm{EP}/2+\ell\tan\alpha$. Its counterpart from the opposite direction reaches the negative of that height. The difference gives Eq. (18.2). This traces the empty space in front of the optics. A real front group refracts the rays and changes the position and shape of the pupil. Check each aperture plane as in the clipping experiment of Chapter 11.

![Figure 18.1. Entrance pupil, physical stop, and clear space in front of the lens](figures/numbered/18_pupil_clearance.svg)

*Figure 18.1. A 400 mm f/4 has a 100 mm entrance pupil. With 40 mm of empty front space and an 8° half-field angle, the edge bundle requires a front opening of about 111.24 mm. A front-group pupil magnification of 1.5 gives a physical stop of about 66.67 mm. The circles on the right compare diameters only. A prescription for the front group that images the stop would add further detail.*

Select “On axis · 400 mm f/4” and verify the 100 mm entrance pupil. Then select “Add an 8° field,” which increases only the field angle, and check the 111.24 mm front aperture requirement. Finally, return to the on-axis setting and separately compare f/2.8 and doubled focal length. Distinguish the entrance pupil set by f/N, the physical stop, and the front clearance required by the bundles.

<div data-mb-component="pupil-size">

![Interactive demonstration of focal length and f-number, physical stop, front clearance envelope, and blank mass](figures/experiments/pupil-size/fallback.svg)

*Interactive demonstration. Set the half-field angle to zero to check the 100 mm entrance pupil of a 400 mm f/4 lens, then add an 8° field. The analytical clearance envelope and six marginal rays are calculated separately. The physical stop diameter follows from the given pupil magnification.*

</div>

The image side also needs clear space. Consider a meridional section with no refracting surfaces between an opening and the image plane, separated by $z>0$. The image height for the field point is $h$. Describe the bundle by ray slopes. The chief-ray slope is $u_c$, and the slopes of the marginal rays are $u_c\pm u_a$ with $u_a>0$. Traced backward to the opening, the bundle has center height $h-zu_c$ and half-width $zu_a$. The required clear radius is

$$
R_\mathrm{rear}\ge |h-zu_c|+zu_a.                        \tag{18.2a}
$$

This slope model follows directly from the two marginal-ray heights. In a paraxial image-space telecentric example, $u_c=0$ and $u_a\approx1/(2N_\mathrm{eff})$. At image height 21.6 mm with 20 mm from opening to image plane and effective f/4, the required radius is about 24.1 mm. A shorter space in front of the image plane can reduce this requirement. If the chief-ray angle changes, also check how the sensor responds to oblique incidence. The wide mount and short flange distance discussed in Chapter 16 give the designer this kind of flexibility. The mount's outside diameter alone does not determine the lens's maximum aperture.

The rear path may include sensor cover glass, an infrared-cut layer, and a low-pass filter. The [plane-parallel plate model in Chapter 13](13_aberrations_and_field_behavior.md#138-cover-glass-in-a-converging-beam) shows that transparent layers in front of the image plane can preserve outgoing ray directions while shifting the focus and introducing spherical aberration that varies with cone angle. When designing a short back-focus space or adapting a lens, check rear-group and mount clear apertures as well as the layer stack for which the lens was designed. Refocusing can leave residual changes to the point image. Quantitative results require layer thickness and dispersion, chief-ray angle, and the actual lens prescription.

For the same format, increasing focal length narrows the field of view and increases the entrance pupil required at a given f-number. To explain differences in lens size, compare focal length, maximum aperture, format coverage, image-quality requirements, and permissible vignetting together. Filter diameter and barrel length alone omit these conditions.

## 18.2 Reducing Lens Weight Within Size Constraints

First estimate the scale of the material requirements. A solid cylindrical glass blank of density $\rho_g$, diameter $D_b$, and thickness $t_b$ has mass

$$
M_b=\rho_g\frac{\pi D_b^2t_b}{4}.                        \tag{18.3}
$$

Use the same length unit for all dimensions and compatible units for density. A blank 100 mm in diameter and 10 mm thick, with density 2.5 g/cm³, weighs about 196.35 g. Doubling diameter at fixed thickness quadruples the mass. Scaling all dimensions by the same factor makes volume and mass increase by its cube. To estimate total lens weight, also account for material removed in shaping the surfaces and for the other elements, barrel, and drives.

Modern lenses usually reduce weight in several ways at once.

| Method | Primary effect | Other factors to compare |
|---|---|---|
| Aspheres and a better distribution of power | Surface-shape flexibility can reduce the number of corrective elements or the curvature and thickness of certain elements | Clear apertures, surface fabrication, decentering tolerance, and full-field aberrations |
| Low dispersion, anomalous partial dispersion, or fluorite | Redistributes chromatic correction between positive and negative groups and can reduce glass volume | Refractive index, density, thermal properties, and the specific prescription. ED indicates a dispersion category, with density specified separately. |
| PF/DO diffractive elements | Opposite dispersion provides part of the chromatic correction and reduces the need for thick, heavy refractive elements in long-focus systems | Wavelength range, efficiency, stray diffraction orders, and behavior in backlight. See Chapter 15. |
| Internal focusing and smaller floating groups | Reduces the mass that must move quickly back and forth | Total static weight and moving mass, as well as guides and position feedback |
| Engineering polymers, light alloys, and composite structures | Reduces the mass of the barrel, supports, and some optical elements | Stiffness, thermal drift, moisture absorption, wear, and assembly stability |
| Digital correction of some distortion, vignetting, or focus breathing | Relaxes some optical design constraints | Cropping, edge sampling density, noise after brightening, and resampling losses |
| Smaller maximum aperture or smaller image format coverage | Directly reduces the light bundle or field to be accommodated | Compare exposure, depth of field, and output scale under the new requirements. |

The first five methods change design and manufacturing. The sixth reallocates tasks between optics and processing, and the last changes the initial requirements. For example, a 600 mm f/11 needs an entrance pupil of about 54.55 mm, while a 600 mm f/4 needs 150 mm, for an area ratio of about 7.56. Their size and weight differences reflect the aperture requirements as well as material choice. With focal length, format, f-number, and transmission fixed, the corresponding bundles must still pass, with room for element rims and mechanisms.

Axial shortening and material weight savings address different dimensions. A telephoto layout can put the image plane closer to the first group than the effective focal length while retaining the front light-collecting aperture requirement. A retrofocus layout provides a longer back focal distance and often has to accommodate larger off-axis bundles. A catadioptric system shortens the axis by folding the optical path, and its central obstruction changes the PSF and defocused spots. The point images in Chapters 12 and 13 provide a way to evaluate those effects.

## 18.3 How a Teleconverter Changes Focal Length and F-Number

A rear teleconverter sits between the primary lens and camera body and uses optics to enlarge the image formed by the primary lens. If the ideal conversion factor is $M\ge1$ and the primary lens focal length is $f$, the combined focal length is approximately $F=Mf$. With the primary lens entrance pupil diameter held fixed, the combined f-number and geometric exposure loss are

$$
F=Mf,
\qquad N_\mathrm{new}=MN,
\qquad \Delta_\mathrm{stop}=2\log_2M.                    \tag{18.4}
$$

A 2× converter turns a 100 mm f/4 into a 200 mm f/8. At the same shutter speed, exposure is one-quarter of the original, a loss of two stops. A factor of 1.4× has a geometric loss of about 0.97 stop, usually quoted as one stop. Absorption, reflection, and mechanical clipping can add further loss. See [Nikon's teleconverter guide](https://www.nikonusa.com/learn-and-explore/c/tips-and-techniques/using-teleconverters) for conversion factors and f-number changes. Check the compatibility information for the particular camera body, primary lens, and accessory.

### Negative Optical Power and the Shift of the Rear Focal Plane

Model the primary lens as a thin lens with focal length $f>0$. Parallel rays originally converge at $z=f$. Add a negative thin group a distance $\delta\in(0,f)$ before the original focal plane, at $d=f-\delta$. Choose the negative group's focal length and image distance as follows.

$$
f_c=-\frac{M\delta}{M-1},\qquad
q=M\delta,                                             \tag{18.5}
$$

Here $M>1$, and $q$ is the distance from the negative group to the new image plane. Interpret $M=1$ as zero optical power in the negative group.

**Derivation.** The combined optical power of the two thin groups is $1/F=1/f+1/f_c-d/(ff_c)=(1+\delta/f_c)/f$. Substituting $f_c$ gives $F=Mf$. An on-axis marginal ray reaches the second group at $\delta/f$ times its original height. After the negative group reduces the convergence angle, the ray travels another $M\delta$ to reach the optical axis. The back focal distance $-A/C$ from the total matrix gives an independent check.

![Figure 18.2. A negative teleconverter group changes the convergence angle and image-plane position](figures/numbered/18_teleconverter.svg)

*Figure 18.2. The primary thin lens is 100 mm. The negative group is at 80 mm and has focal length −40 mm. The remaining image-side travel changes from 20 mm to 40 mm, placing the new image plane at 120 mm. Blue shows actual propagation and dashed gray shows reference convergence without the negative group. The diagram uses a sample bundle from the aperture.*

A teleconverter enlarges the primary lens's existing aberrations and blur and adds aberrations of its own. Whether it records more detail on the same subject depends on the primary lens MTF, sensor sampling, exposure noise, and focus error. Compare with direct cropping at a common output size. The conversion factor alone does not quantify detail gain. Many teleconverters also have a projecting front group that requires clearance behind the primary lens.

## 18.4 Extension Tubes, Close-Up Lenses, and Reversing Adapters

### Changing the Focusable Object Distance by Extending the Image Distance

An empty extension tube adds distance between lens and sensor and contains no optical elements. Let an ideal thin lens of fixed focal length start at magnification magnitude $m_0\ge0$ and add extension $e\ge0$. For a real object and image, the new magnification magnitude $m>0$, image distance $b$, and object distance $s$ satisfy

$$
m=m_0+\frac ef,
\qquad b=f(1+m),
\qquad s=f\left(1+\frac1m\right).                        \tag{18.6}
$$

**Derivation.** Combine the thin-lens equation with $m=b/s$ to obtain $b=f(1+m)$. Adding $e$ increases $b$ by that amount, so $m$ increases by $e/f$. Substitution then gives $s$. When $m_0=e=0$, the object is at infinity. Interpret $1/m$ by its limit as the magnification goes to zero.

**Example 18.1 (A 50 mm Lens with a 25 mm Extension Tube).** Start at infinity focus, with $m_0=0$. The new magnification magnitude is $25/50=0.5$, the image distance is 75 mm, and the object distance is 150 mm. The sensor-to-object distance in the thin-lens model is 225 mm. A 36 mm-wide sensor covers about 72 mm on the object side. The 150 mm is measured from the thin-lens plane. Camera minimum focus distance is measured from a different reference.

For a symmetric model with the stop in the thin-lens plane and equal entrance and exit pupil diameters, the paraxial image-side cone f-number is

$$
N_\mathrm{eff}\approx\frac bD=N(1+m),
\qquad \text{exposure factor}=(1+m)^2.                     \tag{18.7}
$$

The result follows from the increased image distance at the same opening diameter. At the nominal f/4 of the example above, the effective f-number is about 6 and the exposure factor is 2.25, or about 1.17 stops. For a real thick system, use the exit pupil diameter and its distance to the image plane to calculate from the image-side cone angle. Internal focusing can also change focal length and pupil magnification. Whether the camera displays the effective aperture depends on the system.

### A Close-Up Lens Adds Optical Power

A front-mounted close-up lens is a positive-power accessory consisting of one or more elements. Its power is usually specified in diopters, D, or m⁻¹. With the primary lens focused at infinity, an ideal close-up lens turns light from an object about $1/P_c$ m away into a parallel bundle for the primary lens. A $+4$ D lens, for example, corresponds to about 0.25 m measured from the close-up lens. With a 50 mm primary lens, the paraxial magnification is about $0.050\times4=0.20$. A fuller calculation includes spacing between the lenses, the focus setting of the primary lens, chromatic aberration from the accessory, and edge image quality. A close-up lens changes optical power, while an empty extension tube changes image distance. Both allow closer focus through different mechanisms.

### Reversing a Lens for High-Magnification Conjugates

Ordinary photographic lenses are commonly optimized for a larger object space and a smaller image. A reversing ring points the original image side toward a small nearby object and the original object side toward the sensor. Mounting distance or bellows extension then sets the high-magnification conjugates. For an original finite, nonzero lateral magnification, optical reversibility implies that exchanging the two conjugate planes and reversing the lens gives the reciprocal magnitude of lateral magnification.

$$
|m_\mathrm{rev}|=\frac1{|m_\mathrm{original}|}.           \tag{18.8}
$$

**Derivation.** In reverse propagation, the original height mapping $y'=my$ becomes $y=y'/m$. The relationship requires exchanging the original object and image planes. Simply turning around the lens with the camera and object fixed does not perform that exchange. Reversing an ideal thin lens leaves its focal length and the conjugates at its original position unchanged. In an actual asymmetric lens, principal planes, pupils, and mounting references switch roles with orientation.

![Figure 18.3. Object and image conjugates with an extension tube or a reversed lens](figures/numbered/18_macro_conjugates.svg)

*Figure 18.3. The upper diagram shows the 150/75 mm conjugates of a 50 mm thin lens after 25 mm of extension. The lower diagram uses the same focal length with separate 300/60 mm reduction conjugates, then exchanges them to 60/300 mm for magnification. The two examples illustrate increased image distance and reversal of the optical path, respectively. A reversing ring alone does not specify the magnification in the lower diagram.*

Whether reversing improves aberrations depends on the original design conjugates and the new operating conditions. Actual magnification also depends on the principal plane's distance from the mount and the focus setting. Consider aperture control, electrical connections, clearance for the optical groups, and working distance for illumination. The [Nikon BR-2A/BR-5 manual](https://cdn-1.nikon-cdn.com/kdb/lensacc/BR2ABR5UM.pdf) also distinguishes lens orientation from the method of focusing.

On the extension tube tab, start with a 50 mm lens and 25 mm extension. Increase the extension to 50 mm to verify magnifications of 0.5× and 1× and check the object and image distances. Removing the tube returns the model to infinity focus. On the teleconverter tab, switch only between 1× and 2× and compare effective focal length, f-number, and the new image plane. On the reversing tab, exchange the original 0.2× conjugates to obtain 5× at the same 50 mm focal length. Turning the thin lens around does not multiply its focal length by five.

<div data-mb-component="optical-accessories">

![Interactive comparison of conjugates and light levels for teleconverters, extension tubes, and lens reversal](figures/experiments/optical-accessories/fallback.svg)

*Interactive demonstration. Each of the three tabs retains its own inputs. The extension tube starts with a 50 mm lens and 25 mm of extension. The teleconverter starts with a 100 mm primary lens and a 2× negative group. The reversal tab compares 300/60 mm and 60/300 mm conjugates. Ray-by-ray tracing checks the analytical relationships. Light levels follow the stated paraxial pupil model.*

</div>

## 18.5 Limits on Minimum Focus Distance

Minimum focus distance is usually measured from the sensor or film plane mark on the camera body to the object. Working distance is measured from the front of the lens to the object. Report them separately. A hood, accessories, or lens extension can change the space available for lighting. Nominal focal length alone cannot give the actual working distance.

For a fixed thin lens, the sum of object and image distances is

$$
L_\mathrm{object-sensor}
=f\left(2+m+\frac1m\right)\ge4f,\qquad m>0.             \tag{18.9}
$$

The inequality follows from $m+1/m-2=(m-1)^2/m\ge0$, with equality at 1:1. A 50 mm thin lens gives a sensor-to-object distance of 225 mm at both 0.5× and 2× magnification, and 200 mm at 1:1. Further extension brings the object toward the front focal point and moves the sensor farther from the lens. The total distance therefore stops decreasing.

In a real internal-focus system, principal plane spacing and effective focal length can change. The fixed-thin-lens lower bound of Eq. (18.9) does not apply in general. Minimum focus also depends on the following constraints.

- Group travel, possible collisions between groups, and space for guides
- Close-range spherical aberration, astigmatism, field curvature, and chromatic aberration, which floating groups can address with additional freedom of motion
- Image-plane cone angle, effective aperture, diffraction, and permissible defocus
- Reliable convergence of focus sensing, position feedback, and the controller at that distance
- Lighting, obstruction, and working space between the front of the lens and the object

Extra motor travel can move the focus closer without preserving close-up image quality. When reading macro specifications, look at maximum magnification, minimum focus distance, working distance, and effective aperture at that magnification together.

## 18.6 Focus Motors and Lens Group Displacement

The camera estimates the required focus change, then moves the group with an actuator and checks the result with position or image feedback. The motor supplies force and converts it into motion. The speed and accuracy of autofocus depend on the full system.

| Drive type | How it produces motion | Main factors to check |
|---|---|---|
| Body-driven screw and in-lens DC motor | A coupler, gears, or cam converts electromagnetic torque to axial motion | Backlash, friction, group mass, position sensing, and body compatibility |
| Stepper motor (STM type) | Electrical phases step the rotor through equilibrium positions. A leadscrew or gears then move the lens group. | Step size, microstepping, load, missed steps, backlash, and feedback |
| Ring ultrasonic motor | Ultrasonic vibration of a piezoelectric stator drives a rotor by contact friction, and the transmission converts rotation to displacement | Preload, friction pair, drive frequency, low-speed control, and mechanical design |
| Linear ultrasonic motor | Contact motion of a piezoelectric vibrator drives a slider directly | Travel, contact conditions, and control strategy. Linear output can be produced by ultrasonic contact as well as electromagnetic actuation. |
| Voice coil motor (VCM) | Coil current interacts with a magnetic field to exert a direct linear force on the lens group or slider | Force constant, moving mass, current and heating, guides, and position feedback |
| Multipole linear electromagnetic motor | Coils and magnetic poles distributed along the travel produce controllable thrust | Magnetic circuit, commutation, position sensing, and servo bandwidth. The name covers more than one coil and magnet arrangement. |

![Figure 18.4. Rotary transmission, direct voice coil drive, and ultrasonic friction drive](figures/numbered/18_focus_drives.svg)

*Figure 18.4. A leadscrew converts rotation to displacement. A voice coil develops force directly in a magnetic field. A traveling-wave ring ultrasonic motor drives a rotor using surface vibration and friction. The diagram shows the functions without scaling component dimensions. A brand name may cover several transmission and feedback designs.*

Canon's [drive technology guide](https://files.canon-europe.com/files/webcontent/rf-lens-world/features/technology/index.html?pop=pop05) distinguishes ring-type USM, linear Nano USM, lead-screw and gear STM, and VCM. Its [dual Nano USM floating-focus example](https://global.canon/en/technology/canon-tech/tech/rf/) shows separate drives for two groups. Interpret these names through the motion mechanism and feedback. A speed or noise ranking requires measurements of the specific lens.

### Commanded Step Size and Actual Focus Accuracy

Let $p_s$ be the ideal leadscrew lead (axial travel per revolution), $n_s$ the number of full steps per rotor revolution, and $n_\mu$ the number of microsteps per full step. A single commanded microstep corresponds to

$$
\Delta x_\mathrm{command}=\frac{p_s}{n_sn_\mu}.           \tag{18.10}
$$

With a lead of 0.5 mm, 200 steps per revolution, and 16 microsteps, the command increment is 0.15625 μm. This is the command resolution. Backlash, compliance, friction, and load affect actual travel. A mechanism with 8 μm of backlash can still have that backlash after the command increment is reduced to 0.15625 μm. Closed-loop position control and camera image feedback correct at different levels. Section 2.2.3 of TI's [stepper driver guide](https://www.ti.com/lit/an/sloa293a/sloa293a.pdf) also distinguishes microstepping level, stopping accuracy, and the incremental torque needed to overcome the load.

### Voice Coil Current, Force, and Displacement

For small travel and an approximately constant magnetic circuit, voice coil force is about $F=K_FI$. Let $m_g$ be the moving group mass, $c_g$ the linear damping coefficient, and $k_g$ the equivalent spring constant. The axial equation of motion is

$$
m_g\ddot x+c_g\dot x+k_gx=K_FI+F_\mathrm{ext}.           \tag{18.11}
$$

This is Newton's second law with linear damping and a linear spring approximation. With no restoring spring, $k_g=0$, and a given current does not specify a unique rest position. Position or image feedback determines when to accelerate, decelerate, and stop.

**Example 18.2 (Moving Mass and Initial Acceleration).** With a force constant of 0.5 N/A and current of 0.2 A, the initial force is 0.1 N. A 20 g group accelerates at 5 m/s² when initial resistance is negligible. Halving the mass doubles the initial acceleration. Holding this ideal initial acceleration for 10 ms gives displacement $\tfrac12\times5\times0.010^2=0.00025$ m, or 0.25 mm. The actual move also requires deceleration, suppression of vibration, and another focus measurement, so this calculation gives only part of the autofocus time.

Lens design therefore considers element mass, guidance, drive force, feedback, and optical sensitivity together. For a paraxial thin lens, $s=f+f^2/(b-f)$ gives $ds/db=-f^2/(b-f)^2$. A given axial position error corresponds to different object-distance changes at different focus settings. Theoretical step size alone explains neither macro focus accuracy nor tracking of distant subjects.

### Relating Rotation, Current, and Vibration to Displacement

When a leadscrew reverses, the commanded position can differ from the nut position. Consider an out-and-back cycle. The commanded revolutions $r_c$ increase from zero to a specified peak and then return to zero. At the start, the nut is already seated against the forward contact face. Let $N_c=n_sn_\mu$. After rounding the command to the nearest microstep, let $q$ be the nominal axial position and $q_\mathrm{max}>0$ its peak. For reversal backlash of $0\le b_h\le q_\mathrm{max}$, a rigid-clearance model is

$$
\begin{aligned}
q&=p_s\frac{\operatorname{round}(N_cr_c)}{N_c},\\
x&=\begin{cases}
q,&\text{forward stroke},\\
\min(q_\mathrm{max},q+b_h),&\text{return stroke}.
\end{cases}
\end{aligned}                                           \tag{18.12}
$$

When the return stroke begins, $q+b_h$ still exceeds the peak, so the nut stays at its previous position. Only after the nominal position retreats by $b_h$ does the nut seat against the opposite face and follow the command back. When the shaft returns to its initial angle, the nut still has an offset of $b_h$. Changing microstepping changes the resolution of $q$ while the mechanical clearance persists. The 3D demonstration marks this lost motion in red.

For a voice coil, motion follows directly by integrating the acceleration produced by the current. Take $I_0,K_F,m_g,T>0$ and let the group start from rest, neglecting drag, restoring elasticity, and the time for current to rise. Apply $+I_0$ for $T$, then $-I_0$ for $T$. Let $a=K_FI_0/m_g$ and use $\tau=t-T$ for the second interval. Then

$$
\begin{aligned}
x(t)&=\begin{cases}
\tfrac12at^2,&0\le t\le T,\\
a(\tfrac12T^2+T\tau-\tfrac12\tau^2),&T<t\le2T,
\end{cases}\\
v(t)&=\begin{cases}
at,&0\le t\le T,\\
a(T-\tau),&T<t\le2T.
\end{cases}
\end{aligned}                                           \tag{18.13}
$$

Integrate the constant acceleration over each interval and carry position and velocity continuously across the reversal. With mass in kg and time in s, $x,v,a$ are in m, m/s, and m/s², respectively. The 20 g group of Example 18.2 moves 0.25 mm during the first 10 ms. An equally long pulse of opposite current takes it another 0.25 mm before its velocity falls to zero. At current reversal the force reverses immediately, while the direction of motion has yet to change. Real position feedback must account for measurement error and actual resisting forces.

For a traveling-wave ultrasonic ring drive, distinguish the traveling waveform from the motion of material points. Let $R>0$ be the ring's mean radius, $h>0$ its thickness, $\phi$ the angular position, and let the positive tangential direction follow increasing $\phi$. For normal amplitude $A>0$, circumferential mode order $n\in\mathbb N_{>0}$, angular frequency $\omega>0$, and direction $\sigma=\pm1$, the prescribed traveling wave is

$$
\begin{aligned}
w(\phi,t)&=A\cos(n\phi-\sigma\omega t)\\
&=A[\cos(n\phi)\cos(\omega t)
+\sigma\sin(n\phi)\sin(\omega t)].
\end{aligned}                                           \tag{18.14}
$$

The second line expresses the traveling wave as two standing waves in quadrature in both space and time. A material point at fixed $\phi$ vibrates near its original position as the crests travel around the ring. Under small-slope bending kinematics with cross sections remaining approximately normal to the midsurface, the upper surface has tangential displacement

$$
\begin{aligned}
u&=-\frac{h}{2R}\frac{\partial w}{\partial\phi}
=\gamma A\sin(n\phi-\sigma\omega t),\\
\gamma&=\frac{hn}{2R},\qquad
\left(\frac{u}{\gamma A}\right)^2+\left(\frac{w}{A}\right)^2=1.
\end{aligned}                                           \tag{18.15}
$$

The quarter-cycle phase difference makes the material point trace a local ellipse. At the crest, the normal displacement is $A$ and the instantaneous tangential velocity of the material is $-\sigma\gamma A\omega$, opposite the crest's propagation direction. The rotor is pressed against the contact surface and friction transfers part of the tangential motion to it. For the piezoelectric layers, elastic ring, two-phase excitation, and contact problem, see §§1–2 of [the model and experiments of Bolborici et al.](https://www.math.utoronto.ca/mpugh/Prints/piezo_stator.pdf). Here the waveform is prescribed and the calculation is kinematic.

The demonstration uses $R=16$ mm, $h=2.4$ mm, $n=6$, and $A=2$ μm, giving $\gamma=0.45$. At drive frequency $f_d=40$ kHz, a cycle lasts just 25 μs. To make the motion visible, vibration and rotation are magnified by the labeled factors and playback slows the phase progression. The displayed rotor angle uses a no-slip reference in which the rotor continuously matches the tangential speed at the crest. Actual speed also depends on preload, contact distribution, slip, and load.

On the stepper tab, pause at “Reversal · nut not yet returning” to see the leadscrew move while the lens group stays temporarily fixed. Change the number of microsteps and compare the steps in the micrometer-scale plot below. On the voice coil tab, compare the instant just before the reversal at 10 ms with the end of braking at 20 ms. The reversed current slows a group that is still moving forward. On the ultrasonic tab, follow the red material point and blue wave crest and reverse the traveling wave to distinguish local vibration, wave propagation, and rotor motion.

<div data-mb-component="focus-drives">

![Interactive comparison of stepper leadscrew motion, voice coil braking, and ring ultrasonic drive](figures/experiments/focus-drives/fallback.svg)

*Interactive demonstration. The three tabs show leadscrew reversal, positive and negative voice coil current pulses, and a traveling wave around a ring. The mechanism animation, plots below, and readouts share the same inputs. Voice coil displacement is magnified four times, and ultrasonic surface displacement and reference rotation are magnified 500 times. Playback speed is independent of physical focus or ultrasonic timing.*

</div>

Pause the leadscrew just after reversal, while the nut is still at the peak position. When the voice coil current reverses, the lens group continues forward while slowing down. On the ultrasonic tab, the red point oscillates around its original position, the blue crest keeps traveling around the ring, and the contact ring turns in the opposite direction. Compare these positions and directions with the curves below to see how rotation, current, and vibration each produce displacement.

The plot of the full out-and-back cycle uses a millimeter scale. Curves for different numbers of microsteps can appear almost identical. The close-up below expands one full step to a micrometer scale to show the finer command steps, while reversal backlash keeps its original value. The ultrasonic tab plays the phase progression slowly. The shape at a given phase is independent of drive frequency. The corresponding physical wave speed is reported separately.

## 18.7 Estimating Displacement for Autofocus

Focus measurement supplies the actuator's position command. Phase-detection autofocus (PDAF) divides the pupil into two channels that receive different portions of the light bundle and compares the resulting images' relative displacement. The sign gives the direction of adjustment. Contrast autofocus captures images at different focus positions and searches for the peak of a sharpness metric. [Canon's Dual Pixel technology description](https://global.canon/en/news/2013/jul02e.html) presents a two-photodiode implementation and explains both measurement methods. A particular camera can also use subject recognition, prediction, and lens calibration.

Use a thin lens to see where split-pupil displacement comes from. Let the object distance be $u>f$, the ideal image distance $v_f=fu/(u-f)$, and the actual distance from the group to the sensor $v$. For the same object point, a paraxial ray through pupil height $h$ contributes defocus displacement $h(1-v/v_f)$ at the sensor. If the two uniform one-dimensional half-pupils occupy $[-b,0]$ and $[0,b]$, their bundle center heights differ by $b$. With pixel pitch $p$, the signed displacement is

$$
d=\frac bp\left(1-\frac v{v_f}\right).                \tag{18.16}
$$

The demonstration keeps object and sensor fixed, 605 mm apart, with focal length 50 mm. The lens group moves toward the image side by $g$ from the in-focus position, so $u=550+g$ and $v=55-g$, all in mm. Take $b=5$ mm and $p=0.004$ mm. At $g=0$, $d=0$ and the derivative is $d'(0)=22.5$ px/mm. Each half-pupil also applies a one-dimensional uniform blur to the texture. The panel directly integrates the two bundles. The local texture scale stays fixed so that displacement estimation can be evaluated independently.

Start with the multifrequency target and a lens group offset of +0.20 mm. Play until the sequence stops, then check estimated displacement, position commands, and final error relative to ground truth. Start from the opposite side to see the command direction reverse. Finally, select the uniform target and repeating grating and inspect the reason for rejecting each estimate. After changing the correction gain, use the complete position trajectory to compare convergence and oscillation. The image at step 0 shows the same initial condition, so it stays fixed.

<div data-mb-component="autofocus">

![Interactive demonstration of split-pupil phase-detection autofocus, closed-loop group motion, and an independent contrast scan](figures/experiments/autofocus/fallback.svg)

*Interactive demonstration. The initial group offset is +0.20 mm. The correlator reads only observations A and B. The thin-lens shift and focus are displayed separately. The 3D mechanism magnifies axial travel by 40, while plots and readouts use actual mm and px.*

</div>

Play the multifrequency texture preset. Use the observed correlation peak $\widehat d_k$ to update the command by $g_{k+1}=g_k-\gamma\widehat d_k/(22.5\ \mathrm{px/mm})$. Acquire a new image at every step. Stop if the correlation peak is too weak, a competing peak is too close in strength, or the search reaches a boundary. A uniform target provides no usable displacement information, and repeating lines can yield several equally good peaks. Actual PDAF also depends on pupil shape, texture orientation, obstruction, aperture, and aberrations. The one-dimensional strips illustrate the signed relation in this model.

The final position plot previews the full simulated trajectory. Changing the correction gain preserves the observations at step 0 and changes the subsequent position commands. The vertical marker indicates the current playback step. Excessive gain can cause alternating corrections visible in the trajectory. A smaller gain can take more steps to approach focus.

An independent scan below evaluates 33 group positions, using the variance of the combined A and B image as the sharpness metric. It compares the observed peak with the noise-free integration curve. The central best-focus result here applies to the specified multifrequency texture. With arbitrary patterns and noise, the same metric can have multiple peaks. The actuator first follows the position command, and image feedback then determines the next step. The moving mass, backlash, and vibration decay of §18.6 also affect group positioning error and settling time.

For a uniform noise-free target, variance is zero at every scanned position, so there is no best focus to report. The panel does not choose an endpoint from tied readings. Adding only observation noise may create a scan maximum, but its location contains no focus information from the target.

## Exercises

<div data-mb-exercise="ex-18-1">

**Exercise 18.1.** What is the entrance pupil diameter of a 400 mm f/4 lens? What is the physical stop diameter if the front-group pupil magnification is 1.5? With 40 mm of empty front space and an 8° half-field angle, find the lower bound on the front opening from Eq. (18.2). Treat it as the diameter of a cylindrical blank 10 mm thick with density 2.5 g/cm³. Estimate the mass and state what that estimate includes.

</div>

<div data-mb-exercise="ex-18-2">

**Exercise 18.2.** A 100 mm f/4 primary lens with a fixed entrance pupil is paired with an ideal 2× teleconverter. Find the combined focal length, f-number, and exposure loss. If the negative group is 20 mm in front of the original focus, find its focal length and the new image plane.

</div>

<div data-mb-exercise="ex-18-3">

**Exercise 18.3.** A fixed 50 mm symmetric thin lens initially focuses at infinity. Add 25, 50, and 100 mm of empty extension, in turn. For each case, find the magnification, object distance, image distance, sensor-to-object distance, and effective f-number for nominal f/4. With which setting is the sensor-to-object distance smallest?

</div>

<div data-mb-exercise="ex-18-4">

**Exercise 18.4.** A 50 mm thin lens initially has an object distance of 300 mm and image distance of 60 mm. After exchanging the conjugates and reversing the lens, how do the magnification and focal length change? Can simply turning around the ideal thin lens achieve 5× magnification if the lens, object, and sensor keep their original positions?

</div>

<div data-mb-exercise="ex-18-5">

**Exercise 18.5.** A leadscrew has a 0.5 mm lead, 200 full steps per revolution, and 16 microsteps per step. Find the commanded displacement per microstep. If the drive has 8 μm of backlash, does the command increment establish an absolute position accuracy of 0.15625 μm? For a voice coil with force constant 0.5 N/A and current 0.2 A, compare the initial accelerations of 20 g and 10 g lens groups and state what else determines their settling time and position.

</div>

<div data-mb-exercise="ex-18-6">

**Exercise 18.6.** In Eqs. (18.14)–(18.15), use $R=16$ mm, $h=2.4$ mm, $n=6$, $A=2$ μm, $f_d=40$ kHz, and $\sigma=+1$. Find the period, tangential displacement amplitude, tangential speed at the crest, and reference rotor speed for no slip at the crest. Does a material point return to its starting position after a period? Does this require the rotor to return to its starting angle? Explain the purpose of the 500× magnification in the 3D demonstration.

</div>

<div data-mb-exercise="ex-18-7">

**Exercise 18.7.** For the example based on Eq. (18.16), calculate split-pupil displacement at a lens group offset of +0.20 mm. If the observed estimate is +4.50 px and the correction gain is 0.8, what is the first position command? Why do a uniform target and a periodic grating require checking texture strength and competing correlation peaks, respectively, before accepting the largest peak?

</div>
