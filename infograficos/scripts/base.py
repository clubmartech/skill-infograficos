"""
Base de infográficos — 1080×1350.

Importe daqui em vez de recriar CSS, cabeçalho, rodapé e ícones a cada peça:

    import sys; sys.path.insert(0, "<skill>/scripts")
    from base import CSS, head, foot, ico, render, V, MINT, PINK, BLUE, AMBER, LAV

    peca = f'''<div class="card light">
    {head("título da peça", "categoria · subtítulo")}
    <div class="main"> ... </div>
    {foot("frase de fechamento")}
    </div>'''

    render([peca], "saida")     # 1 peça  → saida.html + saida.png
                                # N peças → saida.html + saida_1.png, saida_2.png, …

Identidade da marca (cores, fontes, logo): lida do `marca.json` (variável MARCA_CONFIG;
padrão `$PROJETO_RAIZ/marca.json`). Sem o arquivo, usa a paleta neutra embutida e avisa
no stderr. Formato:

    {"nome": "Empresa Exemplo", "site": "https://exemplo.com",
     "cores": {"primaria": "#2563EB", "secundaria": "#0F172A", "destaque": "#F59E0B",
               "fundo": "#FFFFFF", "texto": "#111827", "apoio": ["#7CDEF8", "#94ABFF"]},
     "fontes": {"titulo": "Inter", "texto": "Inter"},
     "logo": {"claro": "logo-claro.svg", "escuro": "logo-escuro.svg"}}

`cores.apoio` é opcional (cores de distinção visual sem carga semântica). Caminhos do logo
são relativos ao `marca.json`.

Variáveis de ambiente: PROJETO_RAIZ (raiz do projeto; padrão = diretório atual),
MARCA_CONFIG (caminho do marca.json), ATIVOS_DIR (pasta de ativos; padrão
$PROJETO_RAIZ/ativos), CHROME (executável do Chrome/Chromium).
"""
import base64, json, os, re, subprocess, sys
from pathlib import Path


def _raiz() -> Path:
    """Raiz do projeto do usuário: PROJETO_RAIZ ou o diretório atual."""
    env = os.environ.get("PROJETO_RAIZ")
    return Path(env).expanduser().resolve() if env else Path.cwd().resolve()


PROJETO = _raiz()
ATIVOS_DIR = Path(os.environ.get("ATIVOS_DIR") or PROJETO / "ativos").expanduser()
MARCA_CONFIG = Path(os.environ.get("MARCA_CONFIG") or PROJETO / "marca.json").expanduser()
ICONS_JSON = Path(__file__).parent.parent / "assets/icones.json"


def _chrome_padrao() -> str:
    """Chrome/Chromium: variável CHROME, ou o primeiro caminho comum que existir."""
    env = os.environ.get("CHROME") or os.environ.get("CHROME_PATH")
    if env:
        return env
    candidatos = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser",
                  "C:/Program Files/Google/Chrome/Application/chrome.exe"]
    return next((c for c in candidatos if Path(c).exists()), candidatos[0])


CHROME = _chrome_padrao()   # em servidor: CHROME=/usr/bin/google-chrome

# ── Identidade da marca (marca.json) ─────────────────────────────────
_NEUTRA = {"nome": "Empresa Exemplo", "site": "https://exemplo.com",
           "cores": {"primaria": "#2563EB", "secundaria": "#0F172A", "destaque": "#F59E0B",
                     "fundo": "#FFFFFF", "texto": "#111827"},
           "fontes": {"titulo": "Inter", "texto": "Inter"},
           "logo": {"claro": "logo-claro.svg", "escuro": "logo-escuro.svg"}}


def _carregar_marca() -> dict:
    marca = json.loads(json.dumps(_NEUTRA))
    if MARCA_CONFIG.exists():
        try:
            dados = json.loads(MARCA_CONFIG.read_text(encoding="utf-8"))
        except ValueError as e:
            print(f"[infograficos] marca.json inválido ({e}); usando paleta neutra.", file=sys.stderr)
            dados = {}
        for k in ("nome", "site"):
            if dados.get(k):
                marca[k] = dados[k]
        for grupo in ("cores", "fontes", "logo"):
            if isinstance(dados.get(grupo), dict):
                marca[grupo].update(dados[grupo])
        marca["_logo_declarado"] = isinstance(dados.get("logo"), dict) and bool(dados["logo"])
    else:
        print(f"[infograficos] marca.json não encontrado em {MARCA_CONFIG}; usando a paleta neutra "
              "embutida. Defina MARCA_CONFIG ou crie $PROJETO_RAIZ/marca.json.", file=sys.stderr)
        marca["_logo_declarado"] = False
    return marca


MARCA = _carregar_marca()
_C = MARCA["cores"]


def _rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(rgb):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(v))) for v in rgb)


def _mix(a, b, t):
    """Mistura a cor `a` com `b`; t = quanto de `b` (0–1)."""
    ra, rb = _rgb(a), _rgb(b)
    return _hex([ra[i] + (rb[i] - ra[i]) * t for i in range(3)])


def _csv(h):
    return ",".join(str(v) for v in _rgb(h))


# Tokens derivados da marca. Aparecem como @TOKEN@ nas tabelas de troca do tema.
_PRIM = _C["primaria"]
TOK = {
    "V": _PRIM,                              # primária: barra de assinatura, numerais, destaques
    "V_RGB": _csv(_PRIM),
    "LAV": _mix(_PRIM, "#FFFFFF", .30),      # primária clareada: apoio sobre fundo escuro
    "LAV_RGB": _csv(_mix(_PRIM, "#FFFFFF", .30)),
    "V_MED": _mix(_PRIM, "#FFFFFF", .15),
    "V_TXT_CLA": _mix(_PRIM, "#FFFFFF", .60),   # texto de chip sobre fundo escuro
    "V_TXT_ESC": _mix(_PRIM, "#000000", .45),   # texto de chip sobre fundo claro
    "BAR_ESC": _mix(_PRIM, "#000000", .35),     # barra secundária (escuro)
    "BAR_CLA": _mix(_PRIM, "#FFFFFF", .65),     # barra secundária (claro)
    "V_FUNDO1": _mix(_PRIM, "#FFFFFF", .94),
    "V_FUNDO2": _mix(_PRIM, "#FFFFFF", .96),
    "INK": _C["texto"],                      # texto sobre fundo claro
    "INK_RGB": _csv(_C["texto"]),
    "SOFT": _mix("#FFFFFF", _PRIM, .05),     # texto sobre fundo escuro
    "SOFT_RGB": _csv(_mix("#FFFFFF", _PRIM, .05)),
    "ESC": _C["secundaria"],                 # superfície escura elevada
    "CINZA_TXT": _mix(_C["texto"], "#FFFFFF", .55),
    "CINZA_CLA": _mix(_C["texto"], "#FFFFFF", .75),
    "CINZA_ESC": _mix(_PRIM, "#000000", .55),
    "LINHA": _mix(_C["texto"], "#FFFFFF", .88),
}


def _tk(s: str) -> str:
    """Troca @TOKEN@ pelo valor derivado da marca."""
    for k, v in sorted(TOK.items(), key=lambda kv: -len(kv[0])):
        s = s.replace(f"@{k}@", v)
    return s


# ── Cores ────────────────────────────────────────────────────────────
# Nunca invente um tom fora destas famílias: marca (marca.json), escala semântica (abaixo)
# e cores de apoio. Se falta uma cor, use outra daqui ou a versão escurecida — que
# preserva o matiz e só ajusta a luminosidade para dar contraste ≥4.5:1 sobre branco.
LIMA   = "#DAFF8D"; MENTA  = "#5BFCAF"; CIANO  = "#7CDEF8"; PERI   = "#94ABFF"
AZUL   = "#0D81FF"; AZULP  = "#2C4EF6"; LILAS  = "#BC83FF"
ROSA   = "#FC7EBB"; FUCSIA = "#FF3A90"; VERMELHO="#FF4040"; CORALO = "#FE766D"

# Marca — sempre presente, independente da semântica (vem do marca.json)
V     = TOK["V"]    # cor primária: barra de assinatura, numerais, destaques
LAV   = TOK["LAV"]  # primária clareada: apoio sobre fundo escuro
DESTAQUE = _C["destaque"]
APOIO = [c for c in (_C.get("apoio") or []) if isinstance(c, str) and c.startswith("#")]

# Tons derivados da marca, para usar nos geradores (em vez de hex fixo). Ex.: f"rgba({V_RGB},.14)".
V_RGB, LAV_RGB = TOK["V_RGB"], TOK["LAV_RGB"]
INK, INK_RGB = TOK["INK"], TOK["INK_RGB"]        # texto sobre fundo claro
SOFT, SOFT_RGB = TOK["SOFT"], TOK["SOFT_RGB"]    # texto sobre fundo escuro
V_MED, V_TXT_CLA, V_TXT_ESC = TOK["V_MED"], TOK["V_TXT_CLA"], TOK["V_TXT_ESC"]
CINZA_TXT, CINZA_CLA, LINHA = TOK["CINZA_TXT"], TOK["CINZA_CLA"], TOK["LINHA"]

# ── Escala semântica ─────────────────────────────────────────────────
# A cor comunica ESTADO. Use sempre nesta ordem — o leitor lê a cor antes do texto:
#
#   primária → melhor estado possível        verde  → transição positiva
#   azul     → transição em andamento        lima   → atenção / alerta
#   vermelho → atenção negativa              coral  → negativo suave
#   cinza    → nulo / inexistente
#
# Sufixo G = tom puro, para FUNDO ESCURO e para bordas/preenchimentos.
# Sem sufixo = mesmo matiz escurecido, para TEXTO sobre FUNDO CLARO.
OTIMOG   = V;          OTIMO   = _mix(V, "#000000", .10)   # primária da marca — o estado desejável
BOMG     = "#5BFCAF";  BOM     = "#028748"   # verde   — melhorou, caminho certo
ANDAMENTOG="#0D81FF";  ANDAMENTO="#0070EB"   # azul    — em progresso, neutro-positivo
ALERTAG  = "#DAFF8D";  ALERTA  = "#568000"   # lima    — cuidado, ainda não é erro
RUIMG    = "#FE766D";  RUIM    = "#E91002"   # coral   — negativo, mas contornável
CRITICOG = "#FF4040";  CRITICO = "#EB0000"   # vermelho— negativo grave
NULOG    = "#8A8A99";  NULO    = "#747486"   # cinza   — ausente, inexistente

# Apoio sem carga semântica (use quando a cor é só distinção visual, não estado)
CYANG = "#7CDEF8"; CYAN = "#0980A0"
PINKG = "#FC7EBB"; PINK = "#E50572"
LILAC = "#BC83FF"; PERIG = "#94ABFF"; BLUED = "#2C4EF6"

# Compatibilidade com geradores antigos
MINTG = BOMG;  MINT = BOM;  CORALG = RUIMG;  CORAL = RUIM
BLUE  = ANDAMENTOG;  RED = CRITICOG;  AMBER = ALERTAG

# Usadas por validar.py (checagem de matiz/paleta da peça exportada): marca + semântica + apoio.
PRIMARIAS = [V]
PALETA    = list(dict.fromkeys(
    [V, DESTAQUE, _C["secundaria"]] + APOIO +
    [OTIMOG, BOMG, ANDAMENTOG, ALERTAG, RUIMG, CRITICOG, CYANG, PINKG, LILAC, PERIG, BLUED]))

def _data_uri(path: Path) -> str:
    mime = {".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp",
            ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}.get(path.suffix.lower(), "image/png")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def _logo_texto(cor: str) -> str:
    """Logo de reserva: nome da marca como wordmark em SVG, na cor informada."""
    nome = (MARCA.get("nome") or "Marca").replace("&", "&amp;").replace("<", "&lt;")
    fonte = MARCA["fontes"].get("titulo", "Inter")
    larg = max(160, 22 * len(nome))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{larg}" height="44" viewBox="0 0 {larg} 44">'
           f'<text x="0" y="32" font-family="{fonte}, sans-serif" font-size="30" font-weight="600" '
           f'fill="{cor}">{nome}</text></svg>')
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def _logo(variante: str, cor_reserva: str) -> str:
    """Logo da variante ('claro' = para fundo claro, 'escuro' = para fundo escuro).

    Procura o arquivo declarado em marca.json (relativo ao marca.json); se não achar,
    tenta ATIVOS_DIR; sem arquivo, usa o nome da marca em texto e avisa no stderr.
    """
    nome = MARCA["logo"].get(variante)
    if nome:
        for base in (MARCA_CONFIG.parent, ATIVOS_DIR):
            f = base / nome
            if f.is_file():
                return _data_uri(f)
    print(f"[infograficos] logo '{variante}' não encontrado ({nome}); usando o nome da marca em "
          "texto. Declare logo.claro/logo.escuro no marca.json.", file=sys.stderr)
    return _logo_texto(cor_reserva)


_LB = _logo("claro", _C["texto"])   # logo para fundo claro
_LW = _logo("escuro", "#FFFFFF")    # logo para fundo escuro
GEOM = json.loads(ICONS_JSON.read_text()) if ICONS_JSON.exists() else {}


def ico(name: str, size: int = 40, color: str = V, sw: float = 2) -> str:
    """SVG inline de um ícone. Nomes disponíveis: veja assets/icones.json (gerado por scripts/baixar_icones.py)."""
    if not GEOM:
        raise FileNotFoundError("assets/icones.json não existe: rode uma vez `python3 scripts/baixar_icones.py`.")
    if name not in GEOM:
        raise KeyError(f"ícone '{name}' não existe. Disponíveis: {', '.join(sorted(GEOM))}")
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{GEOM[name]}</svg>')


def head(titulo: str, label: str, dark: bool = False) -> str:
    """Cabeçalho: barra na cor primária da marca + título em caixa baixa + eyebrow.
    Use <br> no título para controlar a quebra — deixar quebrar sozinho produz quebras ruins."""
    op = ' style="opacity:.5"' if dark else ""
    return (f'<div class="ttlwrap"><div class="bar"></div><h1>{titulo}</h1></div>'
            f'<div class="lbl"{op}>{label}</div>')


def _img_logo(dark: bool) -> str:
    """<img> do logo. No tema escuro usa a variante escura, se o marca.json declarou uma
    e ela existe; senão usa a clara sobre uma base branca (ver CSS .dark .logo)."""
    if dark and _LW != _LB and MARCA.get("_logo_declarado"):
        return f'<img class="logo sem-base" src="{_LW}">'
    return f'<img class="logo" src="{_LB}">'


def foot(txt: str, dark: bool = False) -> str:
    """Rodapé: frase de fechamento à esquerda, logo à direita (115px)."""
    return (f'<div class="footrow"><div class="foot">{txt}</div>'
            f'{_img_logo(dark)}</div>')


def foot_fonte(txt: str, fonte: str, dark: bool = False) -> str:
    """Rodapé com CITAÇÃO DE FONTE — obrigatório em toda peça que traz dado.

    Um número sem fonte é uma afirmação sem lastro: a peça circula sozinha e
    ninguém pode conferir. Cite instituição, nome do estudo e ano, e use
    apenas fontes reais que você verificou.

        foot_fonte('a frase de fechamento',
                   'Instituição, Nome do Estudo, 2025')
    """
    op = ".38" if not dark else ".42"
    return (f'<div class="footrow" style="align-items:flex-end">'
            f'<div style="flex:1"><div class="foot">{txt}</div>'
            f'<div style="font-size:15px;opacity:{op};margin-top:8px;letter-spacing:.2px">'
            f'Fonte: {fonte}</div></div>'
            f'{_img_logo(dark)}</div>')


def edhead(esq: str, dir_: str, dark: bool = False) -> str:
    """Cabeçalho do registro editorial: metadados em caixa alta nas extremidades."""
    op = ".45" if dark else ".42"
    return (f'<div class="edhead" style="opacity:{op}">'
            f'<span>{esq}</span><span style="text-align:right">{dir_}</span></div>')


def edfoot(esq: str, dark: bool = False) -> str:
    """Rodapé editorial: metadado à esquerda, LOGO à direita.

    O logo é obrigatório em toda peça — a assinatura em texto não substitui a marca.
    """
    op = ".45" if dark else ".42"
    return (f'<div class="edfoot"><span style="opacity:{op}">{esq}</span>'
            f'{_img_logo(dark)}</div>')


_FT = MARCA["fontes"].get("titulo", "Inter")
_FX = MARCA["fontes"].get("texto", _FT)
_FAMILIAS = "&".join(f"family={f.replace(' ', '+')}:wght@300;400;500;600;700;800;900"
                     for f in dict.fromkeys([_FT, _FX]))

_CSS = """
@import url('https://fonts.googleapis.com/css2?@FONTES@&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{background:#1a1a1a;font-family:'@FONTE_TEXTO@',sans-serif;padding:40px;
     display:flex;flex-direction:column;gap:48px;align-items:center}

/* O card é flex-column e .main tem flex:1 — é isso que permite o conteúdo
   crescer até o rodapé em vez de deixar sobra. */
.card{width:1080px;height:1350px;padding:64px;position:relative;overflow:hidden;
      flex-shrink:0;display:flex;flex-direction:column}
.light{background:#FFFFFF;color:#000}
.dark{background:#000000;color:#FFF}
.main{flex:1;display:flex;flex-direction:column;min-height:0}

.ttlwrap{display:flex;gap:24px;align-items:stretch;margin-bottom:14px}
.bar{width:10px;background:@V@;flex-shrink:0}
h1{font-family:'@FONTE_TITULO@',sans-serif;font-size:70px;font-weight:600;letter-spacing:-1px;line-height:1.02;text-transform:lowercase}
.lbl{font-size:13px;letter-spacing:3px;text-transform:uppercase;opacity:.45;font-weight:600;margin-bottom:36px}

.footrow{display:flex;justify-content:space-between;align-items:flex-end;gap:28px;
         margin-top:auto;padding-top:26px}
.foot{font-size:20px;opacity:.55;flex:1}
.logo{width:115px;flex-shrink:0}.dark .logo{background:#FFFFFF;padding:8px;border-radius:6px;box-sizing:content-box}
.dark .logo.sem-base{background:none;padding:0;border-radius:0}

.pill{background:@V@;color:#fff;border-radius:3px;padding:2px 14px;display:inline-block}
.tag{font-size:21px;font-weight:600;letter-spacing:2px;text-transform:uppercase}
.body{font-size:23px;font-weight:400;line-height:1.5}
.cardbox{border-radius:16px;padding:28px}
.lb{border:1px solid rgba(0,0,0,0.10)}
.db{border:1px solid rgba(255,255,255,0.14)}
.step{width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;
      font-size:19px;font-weight:600;color:#fff;flex-shrink:0}
.nlbl{font-size:19px;font-weight:600;letter-spacing:-.2px;line-height:1.2}
.nsub{font-size:16px;line-height:1.35;opacity:.6}

/* Registro editorial — cabeçalho/rodapé de metadados. O rodapé leva o logo. */
.edhead{display:flex;justify-content:space-between;align-items:baseline;gap:24px;
        font-size:15px;letter-spacing:2px;text-transform:uppercase;font-weight:600;
        padding-bottom:18px}
.edfoot{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;
        font-size:15px;letter-spacing:2px;text-transform:uppercase;font-weight:600;
        margin-top:auto;padding-top:22px}
"""
TOK["FONTES"] = _FAMILIAS
TOK["FONTE_TITULO"] = _FT
TOK["FONTE_TEXTO"] = _FX
CSS = _tk(_CSS)
FONTE, FONTE_TITULO = _FX, _FT   # nomes das fontes da marca, para SVG/HTML dos geradores


def inverter_tema(html: str) -> str:
    """Gera a variante de tema oposto de uma peça já montada.

    Toda peça deve existir nas duas versões — o feed alterna claro e escuro, e
    a mesma ideia precisa funcionar nos dois fundos. Em vez de escrever a peça
    duas vezes, monte uma e chame esta função para a outra.

    O que muda: a classe do card, o logo, os tons de borda/opacidade e a
    variante de cada cor semântica (sufixo G ↔ escurecida). O que NÃO muda: o
    matiz. Verde continua verde, vermelho continua vermelho — só a luminosidade
    é ajustada para manter contraste ≥4.5:1 no novo fundo.
    """
    escuro_para_claro = 'class="card dark"' in html

    if escuro_para_claro:
        pares = [
            ('class="card dark"', 'class="card light"'),
            # bordas e superfícies
            ('rgba(255,255,255,.14)', 'rgba(@INK_RGB@,.12)'),
            ('rgba(255,255,255,.10)', 'rgba(@INK_RGB@,.10)'),
            ('rgba(255,255,255,.12)', 'rgba(@INK_RGB@,.10)'),
            ('rgba(255,255,255,.07)', 'rgba(@INK_RGB@,.06)'),
            ('rgba(255,255,255,.06)', 'rgba(@INK_RGB@,.05)'),
            ('rgba(255,255,255,.035)', 'rgba(@INK_RGB@,.03)'),
            ('rgba(255,255,255,.22)', 'rgba(@INK_RGB@,.20)'),
            ('rgba(255,255,255,.20)', 'rgba(@INK_RGB@,.18)'),
            ('rgba(255,255,255,.45)', 'rgba(@INK_RGB@,.45)'),
            ('rgba(255,255,255,.55)', 'rgba(@INK_RGB@,.55)'),
            ('rgba(255,255,255,.72)', 'rgba(@INK_RGB@,.70)'),
            ('rgba(@SOFT_RGB@,.5)', 'rgba(@INK_RGB@,.50)'),
            ('rgba(@SOFT_RGB@,.55)', 'rgba(@INK_RGB@,.55)'),
            ('rgba(@SOFT_RGB@,.3)', 'rgba(@INK_RGB@,.30)'),
            ('rgba(@LAV_RGB@,.55)', 'rgba(@V_RGB@,.55)'),
            ('rgba(@LAV_RGB@,.075)', 'rgba(@V_RGB@,.06)'),
            ('rgba(0,0,0,.55)', 'rgba(255,255,255,.85)'),
            ('rgba(0,0,0,.6)', 'rgba(255,255,255,.85)'),
            # texto e fundos sólidos
            ('@SOFT@', '@INK@'),
            ('background:#000000', 'background:#FFFFFF'),
            ('background:#000', 'background:#FFF'),
            ('color:@V_TXT_CLA@', 'color:@V_TXT_ESC@'),
            ('@BAR_ESC@', '@BAR_CLA@'),                  # barra secundária do ranking
            ('rgba(@SOFT_RGB@,.80)', 'rgba(@INK_RGB@,.78)'),
            ('rgba(@SOFT_RGB@,.62)', 'rgba(@INK_RGB@,.62)'),
            ('rgba(@SOFT_RGB@,.42)', 'rgba(@INK_RGB@,.45)'),
            ('rgba(@SOFT_RGB@,.35)', 'rgba(@INK_RGB@,.40)'),
            ('rgba(@SOFT_RGB@,.32)', 'rgba(@INK_RGB@,.38)'),
            ('rgba(255,255,255,.06)', 'rgba(@INK_RGB@,.06)'),
            ('rgba(255,255,255,.09)', 'rgba(@INK_RGB@,.09)'),
            ('rgba(255,255,255,.05)', 'rgba(@INK_RGB@,.05)'),
            ('rgba(@INK_RGB@,.22)', 'rgba(@INK_RGB@,.30)'),   # silhuetas da proporção
            ('rgba(@INK_RGB@,.42)', 'rgba(@INK_RGB@,.55)'),
            ('background:@ESC@', 'background:#FFFFFF'),
            ('rgba(@LAV_RGB@,.45)', 'rgba(@INK_RGB@,.14)'),
            ('box-shadow:0 4px 18px rgba(0,0,0,.5)', 'box-shadow:0 4px 16px rgba(@INK_RGB@,.08)'),
            ('fill="#FFFFFF"', 'fill="@INK@"'), ('fill="#fff"', 'fill="@INK@"'),
            ('fill="#DAFF8D"', 'fill="#568000"'),
            ('stroke="#000"', 'stroke="#FFF"'),
            ('color:#FFFFFF', 'color:@INK@'),
            # semântica: tom puro → tom escurecido
            (BOMG, BOM), (ANDAMENTOG, ANDAMENTO), (ALERTAG, ALERTA),
            (RUIMG, RUIM), (CRITICOG, CRITICO), (NULOG, NULO),
            (CYANG, CYAN), (PINKG, PINK), (LAV, V),
        ]
    else:
        pares = [
            ('class="card light"', 'class="card dark"'),
            ('rgba(0,0,0,.10)', 'rgba(255,255,255,.14)'),
            ('rgba(0,0,0,.09)', 'rgba(255,255,255,.12)'),
            ('rgba(0,0,0,.08)', 'rgba(255,255,255,.11)'),
            ('rgba(0,0,0,.07)', 'rgba(255,255,255,.10)'),
            ('rgba(0,0,0,.06)', 'rgba(255,255,255,.09)'),
            ('rgba(0,0,0,.045)', 'rgba(255,255,255,.07)'),
            ('rgba(@INK_RGB@,.16)', 'rgba(255,255,255,.20)'),
            ('rgba(@INK_RGB@,.13)', 'rgba(255,255,255,.16)'),
            ('rgba(@INK_RGB@,.12)', 'rgba(255,255,255,.15)'),
            ('rgba(@INK_RGB@,.10)', 'rgba(255,255,255,.12)'),
            ('rgba(@INK_RGB@,.07)', 'rgba(255,255,255,.10)'),
            ('rgba(@INK_RGB@,.35)', 'rgba(255,255,255,.40)'),
            ('rgba(@INK_RGB@,.42)', 'rgba(255,255,255,.45)'),
            ('rgba(@INK_RGB@,.45)', 'rgba(255,255,255,.48)'),
            ('rgba(@INK_RGB@,.18)', 'rgba(255,255,255,.20)'),
            ('rgba(@INK_RGB@,.22)', 'rgba(255,255,255,.24)'),
            ('rgba(@INK_RGB@,.25)', 'rgba(255,255,255,.28)'),
            ('background:#fff', 'background:@ESC@'),
            ('background:#FFFFFF', 'background:@ESC@'),
            ('background:#FFF', 'background:@ESC@'),
            ('background:@V_FUNDO1@', 'background:rgba(@V_RGB@,.16)'),
            ('background:@V_FUNDO2@', 'background:rgba(@V_RGB@,.10)'),
            ('background:#FFF9FC', 'background:rgba(255,64,64,.07)'),
            ('background:#FFF7F7', 'background:rgba(255,64,64,.07)'),
            ('background:#F7FFFB', 'background:rgba(91,252,175,.07)'),
            ('stroke="@INK@"', 'stroke="@SOFT@"'),
            ('fill="@INK@"', 'fill="@SOFT@"'),
            # texto escrito explicitamente em cor escura precisa clarear,
            # senão some no fundo novo — foi o bug do bloco "sistema"
            ('color:#111', 'color:@SOFT@'),
            ('color:@INK@', 'color:@SOFT@'),
            ('color:@INK@', 'color:@SOFT@'),
            ('color:@INK@', 'color:@SOFT@'),
            ('color:@V_TXT_ESC@', 'color:@V_TXT_CLA@'),   # chip primária escura → primária clara
            ('@BAR_CLA@', '@BAR_ESC@'),
            ('rgba(@INK_RGB@,.22)', 'rgba(@SOFT_RGB@,.30)'),  # silhueta clara
            ('rgba(@INK_RGB@,.42)', 'rgba(@SOFT_RGB@,.52)'),
            ('rgba(@INK_RGB@,.78)', 'rgba(@SOFT_RGB@,.80)'),
            ('background:@V_FUNDO2@', 'background:@ESC@'),
            ('@CINZA_TXT@', '@CINZA_CLA@'),               # rótulo de aresta
            ('stroke="@LINHA@"', 'stroke="rgba(@LAV_RGB@,.45)"'),
            ('fill="#FFF"', 'fill="@ESC@"'),    # pílula de rótulo em diagrama
            ('fill="#FFFFFF" stroke="#000"', 'fill="@ESC@" stroke="@SOFT@"'),
            ('@V_MED@', '@LAV@'), ('@CINZA_CLA@', '@CINZA_ESC@'),
            ('rgba(@INK_RGB@,.13)', 'rgba(@SOFT_RGB@,.16)'),
            ('rgba(@INK_RGB@,.30)', 'rgba(@SOFT_RGB@,.32)'),
            # formas curtas: CSS aceita .3 e .30, e sem par explícito o texto
            # fica preto sobre preto no tema escuro
            ('rgba(@INK_RGB@,.3)', 'rgba(@SOFT_RGB@,.32)'),
            ('rgba(@INK_RGB@,.32)', 'rgba(@SOFT_RGB@,.34)'),
            ('rgba(@INK_RGB@,.5)', 'rgba(@SOFT_RGB@,.5)'),
            ('rgba(@INK_RGB@,.68)', 'rgba(@SOFT_RGB@,.66)'),
            ('rgba(@INK_RGB@,.72)', 'rgba(@SOFT_RGB@,.70)'),
            ('rgba(@INK_RGB@,.55)', 'rgba(@SOFT_RGB@,.55)'),
            ('rgba(@INK_RGB@,.62)', 'rgba(@SOFT_RGB@,.62)'),
            ('rgba(@INK_RGB@,.70)', 'rgba(@SOFT_RGB@,.68)'),
            ('rgba(@INK_RGB@,.16)', 'rgba(@SOFT_RGB@,.18)'),
            ('rgba(@INK_RGB@,.20)', 'rgba(@SOFT_RGB@,.22)'),
            ('rgba(@INK_RGB@,.05)', 'rgba(@SOFT_RGB@,.06)'),
            ('rgba(@INK_RGB@,.03)', 'rgba(@SOFT_RGB@,.04)'),
            ('box-shadow:0 4px 16px rgba(@INK_RGB@,.08)', 'box-shadow:0 4px 18px rgba(0,0,0,.5)'),
            ('box-shadow:0 6px 20px rgba(@INK_RGB@,.10)', 'box-shadow:0 6px 22px rgba(0,0,0,.55)'),
            ('box-shadow:0 4px 14px rgba(@INK_RGB@,.07)', 'box-shadow:0 4px 16px rgba(0,0,0,.5)'),
            ('fill="#DAFF8D"', 'fill="#DAFF8D"'),
            (BOM, BOMG), (ANDAMENTO, ANDAMENTOG), (ALERTA, ALERTAG),
            (RUIM, RUIMG), (CRITICO, CRITICOG), (NULO, NULOG),
            (CYAN, CYANG), (PINK, PINKG),
        ]

    for de, para in pares:
        de, para = _tk(de), _tk(para)
        # Uma cor hex curta é prefixo da longa: trocar 'background:#000' por
        # 'background:#FFF' transformaria '#000000' em '#FFF000' (amarelo).
        # Quando o padrão termina em hex, exige-se que o original acabe ali.
        if re.search(r"#[0-9A-Fa-f]{3,6}$", de):
            # lambda para o texto de troca entrar literal, sem \g nem \1
            html = re.sub(re.escape(de) + r"(?![0-9A-Fa-f])", lambda _m, p=para: p, html)
        else:
            html = html.replace(de, para)
    return html


def render(pecas, nome_saida: str, out_dir: str = ".", export_png: bool = True):
    """Monta o HTML e (opcionalmente) exporta um PNG 1080×1350 por peça.

    Retorna a lista de caminhos gerados. O PNG é recortado do screenshot da
    página inteira — por isso a geometria (padding 40, gap 48) precisa bater
    com o CSS acima.
    """
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    html_path = out / f"{nome_saida}.html"
    html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head>"
            f"<body>{''.join(pecas)}</body></html>")
    html_path.write_text(html, encoding="utf-8")
    if not export_png:
        return [html_path]

    n = len(pecas)
    altura = 40 * 2 + n * 1350 + (n - 1) * 48
    shot = out / f"_{nome_saida}_full.png"
    if not Path(CHROME).exists():
        raise FileNotFoundError(f"Chrome não encontrado em {CHROME}. Ajuste a constante CHROME.")
    r = subprocess.run([CHROME, "--headless", "--disable-gpu", "--virtual-time-budget=3000",
                        f"--screenshot={shot}", f"--window-size=1160,{altura}", "--hide-scrollbars",
                        f"file://{html_path.resolve()}"],
                       capture_output=True, check=False)
    # O Chrome headless costuma sair 0 mesmo falhando — o que vale é o arquivo existir.
    if not shot.exists():
        raise RuntimeError(
            f"Chrome não gerou o screenshot (exit {r.returncode}).\n"
            f"stderr: {r.stderr.decode(errors='replace')[-600:]}\n"
            f"O HTML está em {html_path} — abra no navegador para investigar.")
    try:
        from PIL import Image
    except ImportError:
        print("Pillow não instalado — só o HTML foi gerado. `pip3 install Pillow` para exportar PNG.")
        return [html_path]

    im = Image.open(shot)
    saidas = [html_path]
    for i in range(n):
        y = 40 + i * (1350 + 48)
        p = out / (f"{nome_saida}.png" if n == 1 else f"{nome_saida}_{i+1}.png")
        im.crop((40, y, 40 + 1080, y + 1350)).save(p)
        saidas.append(p)
    shot.unlink(missing_ok=True)
    return saidas


if __name__ == "__main__":
    print(f"{len(GEOM)} ícones disponíveis:\n")
    nomes = sorted(GEOM)
    for i in range(0, len(nomes), 5):
        print("  " + "  ".join(f"{n:<22}" for n in nomes[i:i+5]))
