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

## Additional analysis utilities

The `analog_validation_study` modules provide reusable calculations independent of the original sweep: `adc_transfer.code_density` estimates DNL for a uniform stimulus histogram; `adc_linearity.endpoint_linearity` reports endpoint-fit INL and DNL from increasing transition levels; `ldo_efficiency.efficiency` balances input/output power; `ldo_thermal.thermal_estimate` estimates steady-state junction temperature using a supplied thermal resistance.

```python
from analog_validation_study.ldo_efficiency import efficiency
from analog_validation_study.adc_linearity import endpoint_linearity
print(efficiency(5, 3.3, 0.1, 0.001))
print(endpoint_linearity([0.1, 0.2, 0.3, 0.4]))
```

These numeric examples are illustrative, not measured data. Code-density DNL assumes uniform sampling of all codes; the endpoint method does not estimate absolute gain or offset. Junction temperature depends strongly on board and mounting conditions. Run `python -m unittest discover -s tests -v` to check the utility contracts.

### Estimate a thermal load ceiling

For fixed input and output voltages, the model assigns power to the ground
current first. The remaining budget divided by the voltage drop gives load
current in amperes.

```python
from analog_validation_study.ldo_thermal import thermal_load_limit
print(thermal_load_limit(5, 3.3, 0.001, 30, 50, 90))  # about 0.703 A
```

This example assumes 30 °C ambient, 50 °C/W junction-to-ambient resistance
and a 90 °C junction target. The result covers steady-state dissipation only.
Current ratings, dropout and transient behaviour require separate checks.
