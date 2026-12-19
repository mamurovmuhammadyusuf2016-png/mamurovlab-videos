# Cut characters out of the Flow character sheets (plain light background) -> img/cut_*.png with alpha
import numpy as np
from PIL import Image
from scipy import ndimage as nd
def cut(src, box, out, thr=26):
    im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
    H, W, _ = im.shape
    # background per row from the outer columns (sheets have a soft vertical gradient)
    edge = np.concatenate([im[:, :40], im[:, -40:]], 1)
    bg = np.median(edge, 1)[:, None, :]
    d = np.sqrt(((im - bg) ** 2).sum(2))
    m = d > thr
    m = nd.binary_opening(m, iterations=2)
    lab, n = nd.label(m)
    x0, y0, x1, y1 = box
    keep = np.zeros_like(m)
    sizes = nd.sum(m, lab, range(1, n + 1))
    for i, s in enumerate(sizes, 1):
        if s < 4000: continue
        ys, xs = np.nonzero(lab == i)
        cx, cy = xs.mean(), ys.mean()
        if x0 <= cx <= x1 and y0 <= cy <= y1: keep |= lab == i
    keep = nd.binary_fill_holes(nd.binary_closing(keep, iterations=3))
    keep = nd.binary_erosion(keep, iterations=1)
    a = nd.gaussian_filter(keep.astype(np.float32), 1.2)
    ys, xs = np.nonzero(keep)
    bx0, bx1 = max(0, xs.min() - 8), min(W, xs.max() + 8); by0, by1 = max(0, ys.min() - 8), min(H, ys.max() + 8)
    rgba = np.dstack([im, a * 255]).astype(np.uint8)[by0:by1, bx0:bx1]
    Image.fromarray(rgba, 'RGBA').save(out)
    print(out, rgba.shape)
S = 1449 / 1125
b = lambda x0, y0, x1, y1: [v * S for v in (x0, y0, x1, y1)]
cut('img/c1_sheet.jpg', b(20, 700, 370, 2000), 'img/cut_c1a.png')
cut('img/c1_sheet.jpg', b(375, 700, 750, 2000), 'img/cut_c1b.png')
cut('img/c1_sheet.jpg', b(760, 700, 1110, 2000), 'img/cut_c1c.png')
cut('img/c2_sheet.jpg', b(0, 0, 1125, 2000), 'img/cut_c2.png')
cut('img/c3_sheet.jpg', b(0, 0, 1125, 2000), 'img/cut_c3.png', thr=22)
