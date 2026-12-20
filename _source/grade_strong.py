"""Stronger cinematic grade for full-screen heroes: darker, teal shadows, warm highlights, heavy vignette."""
import numpy as np, cv2, sys
im = cv2.imread(sys.argv[1]); h, w = im.shape[:2]; s = 2400 / max(h, w)
if s > 1.05: im = cv2.resize(im, (int(w*s), int(h*s)), interpolation=cv2.INTER_LANCZOS4)
x = im.astype(np.float32) / 255
g = cv2.cvtColor(x, cv2.COLOR_BGR2GRAY)[..., None]
x = g + (x - g) * 0.72
x = np.clip((x - 0.5) * 1.2 + 0.5, 0, 1) * 0.84
lum = cv2.cvtColor(np.clip(x, 0, 1), cv2.COLOR_BGR2GRAY)[..., None]
x += ((1 - lum) ** 2) * np.array([0.07, 0.035, -0.02]) + (lum ** 2) * np.array([-0.05, 0.0, 0.06])
H, W = x.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
sky = np.clip(1 - yy / (H * 0.45), 0, 1)[..., None]          # darken the top for a dusk feel
x *= 1 - 0.28 * sky
d = np.sqrt(((xx - W/2) / (W/2))**2 + ((yy - H/2) / (H/2))**2)
x *= (1 - 0.38 * np.clip(d - 0.4, 0, 1) ** 1.3)[..., None]
cv2.imwrite(sys.argv[2], (np.clip(x, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 80])
