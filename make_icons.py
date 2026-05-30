"""Genera los iconos PWA del Tap Tempo, fieles a la paleta del app.
Sin IA: dibujo vectorial con Pillow. Concepto: pulso/beat (anillos concentricos
+ punto central terracota) sobre fondo cafe oscuro."""
from PIL import Image, ImageDraw

BG      = (26, 24, 20, 255)     # #1a1814
ACCENT  = (217, 119, 87, 255)   # #d97757
INK_DIM = (163, 156, 141, 255)  # #a39c8d

def draw_icon(size, maskable=False):
    # supersampling x4 para bordes suaves
    s = size * 4
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # fondo: cuadrado redondeado (maskable usa todo el lienzo, sin radio)
    if maskable:
        d.rectangle([0, 0, s, s], fill=BG)
    else:
        r = int(s * 0.22)
        d.rounded_rectangle([0, 0, s - 1, s - 1], radius=r, fill=BG)

    cx, cy = s / 2, s / 2
    # zona segura para maskable (~80%): achicamos el motivo
    scale = 0.74 if maskable else 0.92
    base = (s / 2) * scale

    # anillos concentricos (ondas del beat), del mas tenue al mas fuerte
    rings = [(0.95, INK_DIM, 0.06), (0.66, INK_DIM, 0.10), (0.40, ACCENT, 0.16)]
    for rad, col, w in rings:
        rr = base * rad
        width = max(2, int(base * w))
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=col, width=width)

    # punto central (el beat)
    dot = base * 0.16
    d.ellipse([cx - dot, cy - dot, cx + dot, cy + dot], fill=ACCENT)

    return img.resize((size, size), Image.LANCZOS)

out = "H:/---CLAUDE---/AI PRODUCER STUDIO/APPS/propias/tempo-tap"
draw_icon(192).save(f"{out}/icon-192.png")
draw_icon(512).save(f"{out}/icon-512.png")
draw_icon(512, maskable=True).save(f"{out}/icon-maskable-512.png")
draw_icon(180).save(f"{out}/apple-touch-icon.png")
draw_icon(32).save(f"{out}/favicon-32.png")
print("Iconos generados OK")
