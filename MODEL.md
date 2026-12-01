# MODEL.md: mass-spring-damper

## Equation
m·x'' + c·x' + k·x = F

## Parameters (SI units)
| Symbol | Value | Unit |
|---|---|---|
| m | 1.0 | kg |
| c | 0.8 | N·s/m |
| k | 4.0 | N/m |
| F | 1.0 | N (step at t = 0) |

Initial conditions: x(0) = 0, x'(0) = 0. Simulate 0 to 20 s.

## Expected values (by hand)
| Quantity | Formula | Value |
|---|---|---|
| Natural frequency ωn | √(k/m) | 2.0 rad/s |
| Damping ratio ζ | c / (2√(km)) | 0.2 |
| Steady state x_ss | F / k | 0.25 m |
| Overshoot | 100·e^(−ζπ/√(1−ζ²)) | 52.7 % (of x_ss) |
| Peak time | π / (ωn√(1−ζ²)) | 1.603 s |
| Settling time | last time outside a **2 %** band around x_ss | 9.80 s |
| Damping for 10 % overshoot | ζ = −ln(OS)/√(π²+ln²(OS)), c = 2ζ√(km) | 2.365 N·s/m |

## Rules
- Expected values in tests come from this file, never from the simulation.
- Numerical results must not change when the time step is halved.
