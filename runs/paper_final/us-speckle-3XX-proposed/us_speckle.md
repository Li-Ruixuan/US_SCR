# U3: out-of-plane motion from per-patch speckle decorrelation (train_3XX)

1466 pairs, patches 12 mm, curve from /data2/u0137815/rgbd-us/data/train_2XX. Out-of-plane error at the 5 US-image points (mm), over pairs. True motion in the header. 'fused': the system unless US differs by more than tau (mean over the points), then US.

| k (rows) | method | pairs | median | mean | p90 | p99 |
|---|---|---|---|---|---|---|
| **1** (true 0.4 mm) | | | | | | |
| | US, Polaris sign (upper bound) | 496 | 0.18 | 0.24 | 0.46 | 1.09 |
| | system | 496 | 0.07 | 0.14 | 0.24 | 0.85 |
| | US, system sign | 496 | 0.19 | 0.27 | 0.51 | 1.10 |
| | fused, tau 1 mm | 496 | 0.07 | 0.13 | 0.25 | 1.10 |
| | fused, tau 2 mm | 496 | 0.07 | 0.13 | 0.24 | 0.85 |
| | fused, tau 3 mm | 496 | 0.07 | 0.13 | 0.24 | 0.85 |
| **4** (true 1.5 mm) | | | | | | |
| | US, Polaris sign (upper bound) | 491 | 0.79 | 1.01 | 2.08 | 4.34 |
| | system | 491 | 0.25 | 0.40 | 0.77 | 2.39 |
| | US, system sign | 491 | 0.81 | 1.06 | 2.19 | 4.35 |
| | fused, tau 1 mm | 491 | 0.38 | 0.87 | 2.17 | 4.35 |
| | fused, tau 2 mm | 491 | 0.26 | 0.58 | 1.47 | 4.60 |
| | fused, tau 3 mm | 491 | 0.25 | 0.46 | 0.90 | 4.80 |
| **8** (true 2.9 mm) | | | | | | |
| | US, Polaris sign (upper bound) | 479 | 1.85 | 2.26 | 4.44 | 8.30 |
| | system | 479 | 0.39 | 0.57 | 1.35 | 3.10 |
| | US, system sign | 479 | 1.90 | 2.30 | 4.47 | 8.30 |
| | fused, tau 1 mm | 479 | 1.90 | 2.24 | 4.47 | 8.30 |
| | fused, tau 2 mm | 479 | 1.38 | 1.97 | 4.50 | 8.30 |
| | fused, tau 3 mm | 479 | 0.50 | 1.58 | 4.36 | 8.30 |
