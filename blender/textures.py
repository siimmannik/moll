"""Protseduurilised, servadeta korduvad tekstuurid (numpy + PIL) MÖLLi 3D-tegelastele.
python3 blender/textures.py  → blender/tex/*.png
"""
import os, math
import numpy as np
from PIL import Image, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex')

def _upsample_wrap(grid, size):
    """bilineaarne suurendus, servad kordavad (tileable)."""
    n = grid.shape[0]
    ys = np.linspace(0, n, size, endpoint=False); xs = np.linspace(0, n, size, endpoint=False)
    y0 = np.floor(ys).astype(int); x0 = np.floor(xs).astype(int); fy = (ys - y0)[:, None]; fx = (xs - x0)[None, :]
    fy = fy * fy * (3 - 2 * fy); fx = fx * fx * (3 - 2 * fx)
    y1 = (y0 + 1) % n; x1 = (x0 + 1) % n
    a = grid[np.ix_(y0, x0)]; b = grid[np.ix_(y0, x1)]; c = grid[np.ix_(y1, x0)]; d = grid[np.ix_(y1, x1)]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy

def fractal(size=512, base=4, octaves=6, persistence=0.55, seed=0, aniso=(1, 1)):
    """Korduv fraktaalmüra 0..1. aniso=(sx,sy): venitus (nt karvakiud)."""
    rng = np.random.default_rng(seed); out = np.zeros((size, size)); amp = 1.0; tot = 0.0
    for o in range(octaves):
        n = base * 2 ** o
        gy = max(2, int(n * aniso[1])); gx = max(2, int(n * aniso[0]))
        grid = rng.random((gy, gx))
        # ebasümmeetriline võrk: suurenda eraldi telgede kaupa
        ys = np.linspace(0, gy, size, endpoint=False); xs = np.linspace(0, gx, size, endpoint=False)
        y0 = np.floor(ys).astype(int); x0 = np.floor(xs).astype(int); fy = (ys - y0)[:, None]; fx = (xs - x0)[None, :]
        fy = fy * fy * (3 - 2 * fy); fx = fx * fx * (3 - 2 * fx)
        y1 = (y0 + 1) % gy; x1 = (x0 + 1) % gx
        a = grid[np.ix_(y0, x0)]; b = grid[np.ix_(y0, x1)]; c = grid[np.ix_(y1, x0)]; d = grid[np.ix_(y1, x1)]
        out += amp * ((a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy)
        tot += amp; amp *= persistence
    return out / tot

def worley(size=512, cells=6, seed=0):
    """Rakumüra: kaugus lähima punktini (0..1) ja pragude-kaart (erinevus kahe lähima vahel → servad)."""
    rng = np.random.default_rng(seed)
    pts = rng.random((cells, cells, 2))
    yy, xx = np.mgrid[0:size, 0:size] / size
    d1 = np.full((size, size), 9.0); d2 = np.full((size, size), 9.0)
    for cy in range(cells):
        for cx in range(cells):
            for oy in (-1, 0, 1):
                for ox in (-1, 0, 1):
                    px = (cx + pts[cy, cx, 0] + ox) / cells; py = (cy + pts[cy, cx, 1] + oy) / cells
                    d = np.hypot(xx - px, yy - py)
                    m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); d1 = np.where(m, d, d1)
    return d1 * cells, (d2 - d1) * cells

def to_img(rgb):
    return Image.fromarray(np.clip(rgb * 255, 0, 255).astype(np.uint8))

def lerp(a, b, t):
    t = np.asarray(t)[..., None]; return np.asarray(a) * (1 - t) + np.asarray(b) * t

def kild():
    S = 512
    rock = fractal(S, 6, 6, 0.6, seed=1)                      # kivi teraline pind
    scribble = fractal(S, 24, 3, 0.5, seed=2, aniso=(1, 0.25))  # pliiatsikriipsud
    blob = fractal(S, 3, 4, 0.5, seed=3)                     # suured laigud
    _, cr = worley(S, 3, seed=4)                             # praod = rakkude servad (hõredad)
    base = lerp([0.13, 0.13, 0.16], [0.24, 0.24, 0.28], rock * 0.7 + scribble * 0.3)
    pink = lerp([0.66, 0.26, 0.52], [0.88, 0.52, 0.76], np.clip((blob - 0.45) / 0.2, 0, 1) * 0.6 + scribble * 0.4)
    patch = np.clip((blob - 0.53) / 0.04, 0, 1)               # laigu mask (pehme äär)
    spots = (fractal(S, 16, 2, 0.5, seed=5) > 0.68) & (patch > 0.9)  # tumedad täpid laigus
    col = lerp(base, pink, patch); col[spots] = [0.2, 0.12, 0.18]
    crack = np.clip(1 - cr / 0.03, 0, 1) * (blob < 0.6) * (fractal(S, 3, 2, 0.5, seed=6) > 0.5)   # peened praod, ainult kohati
    col = lerp(col, [0.85, 0.28, 0.68], crack * 0.85)
    emis = np.zeros((S, S, 3)); emis += crack[..., None] * np.array([1.0, 0.25, 0.75]) * 0.55
    emis += (patch * 0.10)[..., None] * np.array([1.0, 0.4, 0.8])
    to_img(col).save(os.path.join(OUT, 'kild_rock.png')); to_img(emis).save(os.path.join(OUT, 'kild_rock_emit.png'))

def kapi():
    S = 512
    fur = fractal(S, 3, 6, 0.55, seed=7, aniso=(3.0, 0.35))   # püstised karvakiud
    fine = fractal(S, 32, 2, 0.5, seed=8, aniso=(2.5, 0.5))
    tone = fractal(S, 2, 3, 0.5, seed=9)                      # suured toonilaigud
    v = np.clip(0.15 + fur * 0.7 + fine * 0.3, 0, 1)
    col = lerp([0.66, 0.31, 0.15], [0.93, 0.56, 0.32], v)
    col = lerp(col, [0.80, 0.42, 0.20], (tone - 0.5) * 0.6 + 0.3)
    to_img(col).save(os.path.join(OUT, 'kapi_fur.png'))

def vikat():
    S = 512
    weave = fractal(S, 48, 2, 0.5, seed=11)
    folds = fractal(S, 3, 5, 0.6, seed=12, aniso=(0.5, 2.0))
    col = lerp([0.13, 0.13, 0.16], [0.26, 0.26, 0.3], folds * 0.7 + weave * 0.3)
    to_img(col).save(os.path.join(OUT, 'vikat_cloth.png'))
    stain = fractal(S, 3, 5, 0.55, seed=13); _, cr = worley(S, 3, seed=14)
    bone = lerp([0.84, 0.8, 0.7], [0.95, 0.93, 0.86], stain)
    hair = np.clip(1 - cr / 0.014, 0, 1) * (stain > 0.6)
    bone = lerp(bone, [0.55, 0.5, 0.42], hair * 0.7)
    to_img(bone).save(os.path.join(OUT, 'vikat_bone.png'))
    grain = fractal(S, 2, 6, 0.6, seed=15, aniso=(4.0, 0.15))
    wood = lerp([0.33, 0.2, 0.1], [0.55, 0.36, 0.2], grain)
    to_img(wood).save(os.path.join(OUT, 'vikat_wood.png'))

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    kild(); kapi(); vikat()
    print('tekstuurid:', sorted(os.listdir(OUT)))
