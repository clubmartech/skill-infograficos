#!/usr/bin/env python3
"""Baixa a geometria dos ícones usados pelos infográficos e grava em assets/icones.json.

Os ícones vêm de uma biblioteca aberta de ícones de traço (24×24, stroke 2), baixada na instalação: o
repositório guarda só a lista de nomes. A licença da biblioteca é gravada ao lado (assets/LICENSE-icones.txt);
mantenha-a junto se redistribuir o icones.json gerado.

Uso:
    python3 scripts/baixar_icones.py                 # baixa os ícones da lista padrão
    python3 scripts/baixar_icones.py rocket anchor   # acrescenta outros nomes da biblioteca
Variável opcional: ICONES_URL_BASE (padrão: pacote lucide-static no CDN jsDelivr).
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

BASE = os.environ.get("ICONES_URL_BASE", "https://cdn.jsdelivr.net/npm/lucide-static@latest")
ASSETS = Path(__file__).resolve().parent.parent / "assets"
NOMES = Path(__file__).resolve().parent / "icones-nomes.json"


def baixar(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "skills-infograficos"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def geometria(svg: str) -> str:
    m = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S)
    if not m:
        raise ValueError("SVG sem conteúdo")
    return re.sub(r"\s*\n\s*", "", m.group(1)).strip()


def main(extras):
    if extras and extras[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    nomes = sorted(set(json.loads(NOMES.read_text(encoding="utf-8"))) | set(extras))
    saida, falhas = {}, []
    for n in nomes:
        try:
            saida[n] = geometria(baixar(f"{BASE}/icons/{n}.svg"))
        except Exception as e:  # noqa: BLE001
            falhas.append(f"{n} ({e})")
    ASSETS.mkdir(exist_ok=True)
    (ASSETS / "icones.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        (ASSETS / "LICENSE-icones.txt").write_text(baixar(f"{BASE}/LICENSE"), encoding="utf-8")
    except Exception as e:  # noqa: BLE001
        print(f"aviso: não consegui baixar a licença ({e}); consulte a página do pacote", file=sys.stderr)
    print(f"{len(saida)} ícones em {ASSETS / 'icones.json'}")
    if falhas:
        print("falharam: " + ", ".join(falhas), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
