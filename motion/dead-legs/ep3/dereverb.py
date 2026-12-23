"""Take the room echo off a voice recording. python dereverb.py <in.wav> <out.wav> <model.ckpt> <model.yaml>
Needs audio-separator (for the roformer code) and anvuew/dereverb_room or dereverb_mel_band_roformer (mono) from Hugging Face. Keeps the length and the timing, so lip sync holds."""
import sys, inspect, numpy as np, torch, yaml, soundfile as sf, warnings; warnings.filterwarnings('ignore')
src, out, ck, yml = sys.argv[1:5]
class L(yaml.SafeLoader): pass
L.add_constructor('tag:yaml.org,2002:python/tuple', lambda l, n: tuple(l.construct_sequence(n)))
c = yaml.load(open(yml), L); m = c['model']; m['flash_attn'] = True; CH = 2 if m['stereo'] else 1
if 'num_bands' in m: from audio_separator.separator.uvr_lib_v5.roformer.mel_band_roformer import MelBandRoformer as M
else: from audio_separator.separator.uvr_lib_v5.roformer.bs_roformer import BSRoformer as M
ok = inspect.signature(M.__init__).parameters; print('unused', [k for k in m if k not in ok])
net = M(**{k: v for k, v in m.items() if k in ok}).eval(); s = torch.load(ck, map_location='cpu', weights_only=True); s = s.get('state_dict', s); print(net.load_state_dict(s, strict=False))
x, sr = sf.read(src, dtype='float32'); assert sr == 44100 and x.ndim == 1; n = len(x); C = 44100 * 6; H = C * 3 // 4
p = np.pad(x, (H, 2 * C)); y = np.zeros_like(p); w = np.zeros_like(p); win = np.hanning(C + 2)[1:-1].astype('f4')
with torch.inference_mode(), torch.autocast("cpu", dtype=torch.bfloat16):
    for i in range(0, len(p) - C + 1, H):
        o = net(torch.from_numpy(p[i:i + C])[None, None].repeat(1, CH, 1)).float().numpy().reshape(CH, -1).mean(0)[:C]; y[i:i + len(o)] += o * win[:len(o)]; w[i:i + len(o)] += win[:len(o)]
y = (y / np.maximum(w, 1e-4))[H:H + n]; sf.write(out, y, sr, subtype='FLOAT')
r = x - y; print(out, 'room removed: %.1f dB below the voice' % (10 * np.log10((y ** 2).mean() / (r ** 2).mean())))
