"""Blue-hour night grade: cool deep shadows, controlled reds, lifted blue light, strong vignette."""
import numpy as np, cv2, sys
src, dst = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
H, W = im.shape[:2]
# portrait 3:4 crop centred on the truck and trailer
wide = len(sys.argv) > 3 and sys.argv[3] == 'wide'
if not wide:
    cw = int(H * 3 / 4); cx = int(W * 0.47); x0 = max(0, min(W - cw, cx - cw // 2))
    im = im[:, x0:x0 + cw]
x = im.astype(np.float32) / 255
b, g, r = cv2.split(x)
lum = 0.3 * r + 0.59 * g + 0.11 * b
# tame the red tail-light wash, keep highlights
r = r * 0.7 + lum * 0.14
g = g * 0.9 + lum * 0.05
b = b * 1.0 + lum * 0.18
x = cv2.merge([b, g, r])
sh = (1 - lum)[..., None] ** 2.2
x += sh * np.array([0.10, 0.045, 0.0])      # navy shadows (BGR)
x = np.clip((x - 0.5) * 1.12 + 0.5, 0, 1)   # contrast
x = x * 0.92
# soft blue glow around bright areas
bright = np.clip((cv2.cvtColor(np.clip(x, 0, 1), cv2.COLOR_BGR2GRAY) - 0.55) * 2.2, 0, 1)
small = cv2.resize(bright, None, fx=.25, fy=.25); small = cv2.GaussianBlur(small, (0, 0), 14)
glow = cv2.resize(small, (x.shape[1], x.shape[0]))[..., None]
x += glow * np.array([0.30, 0.16, 0.04])
h2, w2 = x.shape[:2]; yy, xx = np.mgrid[0:h2, 0:w2]
d = np.sqrt(((xx - w2/2) / (w2/2))**2 + ((yy - h2*0.55) / (h2/2))**2)
x *= (1 - 0.5 * np.clip(d - 0.35, 0, 1) ** 1.3)[..., None]
out = (np.clip(x, 0, 1) * 255).astype(np.uint8)
if not wide and out.shape[0] > 1600: out = cv2.resize(out, (1200, 1600), interpolation=cv2.INTER_AREA)
cv2.imwrite(dst, out, [cv2.IMWRITE_WEBP_QUALITY, 80])
