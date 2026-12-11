# SCR anchors: v2map-4XXA on test_4XXA_kabsch

One frame every 30 usable rows; Kabsch RANSAC on the measured depth (20 mm, cells < 2000 mm, >= 30 inliers, seed 0 + row); camera position / rotation error against Polaris.

| sweep | frames | solved | error mm (median / p90) | error deg (median / p90) | inliers | ms |
|---|---|---|---|---|---|---|
| run-401 | 58 | 100 % | 28.3 / 31.7 | 1.92 / 2.15 | 1990 | 61 |
| run-402 | 37 | 100 % | 27.4 / 29.4 | 1.94 / 2.04 | 2033 | 68 |
| run-403 | 59 | 100 % | 28.0 / 30.2 | 2.07 / 2.16 | 1889 | 60 |
| run-404 | 39 | 100 % | 27.3 / 29.9 | 2.09 / 2.38 | 1686 | 63 |
| run-405 | 38 | 100 % | 27.3 / 29.9 | 1.99 / 2.24 | 1534 | 69 |
| run-406 | 39 | 100 % | 29.8 / 31.3 | 1.67 / 1.88 | 1875 | 53 |
| run-407 | 39 | 100 % | 27.6 / 30.5 | 1.87 / 2.03 | 1891 | 57 |
| run-408 | 39 | 100 % | 29.8 / 33.8 | 1.92 / 2.36 | 1642 | 53 |
| **all (pooled)** | 348 | 100 % | 28.2 / 31.1 | 1.95 / 2.16 | 1856 | 60 |
| **mean of sweep medians** | | | 28.2 | | | |
