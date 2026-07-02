"""Genera demo.gif: un sprite pixel-art dando volteretas de un lado a otro,
sobre confetti animado y un titular con degradado rosa-coral-dorado."""
from PIL import Image, ImageDraw
import math, random

# ---------- lienzo y paleta ----------
SIZE = 480
BG = (23, 17, 20)
CREAM = (255, 251, 245)
ROSA = (255, 46, 126)
CORAL = (255, 122, 86)
DORADO = (255, 201, 66)
FAINT = (150, 138, 135)

# ---------- sprite ----------
SPRITE_SHAPE = [
    "...XXXXXX...",
    "..XXXXXXXX..",
    ".XXXXXXXXXX.",
    ".XXXXXXXXXX.",
    ".XXXXXXXXXX.",
    "..XXXXXXXX..",
    "...X.XX.X...",
]
SPRITE_PX = 12
SPRITE_MARGIN = 56   # margen extra en el canvas del sprite para lacito y estrella

# ---------- animación ----------
NUM_FRAMES = 80
FRAME_DUR = 85       # ms por frame
BASE_Y = 352         # centro vertical del sprite en reposo
JUMP = 60            # alto del hop en px
TEXT_ZONE = 235      # confetti por encima de esta y sale atenuado (queda tras el texto)
CONFETTI_COUNT = 34
CONFETTI_SEED = 42

# ---------- texto ----------
L1 = "YO EL DIA"
L2 = "QUE VUELVE"
L3 = "FABLE"
L4 = "(AUNQUE CON RESTRICCIONES)"
PX_SMALL, PX_BIG, PX_TINY = 5, 9, 3

OUTPUT = "demo.gif"


# ---------- helpers de color ----------
def gradient(t):
    """Color interpolado ROSA→CORAL→DORADO según t∈[0,1] (fuera de rango se recorta)."""
    t = max(0.0, min(1.0, t))
    if t < 0.5:
        a, b, u = ROSA, CORAL, t / 0.5
    else:
        a, b, u = CORAL, DORADO, (t - 0.5) / 0.5
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def dim(col):
    """Mezcla un color con el fondo para atenuarlo (confetti que pasa por detrás del texto)."""
    return tuple((c + BG[i] * 2) // 3 for i, c in enumerate(col))


# ---------- fuente pixel 5x7 ----------
FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
}


def text_w(text, px):
    """Ancho renderizado de `text` con bloques de tamaño `px` (5 col + 1 gutter por letra)."""
    return (len(text) * 6 - 1) * px


def draw_text(d, text, x, y, px, color_fn):
    """Dibuja `text` en (x,y). `color_fn(col, total)` decide el color por columna del texto."""
    total = len(text) * 6 - 1
    col0 = 0
    for ch in text:
        for r, row in enumerate(FONT[ch]):
            for c, bit in enumerate(row):
                if bit == "1":
                    gx, gy = x + (col0 + c) * px, y + r * px
                    d.rectangle([gx, gy, gx + px - 1, gy + px - 1],
                                fill=color_fn(col0 + c, total))
        col0 += 6


# ---------- construcción del sprite con lacito ----------
cols, rows = len(SPRITE_SHAPE[0]), len(SPRITE_SHAPE)
bw, bh = cols * SPRITE_PX, rows * SPRITE_PX
side = int(math.hypot(bw, bh)) + SPRITE_MARGIN
sprite = Image.new("RGBA", (side, side), (0, 0, 0, 0))
sd = ImageDraw.Draw(sprite)
ox, oy = (side - bw) // 2, (side - bh) // 2
maxdiag = cols + rows - 2
for r, row in enumerate(SPRITE_SHAPE):
    for c, ch in enumerate(row):
        if ch == "X":
            x, y = ox + c * SPRITE_PX, oy + r * SPRITE_PX
            sd.rectangle([x, y, x + SPRITE_PX - 1, y + SPRITE_PX - 1],
                         fill=gradient((c + (rows - r)) / maxdiag) + (255,))
# ojo + brillo
ex, ey = ox + 7 * SPRITE_PX, oy + 2 * SPRITE_PX
sd.rectangle([ex, ey, ex + SPRITE_PX - 1, ey + SPRITE_PX - 1], fill=BG + (255,))
sd.rectangle([ex + 4, ey + 3, ex + 7, ey + 6], fill=CREAM + (255,))
# mejilla
sd.rectangle([ox + 9 * SPRITE_PX, oy + 4 * SPRITE_PX,
              ox + 10 * SPRITE_PX - 1, oy + 5 * SPRITE_PX - 1],
             fill=ROSA + (255,))
# lacito rosa con nudo dorado, encima de la cabeza (lado derecho)
bow = ["XX.XX", "XXOXX", "XX.XX"]
bow_px = 8
bow_x = ox + 6 * SPRITE_PX - (5 * bow_px) // 2 + 14
bow_y = oy - 3 * bow_px + 2
for r, row in enumerate(bow):
    for c, ch in enumerate(row):
        if ch == ".":
            continue
        col = DORADO if ch == "O" else ROSA
        x, y = bow_x + c * bow_px, bow_y + r * bow_px
        sd.rectangle([x, y, x + bow_px - 1, y + bow_px - 1], fill=col + (255,))
# estrella dorada, esquina superior izquierda
sx0, sy0 = ox - 4, oy - 14
for dx, dy in [(0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)]:
    px_, py_ = sx0 + dx * 7, sy0 + dy * 7
    sd.rectangle([px_, py_, px_ + 6, py_ + 6], fill=DORADO + (255,))

# ---------- confetti (posiciones fijas por seed para que sea reproducible) ----------
random.seed(CONFETTI_SEED)
CONF = [(random.randint(0, SIZE), random.randint(0, SIZE),
         random.choice([ROSA, CORAL, DORADO, CREAM]),
         random.uniform(1.2, 3.0), random.choice([-1, 1]))
        for _ in range(CONFETTI_COUNT)]

# ---------- layout derivado ----------
floor_y = BASE_Y + bh // 2 + 8
x_left = -side // 2 - 4              # el sprite sale fuera de pantalla para girar
x_right = SIZE + side // 2 + 4
l1x = (SIZE - text_w(L1, PX_SMALL)) // 2
l2x = (SIZE - text_w(L2, PX_SMALL)) // 2
l3x = (SIZE - text_w(L3, PX_BIG)) // 2
l4x = (SIZE - text_w(L4, PX_TINY)) // 2


def make_frame(t, u, going_right):
    """Renderiza un frame. `t`∈[0,1) es la fase global (usa confetti); `u`∈[0,1] es el
    progreso de la voltereta actual; `going_right` orienta el desplazamiento."""
    frame = Image.new("RGB", (SIZE, SIZE), BG)
    fd = ImageDraw.Draw(frame)

    # confetti (atenuado en la zona del texto)
    for cx0, cy0, col, rr, drift in CONF:
        cy = (cy0 + t * SIZE) % SIZE
        cx = (cx0 + drift * 30 * math.sin(2 * math.pi * (t + cy0 / SIZE))) % SIZE
        c = dim(col) if cy < TEXT_ZONE else col
        fd.rectangle([cx - rr, cy - rr, cx + rr, cy + rr], fill=c)

    # texto
    draw_text(fd, L1, l1x, 28, PX_SMALL, lambda c, tt: CREAM)
    draw_text(fd, L2, l2x, 76, PX_SMALL, lambda c, tt: CREAM)
    draw_text(fd, L3, l3x, 124, PX_BIG, lambda c, tt: gradient(c / tt))
    draw_text(fd, L4, l4x, 204, PX_TINY, lambda c, tt: FAINT)

    # mini suelo de puntos en el centro
    for gx in range(SIZE // 2 - 70, SIZE // 2 + 70, 13):
        fd.ellipse([gx - 2, floor_y - 2, gx + 2, floor_y + 2], fill=FAINT)

    if going_right:
        x = x_left + (x_right - x_left) * u
        angle = -360 * u
    else:
        x = x_right - (x_right - x_left) * u
        angle = 360 * u

    hop = -JUMP * abs(math.sin(2 * math.pi * u))
    s = abs(math.sin(2 * math.pi * u))
    spr = sprite.rotate(angle, resample=Image.NEAREST)
    if 0.40 < u < 0.50 and s < 0.30:      # squash al caer
        spr = spr.resize((int(side * 1.10), int(side * 0.80)), Image.NEAREST)
    elif 0.50 <= u < 0.58 and s < 0.45:   # stretch al despegar
        spr = spr.resize((int(side * 0.88), int(side * 1.14)), Image.NEAREST)

    frame.paste(spr, (int(x - spr.width / 2),
                      int(BASE_Y - spr.height / 2 + hop)), spr)
    return frame


# ---------- render y export ----------
frames = []
half = NUM_FRAMES // 2
for i in range(NUM_FRAMES):
    t = i / NUM_FRAMES
    if i < half:
        u, right = i / half, True
    else:
        u, right = (i - half) / half, False
    f = make_frame(t, u, right)
    frames.append(f)
    # pausa comica: mantener el squash en el rebote central
    if abs(u - 0.475) < 1.0 / half / 2:
        frames.extend([f] * 3)

frames[0].save(OUTPUT,
               save_all=True, append_images=frames[1:],
               duration=FRAME_DUR, loop=0, optimize=True)
print("ok, frames:", len(frames))
