"""Troca a placa vermelha (basquete) das imagens 02/03/04/06 pela placa de outro esporte (varN).
Uso: python swap.py <dir_zip> <saida>"""
import sys, os, cv2, numpy as np
from scipy import ndimage

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)

def sign_mask(img, hue_ranges, smin=90, vmin=60):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    m = np.zeros(h.shape, bool)
    for a, b in hue_ranges:
        m |= (h >= a) & (h <= b)
    m &= (s >= smin) & (v >= vmin)
    lab, n = ndimage.label(m)
    if n == 0:
        return None
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    big = lab == k
    # placa + hastes podem ser componentes separados: juntar componentes grandes próximos
    keep = big.copy()
    ys, xs = np.where(big)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    for j in range(1, n + 1):
        if j == k or sizes[j - 1] < 0.004 * sizes[k - 1]:
            continue
        yy, xx = np.where(lab == j)
        if xx.min() >= x0 - 5 and xx.max() <= x1 + 5 and yy.min() >= y0 - 5:
            keep |= lab == j
    keep = ndimage.binary_closing(keep, iterations=4)
    keep = ndimage.binary_fill_holes(keep)
    return keep

RED = [(0, 8), (170, 179)]
GREEN = [(45, 90)]
BLUE = [(95, 125)]
var = {'var1': GREEN, 'var3': BLUE, 'var5': BLUE}  # futebol, beach tennis, natação

for vname, hr in var.items():
    vimg = cv2.imread(f'{src}/{vname}.jpg')
    vm = sign_mask(vimg, hr)
    ys, xs = np.where(vm)
    vb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    vcrop = vimg[vb[1]:vb[3], vb[0]:vb[2]]
    vmc = vm[vb[1]:vb[3], vb[0]:vb[2]].astype(np.uint8) * 255
    for t in ['02', '03', '04', '06']:
        timg = cv2.imread(f'{src}/{t}.jpg')
        tm = sign_mask(timg, RED)
        ys2, xs2 = np.where(tm)
        tb = (xs2.min(), ys2.min(), xs2.max() + 1, ys2.max() + 1)
        w, h = tb[2] - tb[0], tb[3] - tb[1]
        pc = cv2.resize(vcrop, (w, h), interpolation=cv2.INTER_AREA)
        pm = cv2.resize(vmc, (w, h), interpolation=cv2.INTER_LINEAR)
        # apagar a placa vermelha antiga (inpaint na máscara dilatada) e colar a nova
        tmd = ndimage.binary_dilation(tm, iterations=6).astype(np.uint8) * 255
        base = cv2.inpaint(timg, tmd, 7, cv2.INPAINT_TELEA)
        # sombra/fundo original fora da placa nova volta da imagem original quando não era placa
        a = (pm.astype(np.float32) / 255.0)[..., None]
        a = cv2.GaussianBlur(a, (3, 3), 0)[..., None] if a.ndim == 3 else a
        region = base[tb[1]:tb[3], tb[0]:tb[2]].astype(np.float32)
        region = region * (1 - a) + pc.astype(np.float32) * a
        base[tb[1]:tb[3], tb[0]:tb[2]] = region.astype(np.uint8)
        cv2.imwrite(f'{out}/{vname}_{t}.jpg', base, [cv2.IMWRITE_JPEG_QUALITY, 92])
print('ok')
