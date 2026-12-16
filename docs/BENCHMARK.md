# Initial prototype benchmark

## Test case

Two editions of a concert recording with different editing timelines.

| Metric | Result |
|---|---:|
| Reference duration | 01:51:51.147 |
| Target duration | 01:56:40.955 |
| Matched song positions | 22/22 |
| Manually confirmed interview locations | 7 |
| Processing time | 37.13 seconds |
| Peak Python memory | 189 MiB |
| CPU limit | 1 core |

These measurements describe one successful prototype benchmark.
They are not a general accuracy or performance guarantee.

The benchmark used spectral features and FFT cross-correlation
implemented with NumPy and SciPy.
