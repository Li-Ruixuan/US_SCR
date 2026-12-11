# SCR anchors: v2map-3XX on train_3XX_run-313+run-314+run-315+run-316+run-317_kabsch

One frame every 30 usable rows; Kabsch RANSAC on the measured depth (20 mm, cells < 2000 mm, >= 30 inliers, seed 0 + row); camera position / rotation error against Polaris.

| sweep | frames | solved | error mm (median / p90) | error deg (median / p90) | inliers | ms |
|---|---|---|---|---|---|---|
| run-313 | 29 | 100 % | 31.4 / 32.0 | 1.50 / 1.58 | 2835 | 74 |
| run-314 | 29 | 100 % | 32.4 / 33.6 | 1.50 / 1.70 | 2355 | 69 |
| run-315 | 29 | 100 % | 31.7 / 33.3 | 1.53 / 1.72 | 2627 | 75 |
| run-316 | 30 | 100 % | 31.6 / 32.7 | 1.51 / 1.58 | 2548 | 73 |
| run-317 | 23 | 100 % | 31.6 / 33.6 | 1.53 / 1.71 | 2691 | 75 |
| **all (pooled)** | 140 | 100 % | 31.6 / 33.1 | 1.51 / 1.67 | 2662 | 74 |
| **mean of sweep medians** | | | 31.7 | | | |
