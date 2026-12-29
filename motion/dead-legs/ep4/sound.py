"""Sound for EP4: cut on whole frames, then one fixed gain and a limiter. No compressor, no loudnorm: both lift the echo in the gaps (EP3)."""
import re, subprocess, numpy as np, soundfile as sf
SR = 48000; SPF = 2000


def lufs(x):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.astype('<f4').tobytes(), capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', p)[-1])


def cut(x, segs):
    o = []
    for a, b in segs:
        s = x[a * SPF:b * SPF].copy(); s = np.pad(s, (0, (b - a) * SPF - len(s))); k = min(576, len(s) // 2); r = np.linspace(0, 1, k); s[:k] *= r; s[-k:] *= r[::-1]; o.append(s)
    return np.concatenate(o)


def master(x, out, target=-15):
    g = target - lufs(x)
    for _ in range(3):
        y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', '-af', f'highpass=f=80,volume={g:.2f}dB,aresample=192000,alimiter=limit=0.76:level=false:attack=3:release=60,aresample=48000', '-f', 'f32le', '-'], input=x.astype('<f4').tobytes(), capture_output=True, check=True).stdout, '<f4')
        l = lufs(y)
        if abs(target - l) < .2: break
        g += target - l
    y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]; sf.write(out, y, SR, subtype='PCM_16'); print(out.split('/')[-1], f'{l:.1f} LUFS, peak {20 * np.log10(abs(y).max()):.1f} dB, {len(y) / SR:.1f}s', flush=True)
