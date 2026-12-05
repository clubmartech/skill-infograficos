"""Valida as peças: dimensão, cor primária presente, logo, matizes e duplicatas.

A paleta NÃO é redefinida aqui: vem de base.py, que a lê do marca.json (MARCA_CONFIG).
Duplicar a lista produz divergência — validador aprovando cor que a marca não tem.
"""
from PIL import Image
import glob, hashlib, colorsys, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import PALETA, PRIMARIAS, OTIMO, BOM, ANDAMENTO, ALERTA, CRITICO, RUIM, NULO, NULOG, CYAN, PINK, LAV

# Derivadas: as versões de fundo claro e os tons de apoio que também são matiz legítimo.
DER = [OTIMO, BOM, ANDAMENTO, ALERTA, CRITICO, RUIM, NULO, NULOG, CYAN, PINK, LAV]
HUES = [colorsys.rgb_to_hls(*[int(c[i:i+2], 16) / 255 for i in (1, 3, 5)])[0] * 360
        for c in PALETA + DER]

def h2r(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
VIO = [h2r(c) for c in PRIMARIAS]   # cor(es) primária(s) da marca

def perto(p, a, t=26): return all(abs(p[i] - a[i]) <= t for i in range(3))

def tem_logo(im):
    """O logo é a marca no canto inferior direito. Em vez de exigir preto E
    branco (que falha sobre fundo na cor da marca, onde o wordmark é de uma cor só),
    mede CONTRASTE: a janela precisa ter tons bem separados do próprio fundo."""
    W, H = im.size
    jan = im.crop((W - 330, H - 150, W - 30, H - 40)).convert("L")
    px = list(jan.getdata())
    fundo = max(set(px), key=px.count)                 # tom dominante = fundo
    distantes = sum(1 for v in px if abs(v - fundo) > 60)
    return distantes > 900


def pesos_html(pasta):
    """Régua de pesos da skill: nada de 800/900 e título (>=40px) no máximo em 600.
    Lê os .html ao lado dos PNG; é aviso de peso, não de cor."""
    falhas = 0
    for f in sorted(glob.glob(f"{pasta}/*.html")):
        h = open(f, encoding="utf-8", errors="ignore").read()
        pesados = len(re.findall(r'font-weight\s*[:=]\s*"?(?:800|900)', h))
        grandes = len(re.findall(r'font-size:\s*(?:[4-9]\d|\d{3,})px[^"}]*?font-weight:\s*700|font-weight:\s*700[^"}]*?font-size:\s*(?:[4-9]\d|\d{3,})px', h))
        if pesados or grandes:
            print(f"⚠ {os.path.basename(f)[:50]:50} peso: {pesados} em 800/900, {grandes} título(s) grande(s) em 700 (use 600)")
            falhas += 1
    return falhas

def validar(pasta="."):
    falhas = 0
    hs = {}
    todos = sorted(glob.glob(f"{pasta}/*.png")) + sorted(glob.glob(f"{pasta}/variantes/*.png"))
    for f in todos:
        h = hashlib.md5(open(f, "rb").read()).hexdigest()[:10]
        if h in hs:
            print(f"⚠ duplicata {f} == {hs[h]}")
            falhas += 1
        hs[h] = f

        im = Image.open(f).convert("RGB")
        W, H = im.size
        px = im.load()
        vio = tot = fora = 0
        for y in range(0, H, 4):
            for x in range(0, W, 4):
                p = px[x, y]
                tot += 1
                if any(perto(p, v) for v in VIO):
                    vio += 1
                if max(p) - min(p) <= 26:
                    continue
                r, g, b = [v / 255 for v in p]
                hh, l_, s_ = colorsys.rgb_to_hls(r, g, b)
                if s_ < 0.30 or l_ < 0.10 or l_ > 0.94:
                    continue
                if min(min(abs(hh * 360 - o), 360 - abs(hh * 360 - o)) for o in HUES) > 8:
                    fora += 1

        pct = 100 * vio / tot
        prob = []
        if (W, H) != (1080, 1350): prob.append("dim")
        if pct < 0.25:            prob.append(f"primária {pct:.2f}%")
        if not tem_logo(im):      prob.append("logo")
        if fora > 120:            prob.append(f"matiz({fora})")
        if prob:
            print(f"⚠ {f.split('/')[-1][:50]:50} {', '.join(prob)}")
            falhas += 1
    falhas += pesos_html(pasta)
    print(f"{len(todos)} peças · {falhas} problema(s)")
    return falhas

if __name__ == "__main__":
    sys.exit(1 if validar(sys.argv[1] if len(sys.argv) > 1 else ".") else 0)
