# ADC capture quality

Before calculating FFT-based SINAD or ENOB, record sample rate, input frequency, amplitude, ADC range and capture length. Inspect clipping, missing codes and sample gaps. Coherent sampling or a documented window is needed to limit spectral leakage; include window normalization in any power calculation.

Use a known synthetic sine as a positive control and repeat with clipping and noncoherent input. Record whether the analysis detects each condition. For physical captures also retain generator distortion and clock quality; they can limit measured SINAD independently of the ADC.

For a sine-wave test, ENOB = (SINAD_dB - 1.76)/6.02 under the usual full-scale convention. State amplitude corrections separately. Simulation results must not be labeled as measured silicon performance.

## Check the simulated export

Run `python analog_validation_study/characterize.py` from the repository root.
The simulation specifies 37 cycles in 4096 samples. The following uses
normalized rates, with no claim about the sampling clock of a device.

```python
import numpy as np
from analog_validation_study.adc_capture import capture_quality

codes = np.loadtxt("analog_validation_study/adc_samples.csv",
                   delimiter=",", skiprows=1, usecols=1).astype(int)
print(capture_quality(codes, 12, sample_rate=4096, frequency=37))
```

Count rail hits as prompts to inspect possible clipping. A short sine record
can leave codes unobserved even when the converter has no missing codes.
Pass original acquisition counters as `sample_indices` to count dropped samples.
Without counters, the gap count is unknown and coherence assumes uniform
sampling. With a detected gap, cycle count and coherence are both unknown.
The coherence check allows an absolute error of 1e-9 cycles around a positive
integer below the Nyquist bin.
