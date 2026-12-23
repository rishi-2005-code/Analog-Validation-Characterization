# ADC capture quality

Before calculating FFT-based SINAD or ENOB, record sample rate, input frequency, amplitude, ADC range and capture length. Inspect clipping, missing codes and sample gaps. Coherent sampling or a documented window is needed to limit spectral leakage; include window normalization in any power calculation.

Use a known synthetic sine as a positive control and repeat with clipping and noncoherent input. Record whether the analysis detects each condition. For physical captures also retain generator distortion and clock quality; they can limit measured SINAD independently of the ADC.

For a sine-wave test, ENOB = (SINAD_dB - 1.76)/6.02 under the usual full-scale convention. State amplitude corrections separately. Simulation results must not be labeled as measured silicon performance.
