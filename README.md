# NCMTR — Numerical Computational Methods for Trajectory and Robotics

This course covers the mathematical and computational foundations of motion planning and robotics. Topics range from curve theory and interpolation to kinematics and smooth trajectory generation. Each assignment implements a core algorithm used in trajectory design and robotic arm control.

---

## Contents

| Assignment | Topic | Files |
|---|---|---|
| HW1 | Arc Length of Polynomial Curves | `HW1.ipynb` |
| HW2 | Cubic Spline Interpolation | `HW2.ipynb` |
| HW3 | Bézier Curves | `HW3.py` |
| HW5 | SCARA Forward Kinematics (DH) | `HW5.ipynb` |
| HW6 | Double S-Curve Trajectory Planning | `HW6.ipynb`, `HW6/` |

---

## Homework Summaries

### HW1 — Arc Length of Polynomial Space Curves

Computes the arc length of parametric curves in ℝ³ defined by polynomial coefficients.

- **Input:** 3×n coefficient matrix (rows = x, y, z; columns = polynomial coefficients)
- **Method:** Numerical integration via `scipy.integrate.quad`
- **Formula:** L = ∫₀¹ √((dx/du)² + (dy/du)² + (dz/du)²) du
- Supports polynomial degrees 1–5

### HW2 — Cubic Spline Interpolation

Fits smooth cubic splines through a set of 2D waypoints for path planning.

- **Input:** Table of [u, px, py] values (17 waypoints, u ∈ [0, 16])
- **Method:** `scipy.interpolate.CubicSpline`
- **Output:** Coefficient matrices (c0–c3) for x and y segments, with visualization

### HW3 — Bézier Curves

Evaluates cubic Bézier curves from four control points using Bernstein basis functions.

- **Input:** Control points P0, P1, P2, P3 and parameter u ∈ [0, 1]
- **Formula:** Q(u) = (1-u)³P0 + 3(1-u)²uP1 + 3(1-u)u²P2 + u³P3

### HW5 — SCARA Robot Forward Kinematics

Computes the end-effector pose of a SCARA robot using Denavit-Hartenberg (DH) transformations.

- **Input:** Link lengths L1, L2, L3; joint angles θ1, θ2; prismatic displacement d3
- **Output:** 4×4 homogeneous transformation matrix T0₃
- **Method:** Sequential DH matrix multiplication

### HW6 — Double S-Curve Trajectory Planning

Generates smooth, jerk-limited motion profiles using the seven-segment double S-curve method.

- **Input:** Displacement, vMax, aMax, jMax, sampling frequency
- **Output:** Time-synchronized position, velocity, acceleration, and jerk arrays
- **Phases:** 7 segments (acceleration ramp-up, constant acceleration, ramp-down → constant velocity → symmetric deceleration)
- Reference: *Trajectory Planning for Automatic Machines and Robots* (Biagiotti & Melchiorri, 2008) — Section 3.4
- Sample output: `HW6/double_s_trajectory.csv` (1000+ timesteps)

---

## Dependencies

```
numpy
scipy
matplotlib
pandas
```

Install with:

```bash
pip install numpy scipy matplotlib pandas
```

---

## Topics Covered

- Polynomial curve evaluation and differentiation
- Numerical integration for arc length
- Cubic spline fitting and coefficient extraction
- Bernstein polynomial basis and Bézier curves
- Denavit-Hartenberg parameter convention
- Jerk-limited trajectory planning (minimum-jerk, 7-segment profiles)
