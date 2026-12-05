# Diagramas — fluxo, ciclo e camadas

Layouts que mostram **relação entre componentes**, não lista de itens. São os mais trabalhosos e os que mais impressionam.

---

## 1. Fluxo — nós conectados por setas

**Quando usar:** um processo com etapas ligadas onde a *ligação* é a informação. Jornada de um lead, arquitetura de sistema, caminho de um dado.

### A regra que evita duas iterações de retrabalho

**Posicione os nós em grade fixa, nunca em coordenada livre.** Coordenada livre produz nós cortados na borda e rótulos sobrepostos — foi exatamente o que aconteceu nas duas primeiras versões da peça de fluxo.

```python
W, H = 952, 940          # W = 1080 - 2*64 (padding do card)
NW, NH = 200, 116        # tamanho do nó
COLX = [24, 378, 732]    # 3 colunas
ROWY = [10, 250, 490, 730]   # 4 linhas

nodes = {
  "anuncio": (COLX[0], ROWY[0], "mouse-pointer-click", "anúncio", "o clique acontece", V),
  "lp":      (COLX[0], ROWY[1], "globe", "landing page", "formulário enviado", V),
  "crm":     (COLX[0], ROWY[2], "database", "CRM", "lead criado", BLUE),
  # ...
}
```

### As três geometrias de aresta

A geometria vem da posição relativa dos nós — não escolha manualmente:

```python
def box(k):  x,y,*_ = nodes[k]; return x, y, x+NW, y+NH
def cx(k):   x,y,*_ = nodes[k]; return x+NW/2, y+NH/2

for a, b, estilo, rotulo, passo in edges:
    ax1,ay1,ax2,ay2 = box(a); bx1,by1,bx2,by2 = box(b)
    acx,acy = cx(a); bcx,bcy = cx(b)

    if abs(acx-bcx) < 30:            # VERTICAL — reta entre bordas topo/base
        sy = ay2 if bcy > acy else ay1
        ey = by1 if bcy > acy else by2
        d = f"M {acx} {sy} L {acx} {ey}"
        mx, my = acx, (sy+ey)/2
    elif abs(acy-bcy) < 30:          # HORIZONTAL — reta entre bordas laterais
        sx = ax2 if bcx > acx else ax1
        ex = bx1 if bcx > acx else bx2
        d = f"M {sx} {acy} L {ex} {acy}"
        mx, my = (sx+ex)/2, acy
    else:                            # DIAGONAL — curva cúbica
        sx = ax2 if bcx > acx else ax1
        ex = bx1 if bcx > acx else bx2
        mid = (sx+ex)/2
        d = f"M {sx} {acy} C {mid} {acy}, {mid} {bcy}, {ex} {bcy}"
        mx, my = mid, (acy+bcy)/2
```

O ponto crítico: as arestas partem das **bordas** dos nós (`ax2`, `by1`), nunca do centro — senão a seta passa por dentro da caixa.

### Dois estilos com significado

| Estilo | Traço | Cor | Significa |
|---|---|---|---|
| Contínuo | 2,5px | `V_MED` (primária clareada) | caminho principal, síncrono |
| Tracejado | 2,5px `8 8` | `CINZA_CLA` (cinza neutro) | assíncrono, secundário, retorno |

Marcadores de seta separados para cada cor:

```python
defs = f"""<defs>
  <marker id="ar" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">
    <path d="M0,0 L9,4.5 L0,9 z" fill="{V_MED}"/></marker>
  <marker id="arD" markerWidth="9" markerHeight="9" refX="7.5" refY="4.5" orient="auto">
    <path d="M0,0 L9,4.5 L0,9 z" fill="{CINZA_CLA}"/></marker>
</defs>"""
```

### Rótulos e numerais sem colisão

O numeral de sequência fica no meio da aresta. **Quando a aresta também tem rótulo**, o numeral vai colado à esquerda da pílula e a pílula desloca para a direita — senão eles se sobrepõem:

```python
wpx = 0
if rotulo:
    wpx = 10*len(rotulo) + 24
    shift = 24 if passo else 0
    labels.append(f'''<g transform="translate({mx+shift},{my})">
      <rect x="{-wpx/2}" y="-16" width="{wpx}" height="32" rx="8" fill="#FFF" stroke="{LINHA}"/>
      <text x="0" y="6" text-anchor="middle" font-family="{FONTE}" font-size="16"
            font-weight="600" fill="{CINZA_TXT}">{rotulo}</text></g>''')
if passo:
    sx_ = mx - (wpx/2 + 2) if rotulo else mx
    steps.append((sx_, my, passo))
```

O numeral leva **halo branco** (`box-shadow: 0 0 0 4px #fff`) para se destacar da linha que passa por baixo.

### O nó

```python
f"""<div style="position:absolute;left:{x}px;top:{y}px;width:{NW}px;height:{NH}px;
background:#fff;border:2px solid {col};border-radius:16px;display:flex;flex-direction:column;
align-items:center;justify-content:center;gap:6px;box-shadow:0 4px 16px rgba({INK_RGB},.08)">
{ico(icn,26,col)}<div class="nlbl">{lbl}</div><div class="nsub">{sub}</div></div>"""
```

**Aqui o ícone usa `col`, a cor semântica do nó — não as três cores de marca.** Diagrama é a exceção à regra de cor de ícone: dentro do nó, a cor identifica o tipo de componente e casa com a borda. O ícone não está rotulando um texto ao lado, está compondo um objeto.

O SVG das arestas fica em `position:absolute;inset:0` **atrás** dos nós HTML — assim as setas passam por baixo das caixas naturalmente.

### Legenda

Sempre inclua, no rodapé da área do diagrama:

```html
<div style="display:flex;gap:30px;align-items:center;margin-top:auto;padding-top:18px">
  <div style="display:flex;align-items:center;gap:10px">
    <div style="width:30px;height:3px;background:{V_MED};border-radius:2px"></div>
    <span class="body" style="font-size:18px;opacity:.6">caminho principal</span></div>
  <div style="display:flex;align-items:center;gap:10px">
    <div style="width:30px;height:3px;background:repeating-linear-gradient(90deg,{CINZA_CLA} 0 7px,transparent 7px 14px)"></div>
    <span class="body" style="font-size:18px;opacity:.6">assíncrono</span></div>
</div>
```

---

## 2. Ciclo — processo que se repete

**Quando usar:** etapas que voltam ao início. CRO, ciclo de vida, loop de melhoria.

**Trigonometria do posicionamento** — nós distribuídos em círculo, arcos entre eles:

```python
import math
S = 820; C = S/2; R = 278      # S = tamanho da área, R = raio dos nós
steps = [("observar", "dado mostra o atrito", "eye", V), ...]
n = len(steps)

for i, (titulo, sub, icn, col) in enumerate(steps):
    ang = -90 + i*360/n              # começa no topo
    rad = math.radians(ang)
    x = C + R*math.cos(rad)
    y = C + R*math.sin(rad)
    # nó de 232×148 centrado em (x,y) → left = x-116, top = y-74

    # arco até o próximo nó, com folga de 23° em cada ponta
    a1 = math.radians(ang + 23)
    a2 = math.radians(ang + 360/n - 23)
    x1, y1 = C + R*1.02*math.cos(a1), C + R*1.02*math.sin(a1)
    x2, y2 = C + R*1.02*math.cos(a2), C + R*1.02*math.sin(a2)
    arcs += f'<path d="M {x1} {y1} A {R*1.02} {R*1.02} 0 0 1 {x2} {y2}" fill="none" stroke="#3A3357" stroke-width="2.5" marker-end="url(#am)"/>'
```

**A folga de 23°** em cada ponta do arco é o que impede a seta de entrar por baixo do nó.

**O centro carrega a informação-síntese** — um círculo tracejado com o tempo de ciclo, a quantidade, o nome do loop:

```python
f'''<circle cx="{C}" cy="{C}" r="118" fill="none" stroke="rgba({V_RGB},.22)"
    stroke-width="1.5" stroke-dasharray="5 6"/>
<text x="{C}" y="{C-8}" text-anchor="middle" font-family="{FONTE}" font-size="38"
      font-weight="600" fill="{V}">1 ciclo</text>
<text x="{C}" y="{C+26}" text-anchor="middle" font-family="{FONTE}" font-size="21"
      fill="rgba({SOFT_RGB},.5)">2 a 4 semanas</text>'''
```

**Calibragem de tamanho:** o ciclo deve ocupar a área toda, mas os nós de baixo não podem colidir com os cartões do rodapé. Com 3 cartões de rodapé, `S=820 / R=278` é o equilíbrio. Se aumentar o raio, reduza os cartões — e vice-versa.

---

## 3. Camadas — stack empilhada

**Quando usar:** níveis com relação de dependência ou fluxo de cima para baixo. Stack de martech, camadas de arquitetura, hierarquia.

O mais simples dos três diagramas e um dos mais úteis.

```python
layers = [("canais", "onde o público encontra você",
           ["site","e-mail","social","mídia paga","WhatsApp"], V, "globe"), ...]

rows = ""
for i, (nome, sub, itens, col, icn) in enumerate(layers):
    chips = "".join(f'''<span style="background:rgba(0,0,0,.045);border:1px solid rgba(0,0,0,.09);
             border-radius:999px;padding:7px 15px;font-size:17px;font-weight:500">{x}</span>'''
             for x in itens)
    rows += f"""<div style="display:flex;gap:20px;align-items:center;background:#fff;
      border:1px solid rgba(0,0,0,.09);border-left:6px solid {col};border-radius:12px;
      padding:20px 24px;flex:1">
      <div style="width:52px;height:52px;border-radius:13px;background:{col}1F;
           display:grid;place-items:center;flex-shrink:0">{ico(icn,26,V)}</div>
      <div style="flex:1;min-width:0">
        <div style="display:flex;align-items:baseline;gap:12px;margin-bottom:9px">
          <div style="font-size:25px;font-weight:600;letter-spacing:-.4px">{nome}</div>
          <div class="body" style="font-size:17px;opacity:.5">{sub}</div></div>
        <div style="display:flex;flex-wrap:wrap;gap:8px">{chips}</div></div></div>"""
    if i < len(layers) - 1:
        rows += f'<div style="display:flex;justify-content:center;padding:3px 0">{ico("arrow-down",22,"#B9B3D6")}</div>'
```

**Detalhes que importam:**
- `border-left:6px solid` na cor da camada — é o identificador visual
- **O ícone usa a cor primária (`V`), não a cor da camada.** Aqui ele rotula o nome da camada ao lado, então vale a regra geral de ícone: branco, preto ou primária. Quem carrega a cor semântica são a borda esquerda e o fundo do quadrado
- `{col}1F` no fundo do ícone: hex de 8 dígitos = cor + alpha (~12%). Truque útil para derivar o fundo da própria cor sem calcular
- `flex:1` em cada camada distribui a altura igualmente
- A seta entre camadas indica direção do fluxo, não é decoração

**Feche com o insight**, não com um resumo. A peça de camadas fecha com: *"a maioria das dores de martech não está dentro de uma camada — está na passagem entre elas."*
