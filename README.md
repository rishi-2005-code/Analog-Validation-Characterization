# Analog Validation & Characterization

An AI-assisted educational portfolio of reproducible analog behavioral-model characterization studies, focused on validation engineering methods.

| Study | Coverage | Local simulation result |
| --- | --- | --- |
| [LDO and ADC](analog_validation_study/) | DC line/load sweep, ideal 12-bit ADC, FFT, SINAD, ENOB | 1,020 operating points; 4,096 ADC samples; 74.01 dB ideal-quantizer SINAD; 5 assertions |
| [Precision op-amp](opamp_characterization/) | Closed-loop gain, bandwidth, modeled offset drift, slew-limited step and settling | 27 modeled conditions; 135 assertions |

## Reproduce
Python 3.11+ recommended.
```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analog_validation_study/characterize.py
python opamp_characterization/characterize_opamp.py
```

The scripts produce CSV data and JSON summaries in their respective directories. Generated CSV files are not tracked; recreate them using the commands above. Reference summaries are included.

## Evidence boundaries
All results are simulated using simplified behavioral models with illustrative parameters. No physical ICs, laboratory instrumentation, manufacturer SPICE models, or actual silicon measurements were used. Assertions test model consistency, not compliance with a commercial datasheet. This is an educational project, not affiliated with Texas Instruments or Analog Devices. AI assistance was used in the initial implementation; independent review, extension and bench validation remain future work.

## Next steps
Compare with vendor SPICE models, then characterize real low-voltage evaluation hardware using a DMM, oscilloscope, signal generator, programmable supply and load. Add SCPI/PyVISA automation and retain physical measurements separately from simulation.
