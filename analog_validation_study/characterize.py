"""Educational behavioral models, not a commercial IC or measured silicon."""
from pathlib import Path
import csv, json
import numpy as np

OUT=Path(__file__).resolve().parent

def ldo(vin, current):
    # illustrative 3.3 V target, 1 mV/V line sensitivity, 0.05 ohm load slope,
    # and a simple current-dependent headroom limit; not a vendor model.
    return np.minimum(3.3 + .001*(vin-5)-.05*current, vin-(.1+.4*current))

def main():
    vins=np.linspace(3.0,5.5,51); loads=np.linspace(0.01,.2,20)
    rows=[(float(v),float(i),float(ldo(v,i))) for v in vins for i in loads]
    with (OUT/'ldo_dc_sweep.csv').open('w') as f:
        w=csv.writer(f); w.writerow(['vin_V','load_A','modeled_vout_V']); w.writerows(rows)
    # Coherent sine, ideal uniform quantizer, no additional noise or distortion.
    n=4096; bits=12; cycles=37; vref=3.3
    x=vref/2 + .49*vref*np.sin(2*np.pi*cycles*np.arange(n)/n)
    codes=np.clip(np.floor(x/vref*2**bits),0,2**bits-1).astype(int)
    y=(codes+.5)*vref/2**bits
    power=np.abs(np.fft.rfft(y-y.mean()))**2
    signal=power[cycles]; residual=power[1:].sum()-signal
    sinad=10*np.log10(signal/residual)
    np.savetxt(OUT/'adc_samples.csv',np.column_stack((x,codes,y)),delimiter=',',header='input_V,code,reconstructed_V',comments='')
    summary={'ldo_operating_points':len(rows),'modeled_line_regulation_mV_per_V':float((ldo(5.5,.1)-ldo(4,.1))/1.5*1000),'modeled_load_regulation_mV_per_A':float(abs(ldo(5,.2)-ldo(5,.01))/.19*1000),'adc_samples':n,'adc_bits':bits,'adc_lsb_mV':vref/2**bits*1000,'ideal_quantized_sine_sinad_dB':float(sinad),'ideal_quantized_sine_enob_bits':float((sinad-1.76)/6.02)}
    assert len(rows)==1020
    assert np.all(ldo(vins,.1)<=vins)
    assert np.all(np.diff(ldo(5,loads))<=1e-12)
    assert np.max(np.abs(x-y))<=vref/(2**bits*2)+1e-12
    assert 70<sinad<75
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2)+'\n'); print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
