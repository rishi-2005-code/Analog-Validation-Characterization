# Analog validation and characterization — AI-assisted educational study

Run `python characterize.py` with Python 3 and NumPy. The script generates 1,020 LDO DC model operating points, a 4,096-sample ideal ADC waveform, summary metrics and assertion checks. All data are simulated; neither a vendor SPICE model nor lab instrumentation or real silicon was used. Model coefficients are illustrative, not manufacturer specifications. The ideal quantizer SINAD includes quantization error only; it is not a real ADC performance claim. The LDO model does not simulate transient response, noise, PSRR, process or temperature effects.

Study references (methods and concepts, not copied implementations):
- Analog Devices, How to Successfully Apply Low-Dropout Regulators: https://www.analog.com/en/resources/analog-dialogue/articles/applying-low-dropout-regulators.html
- Analog Devices, AN-835: Understanding High Speed ADC Testing and Evaluation: https://www.analog.com/en/resources/app-notes/an-835.html

Before including this as personal project work, review the equations and implementation, rerun the script, and extend it independently. Next steps: compare against a specific datasheet and vendor model; build a low-voltage bench setup with an actual regulator, programmable supply, DMM, electronic load and oscilloscope; automate measurements using PyVISA/SCPI; document measured and simulated data separately.
