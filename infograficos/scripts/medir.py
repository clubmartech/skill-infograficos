"""Mede faixas horizontais vazias numa peça — o detector da regra 1.

Uma faixa é 'vazia' quando quase toda a linha tem a cor do fundo. Reporta
só as maiores que `lim`, porque respiro pequeno é intencional.
"""
import sys
from PIL import Image

def faixas_vazias(caminho, lim=60):
    im = Image.open(caminho).convert("RGB")
    W, H = im.size
    px = im.load()
    fundo = px[6, 6]                       # canto: sempre fundo puro
    xs = range(0, W, 7)
    n = len(list(xs))

    def igual(p):
        return all(abs(p[i] - fundo[i]) <= 12 for i in range(3))

    vaz = [sum(1 for x in xs if igual(px[x, y])) >= n - 1 for y in range(H)]

    runs, i = [], 0
    while i < H:
        if vaz[i]:
            j = i
            while j < H and vaz[j]:
                j += 1
            if j - i > lim:
                runs.append((i, j, j - i))
            i = j
        else:
            i += 1
    return runs

if __name__ == "__main__":
    for p in sys.argv[1:]:
        rs = faixas_vazias(p)
        total = sum(r[2] for r in rs)
        marca = "✓" if not rs else "⚠"
        print(f"{marca} {p.split('/')[-1]:28} sobra {total:4}px  {rs if rs else ''}")
