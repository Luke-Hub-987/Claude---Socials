"""Person matte for a term reel (mediapipe selfie_multiclass, run with python3.13). python3.13 mask.py <work dir>
Reads base.mp4, writes mask.mp4 (gray, same size and frame count): background confidence -> soft matte, eased in time."""
import os, sys, subprocess, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
W = sys.argv[1]; os.chdir(W)
model = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'seg.tflite')
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=model), output_confidence_masks=True, running_mode=vision.RunningMode.VIDEO))
cap = cv2.VideoCapture('base.mp4'); w, h = int(cap.get(3)), int(cap.get(4))
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', f'{w}x{h}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', 'mask.mp4'], stdin=subprocess.PIPE)
prev = None; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    r = seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)), int(i * 1000 / 30))
    fg = 1 - r.confidence_masks[0].numpy_view()
    fg = cv2.resize(fg, (w, h)) if fg.shape != (h, w) else fg
    fg = np.clip((fg - 0.35) / 0.35, 0, 1)
    prev = fg if prev is None else 0.55 * fg + 0.45 * prev
    m = cv2.GaussianBlur(prev, (0, 0), 1.6)
    ff.stdin.write((m * 255).astype(np.uint8).tobytes()); i += 1
ff.stdin.close(); ff.wait(); print('mask frames', i)
os._exit(0)
