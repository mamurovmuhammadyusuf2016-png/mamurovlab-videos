# img/N.png -> build/layers/N_bg.jpg (персонаж закрашен inpaint) + N_fg.png (персонаж с альфой), 1080x1920
import cv2, numpy as np, os, sys
from rembg import remove, new_session
here = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(here, 'build', 'layers')
ses = new_session('birefnet-general-lite'); ses2 = new_session('isnet-general-use')
def fill(m):
    c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); o = np.zeros_like(m); cv2.drawContours(o, [x for x in c if cv2.contourArea(x) > 30000], -1, 255, -1); return o
for n in sys.argv[1:]:
    im = cv2.imread(os.path.join(here, 'img', f'{n}.png'))
    im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)
    k = np.array([[0, -.5, 0], [-.5, 3, -.5], [0, -.5, 0]]); im = cv2.addWeighted(im, .7, cv2.filter2D(im, -1, k), .3, 0)
    src = cv2.cvtColor(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGBA)
    up = lambda m: cv2.resize(m, (1080, 1920), interpolation=cv2.INTER_LINEAR)
    mb = (up(remove(src, session=ses)[:, :, 3]) > 128).astype(np.uint8) * 255; mb = fill(mb)
    mi = (up(remove(src, session=ses2)[:, :, 3]) > 160).astype(np.uint8) * 255
    reg = cv2.dilate(mb, np.ones((51, 51), np.uint8)); ys, xs = np.nonzero(mb)
    if len(ys): reg[max(0, ys.max() - 80):min(1920, ys.max() + 150), max(0, xs.min() - 20):xs.max() + 20] = 255
    a = fill(cv2.bitwise_or(mb, cv2.bitwise_and(mi, reg)))
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); a = cv2.GaussianBlur(a, (3, 3), 0)
    fg = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA); fg[:, :, 3] = a
    cv2.imwrite(os.path.join(O, f'{n}_fg.png'), fg)
    m = cv2.dilate((a > 20).astype(np.uint8) * 255, np.ones((41, 41), np.uint8))
    bg = cv2.inpaint(cv2.resize(im, (540, 960)), cv2.resize(m, (540, 960)), 9, cv2.INPAINT_TELEA)
    bg = cv2.resize(bg, (1080, 1920), interpolation=cv2.INTER_CUBIC)
    bg = np.where(cv2.merge([m] * 3) > 0, bg, im)
    cv2.imwrite(os.path.join(O, f'{n}_bg.jpg'), bg, [cv2.IMWRITE_JPEG_QUALITY, 93])
    cv2.imwrite(os.path.join(O, f'{n}_full.jpg'), im, [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(n, int((a > 128).mean() * 100), '% fg', flush=True)
