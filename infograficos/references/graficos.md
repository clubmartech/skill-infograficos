# Gráficos em SVG puro

Três formas cobrem quase toda necessidade de dado numérico em peça educativa. Todas em SVG escrito à mão — **não use biblioteca de gráfico**: o volume de dados é pequeno, o controle estético precisa ser total, e uma lib traria estilos que brigam com o sistema.

Funcionam melhor em **fundo escuro**, onde as cores neon da camada 3 ganham contraste.

---

## A regra de cor dos gráficos

**Cada série usa uma cor da camada 3, e a legenda repete exatamente a mesma cor, na mesma ordem.** Isso permite ler o gráfico sem voltar à legenda. Reordenar a legenda ou usar tons aproximados quebra a leitura.

No escuro use os tons puros da escala semântica: `MINTG #5BFCAF`, `PINKG #FC7EBB`, `CORALG #FE766D`, `LAV` (primária clareada da marca), `BLUE #0D81FF`, `CYANG #7CDEF8`.

**Nunca invente um tom para "combinar".** Se precisa de uma quarta série, use uma cor de apoio (`cores.apoio` do `marca.json`, ou fúcsia `#FF3A90` / periwinkle `#94ABFF` quando a marca não define apoio).

---

## 1. Área com gradiente

**Quando usar:** uma variável ao longo de um eixo contínuo — tempo, custo, tamanho. Mostra tendência, não valores exatos.

```python
pts = [(0,92),(1,90),(2,86),(3,79),(4,68),(5,55),(6,44),(7,36),(8,31),(9,28)]
W, Hh = 896, 300     # W = largura interna do card (952 - 2*28 de padding)

def px(i): return 8 + i*(W-30)/9
def py(v): return Hh - 24 - (v/100)*(Hh-44)

linha = " ".join(f"{px(i)},{py(v)}" for i, v in pts)
area  = (f"M {px(0)},{Hh-24} L " + " L ".join(f"{px(i)},{py(v)}" for i, v in pts)
         + f" L {px(9)},{Hh-24} Z")
grid  = "".join(f'<line x1="8" y1="{py(v)}" x2="{W-8}" y2="{py(v)}" '
                f'stroke="rgba(255,255,255,.10)" stroke-width="1"/>' for v in (25,50,75,100))

chart = f"""<svg width="{W}" height="{Hh}" xmlns="http://www.w3.org/2000/svg">
  <defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FC7EBB" stop-opacity=".45"/>
    <stop offset="1" stop-color="#FC7EBB" stop-opacity="0"/>
  </linearGradient></defs>
  {grid}
  <path d="{area}" fill="url(#g1)"/>
  <polyline points="{linha}" fill="none" stroke="#FC7EBB" stroke-width="3.5"
            stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="{px(9)}" cy="{py(28)}" r="7" fill="#FC7EBB" stroke="#000" stroke-width="3"/>
  <text x="8" y="{Hh-4}" font-family="{FONTE}" font-size="14" fill="rgba(255,255,255,.45)">0s</text>
  <text x="{W-38}" y="{Hh-4}" font-family="{FONTE}" font-size="14" fill="rgba(255,255,255,.45)">4,5s</text>
</svg>"""
```

**Detalhes que importam:**
- **`W` = largura interna do card.** Gráfico estreito dentro de card largo é o erro mais visível — sobra lateral parece bug
- **Ponto final destacado** com anel na cor do fundo (`stroke="#000" stroke-width="3"`) — marca onde a história termina
- Grade a 10% de opacidade: dá referência sem competir
- Só dois rótulos de eixo (início e fim). O gráfico mostra tendência; quem quer número exato lê o destaque numérico ao lado do título

**Emparelhe com o número-chave** no cabeçalho do card:

```html
<div style="text-align:right">
  <div style="font-size:40px;font-weight:600;letter-spacing:-1px;color:#FC7EBB;line-height:1">−72%</div>
  <div class="body" style="font-size:16px;opacity:.5">aos 4,5 segundos</div>
</div>
```

---

## 2. Barras horizontais

**Quando usar:** comparar N categorias por uma métrica. Nomes longos cabem à esquerda — por isso horizontal, não vertical.

```python
bars = [("servidor",412,BLUE), ("javascript",680,PINKG), ("imagens",520,MINTG),
        ("fontes",180,LAV), ("terceiros",940,CORALG)]
mx = 1000; BW = 418; BH = 290

brs = ""
for i, (nome, v, c) in enumerate(bars):
    y = i*55 + 10
    w = (v/mx)*(BW-196)          # 196 = espaço do rótulo + espaço do valor
    brs += f"""<text x="0" y="{y+18}" font-family="{FONTE}" font-size="17"
      font-weight="500" fill="rgba(255,255,255,.72)">{nome}</text>
      <rect x="112" y="{y+5}" width="{w}" height="24" rx="6" fill="{c}"/>
      <text x="{112+w+10}" y="{y+22}" font-family="{FONTE}" font-size="15"
            font-weight="600" fill="{c}">{v}ms</text>"""

chart = f'<svg width="{BW}" height="{BH}" xmlns="http://www.w3.org/2000/svg">{brs}</svg>'
```

**Detalhes que importam:**
- **Reserve espaço para o valor no fim da barra.** O `-196` no cálculo da largura existe para isso — sem ele o maior valor fica cortado na borda do SVG. Foi um bug real
- Coluna de rótulo em posição fixa (`x=112`) alinha todas as barras
- **Valor na mesma cor da barra** — dispensa eixo e escala
- Ordenar por valor não é obrigatório: se a ordem tem significado (etapas de um processo), mantenha a ordem lógica

---

## 3. Donut

**Quando usar:** composição de um todo em 3–5 partes. Acima de 5 fatias vira ilegível — use barras.

```python
import math
seg = [("scripts",44,PINKG), ("imagens",31,MINTG), ("css",14,LAV), ("html",11,BLUE)]
r = 80; cxy = 104
circ = 2*math.pi*r
off = 0; arcs = ""

for nome, v, c in seg:
    ln = circ * v/100
    arcs += (f'<circle cx="{cxy}" cy="{cxy}" r="{r}" fill="none" stroke="{c}" stroke-width="32" '
             f'stroke-dasharray="{ln-3} {circ-ln+3}" stroke-dashoffset="{-off}" '
             f'transform="rotate(-90 {cxy} {cxy})"/>')
    off += ln

donut = f"""<svg width="208" height="208" xmlns="http://www.w3.org/2000/svg">{arcs}
  <text x="{cxy}" y="{cxy-3}" text-anchor="middle" font-family="{FONTE}" font-size="36"
        font-weight="600" fill="#fff">2,4</text>
  <text x="{cxy}" y="{cxy+24}" text-anchor="middle" font-family="{FONTE}" font-size="17"
        fill="rgba(255,255,255,.5)">MB</text></svg>"""
```

**Como funciona:** cada fatia é um círculo completo com `stroke-dasharray` recortando só o arco desejado, e `stroke-dashoffset` acumulado empurrando para a posição. `rotate(-90)` faz começar no topo em vez de às 3 horas.

**Detalhes que importam:**
- **O `-3` no dasharray** cria o vão entre fatias. Sem ele as cores encostam e a leitura piora
- **O centro carrega o total** — é o que transforma "percentuais" em "percentuais de quanto"
- Legenda em lista vertical ao lado ou abaixo, com quadradinho da cor, nome e valor em `tabular-nums`:

```python
leg = "".join(f'''<div style="display:flex;align-items:center;gap:10px;margin-bottom:14px">
  <span style="width:13px;height:13px;border-radius:3px;background:{c}"></span>
  <span class="body" style="font-size:20px;opacity:.75">{n}</span>
  <b style="margin-left:auto;font-size:20px;font-variant-numeric:tabular-nums">{v}%</b>
</div>''' for n, v, c in seg)
```

`font-variant-numeric: tabular-nums` alinha os dígitos em coluna — sem isso os percentuais dançam.

---

## Legendas e fluxo proporcional — revisão de 25/10/2026

**Legendas:** posicionar abaixo ou à direita, fora da área de dados. Reservar a margem no layout antes de renderizar; não corrigir uma colisão colocando a legenda sobre outra série. Preservar chave de cor, nome, unidade e legibilidade. Conferir o arquivo final em tamanho de leitura; valores ligados às marcas e rótulos de eixo não substituem a legenda.

**Fluxo proporcional de apresentação (faixas entre nós):** organizar nós retangulares em estágios da esquerda para a direita, com faixas contínuas e curvas suaves. A largura de toda faixa segue uma única escala de volume; cada nó deve conciliar entradas, saídas e eventual saldo explicitado. Mostrar valores junto aos nós, rótulos fora das faixas e respiro entre ramos. Não usar um diagrama compacto em U, setas decorativas ou espessura arbitrária como substituto. Não copiar números ou marcas de referências externas.

Exemplo com dados simulados identificados: 60 + 40 = 100 contatos, divididos em 60 resolvidos e 40 encaminhados; encaminhamentos 25 + 15 = 40. Os números são só de demonstração, sem constituir fonte de dados. 

## Composição da peça de gráficos

O layout que funciona: **um gráfico grande no topo** (a história principal) e **dois menores lado a lado embaixo** (o detalhamento).

```python
f"""<div class="main" style="gap:22px">
  <div style="border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:26px 28px;
       flex:1;display:flex;flex-direction:column;justify-content:center">
    ... gráfico de área ...
  </div>
  <div style="display:grid;grid-template-columns:1.05fr .95fr;gap:22px;flex:1">
    ... barras ... donut ...
  </div>
</div>"""
```

O `flex:1` nos dois blocos e o `justify-content:center` no primeiro é o que **elimina a sobra vertical** — o gráfico cresce para ocupar a altura disponível.
