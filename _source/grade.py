"""Cinematic grade used across the site: slightly lower saturation, gentle S-curve, cool shadows, warm highlights, soft vignette."""
import numpy as np, cv2, sys
def grade(src, dst, maxside=1600, q=80):
    im = cv2.imread(src); h, w = im.shape[:2]; s = maxside / max(h, w)
    if s < 1: im = cv2.resize(im, (int(w*s), int(h*s)), interpolation=cv2.INTER_AREA)
    elif s > 1.05: im = cv2.resize(im, (int(w*s), int(h*s)), interpolation=cv2.INTER_LANCZOS4)
    x = im.astype(np.float32) / 255
    g = cv2.cvtColor(x, cv2.COLOR_BGR2GRAY)[..., None]
    x = g + (x - g) * 0.80                                  # desaturate
    x = np.clip((x - 0.5) * 1.08 + 0.5, 0, 1)                # contrast
    x = x * 0.93 + 0.02                                      # lift blacks, pull highlights
    lum = cv2.cvtColor(np.clip(x,0,1), cv2.COLOR_BGR2GRAY)[..., None]
    sh, hi = (1 - lum) ** 2, lum ** 2
    x += sh * np.array([0.035, 0.012, -0.01]) + hi * np.array([-0.025, 0.0, 0.03])  # BGR: cool shadows, warm highlights
    H, W = x.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W/2) / (W/2))**2 + ((yy - H/2) / (H/2))**2)
    x *= (1 - 0.22 * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None]  # vignette
    out = (np.clip(x, 0, 1) * 255).astype(np.uint8)
    cv2.imwrite(dst, out, [cv2.IMWRITE_WEBP_QUALITY, q])
if __name__ == "__main__":
    grade(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 1600)
