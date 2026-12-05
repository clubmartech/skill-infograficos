# Estilo editorial

Um registro visual diferente do resto da skill: **muito respiro, tipografia grande, geometria de linha fina, quase nenhuma cor**. Inspirado em cartazes de design gráfico — funciona para conteúdo de tese, provocação e reflexão, não para conteúdo de referência.

**Quando usar:** o conteúdo é uma ideia só, forte, que merece ocupar a peça inteira. Se você tem uma lista, use os arquétipos normais — este estilo não comporta densidade.

---

## O que muda em relação ao resto da skill

| | Estilo padrão | Estilo editorial |
|---|---|---|
| **Densidade** | alta — a peça ensina | baixa — a peça afirma |
| **Cor** | primária + até 3 de codificação | quase monocromático; primária só em acento |
| **Tipografia** | 70px no título, hierarquia por peso | 60–82px, contraste **300 × 600** na mesma frase |
| **Geometria** | cartões preenchidos, bordas 16px | linhas de 1,5px, círculos vazados, sem preenchimento |
| **Cabeçalho** | barra na primária + título | linha de metadados em caixa alta nas extremidades |

**O contraste 300 × 600 é a assinatura do registro.** Uma frase onde metade é `font-weight:300` e metade é `800` cria a mesma tensão que uma serifa criaria — sem quebrar a regra de fonte única da marca (a fonte da marca para tudo).

```html
<div style="font-size:60px;line-height:1.12;letter-spacing:-1.4px;font-weight:300">
  a diferença entre<br>
  <span style="font-weight:600">sorte e estratégia</span><br>
  é conseguir repetir<br>
  <span style="font-weight:600">de propósito.</span></div>
```

## Cabeçalho e rodapé editoriais

Substituem `head()`/`foot()`. São linhas de metadados nas extremidades, em caixa alta e baixa opacidade — a moldura que faz a peça parecer um cartaz.

```python
EXTRA = """
.edhead{display:flex;justify-content:space-between;align-items:baseline;
        font-size:15px;letter-spacing:2px;text-transform:uppercase;font-weight:600;
        padding-bottom:18px;margin-bottom:auto}
.edfoot{display:flex;justify-content:space-between;align-items:flex-end;
        font-size:15px;letter-spacing:2px;text-transform:uppercase;font-weight:600;
        margin-top:auto;padding-top:22px}
"""
import base as _b
_b.CSS = _b.CSS + EXTRA   # ANTES de montar as peças — o CSS é lido no render
```

**Erro fácil:** injetar `EXTRA` depois de construir as peças. O `render()` lê `CSS` no momento da chamada, mas as peças já foram montadas — funciona, mas se você usar `CSS` dentro de uma f-string da peça, pega a versão antiga. Injete logo após os imports.

Como não há logo nesse rodapé, a assinatura vai no texto: `nome da marca · slogan` (de `marca.nome` e do guia de marca).

---

## 1. Diagrama de conjuntos de duas metades

**Quando usar:** duas competências, forças ou dimensões que só funcionam juntas.

Dois círculos vazados que se cruzam, com marcações radiais tipo mostrador de relógio:

```python
cx1, cx2, cy, R = 290, 662, 250, 236
ticks = ""
for cx in (cx1, cx2):
    for a in range(0, 360, 30):
        r = math.radians(a)
        x1, y1 = cx + R*math.cos(r), cy + R*math.sin(r)
        x2, y2 = cx + (R-20)*math.cos(r), cy + (R-20)*math.sin(r)
        ticks += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="rgba({SOFT_RGB},.30)" stroke-width="1.5"/>'
```

**Composição abaixo do diagrama:** coluna estreita de texto explicativo à esquerda (288px) + título grande à direita. É a estrutura que dá o ar de cartaz.

**Distância entre centros = 1,58 × raio** produz a interseção certa: visível, mas sem engolir os rótulos.

---

## 2. Citação editorial

**Quando usar:** uma tese que se sustenta sozinha. A peça mais simples de fazer e a mais difícil de escrever — o texto carrega tudo.

**Três zonas:** coluna de apoio (300px, texto pequeno em opacidade .62) · frase grande (60px, contraste 300/600) · bloco de imagem ou diagrama de linha.

O bloco inferior com `border:1.5px solid` e um desenho de linha simples dentro é o que equilibra o peso do texto. Um funil, uma forma geométrica, um objeto — desenhado em SVG com traço de 2px, nunca ilustração.

---

## 3. Contraste de padrão

**Quando usar:** mostrar que duas coisas com a mesma aparência produzem resultados diferentes. Previsível × imprevisível, consistente × errático.

Duas fileiras de formas geométricas com valores embaixo:

```python
def linha(shapes, labels, cor):
    # shapes: "sq" quadrado · "ci" círculo · "tr" triângulo · "hx" hexágono
    for i, (kind, val) in enumerate(zip(shapes, labels)):
        x = 30 + i*126
        ...
    return f'<svg width="{W_IN}" height="134"><line x1="24" y1="94" x2="{W_IN-24}" y2="94" stroke="rgba({INK_RGB},.18)"/>{sw}</svg>'

linha(["sq"]*7, ["10","20","30","40","50","60","70"], INK)            # regular
linha(["sq","ci","tr","hx","ci","sq","tr"], ["10","60","15","25","90","05","75"], V)  # irregular
```

**A régua horizontal sob as formas** transforma decoração em dado — sem ela as formas parecem enfeite.

---

## 4. Curva em U

**Quando usar:** processo que piora antes de melhorar. Projetos, aprendizado, migrações — qualquer coisa com "vale da desilusão".

```python
Wc, Hc = 952, 700
pts = [(40,120),(190,120),(320,290),(476,460),(632,290),(762,120),(912,120)]
poly = " ".join(f"{x},{y}" for x, y in pts)

# hachura diagonal de fundo, bem sutil
hatch = "".join(f'<line x1="{i*26-560}" y1="0" x2="{i*26}" y2="{Hc}" stroke="rgba({SOFT_RGB},.055)" stroke-width="1"/>'
                for i in range(0, 74))

# nós hexagonais nos vértices
nodes = "".join(f'<polygon points="{x},{y-11} {x+10},{y-5} {x+10},{y+5} {x},{y+11} {x-10},{y+5} {x-10},{y-5}" '
                f'fill="{INK}" stroke="{SOFT}" stroke-width="2"/>' for x, y in pts)
```

**Posicionamento dos rótulos — a armadilha:** rótulos nas descidas precisam ficar **fora** da curva (à esquerda na descida, à direita na subida), nunca "dentro" do V. Colocá-los dentro cruza a linha e fica ilegível.

```python
if pos == "above":   lx, ly, al = x-140, y-92, "center"
elif pos == "below": lx, ly, al = x-140, y+30, "center"
elif pos == "left":  lx, ly, al = x-300, y-30, "right"   # descida
else:                lx, ly, al = x+26,  y-30, "left"    # subida
```

**Régua numerada no rodapé** (01…07) mais três marcos em caixa alta (`começo · o vale · entrega`) fecham a peça.

---

## 5. Proporção visual

**Quando usar:** mostrar desproporção entre coisas que costumam ser tratadas como equivalentes. 1 × 3 × 17 comunica mais que "5%, 15%, 80%".

Duas linguagens sobrepostas: **fileira de silhuetas** (repetição = quantidade) e **barras de proporção** (largura via `flex`).

```python
cols = [("o que você<br><b>entregou</b>",     1,  "rgba({INK_RGB},.22)", 1),
        ("o que você<br><b>apresentou</b>",   3,  "rgba({INK_RGB},.42)", 3),
        ("como o cliente<br><b>se sentiu</b>", 17, INK,                17)]
# o span do flex é a própria quantidade — a barra herda a proporção sem cálculo
```

**A escala de opacidade** (.22 → .42 → 1) reforça a hierarquia: o item que importa é o único em preto pleno.

---

## 6. Anéis concêntricos

**Quando usar:** camadas de dentro para fora onde o núcleo determina tudo. Estratégia → execução, causa → sintoma.

```python
S = 830; C = S/2
aneis = [(C*0.30, "#EDE9FF", V, "icp"),
         (C*0.52, "#F5F2FF", V, "posicionamento"),
         (C*0.74, "#FAF8FF", LAV, "mensagem"),
         (C*0.96, "#FDFCFF", LAV, "orquestração")]
# desenhe do maior para o menor (reversed) — senão os externos cobrem os internos
for r, fill, stroke, _ in reversed(aneis):
    svg += f'<circle cx="{C}" cy="{C}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5" opacity=".9"/>'
```

**Duas armadilhas que custaram iterações:**

1. **Rótulos de camada empilhados no topo.** Colocar todos em `top:{C-r}` alinha os quatro na vertical e eles colidem. A solução é distribuí-los numa **diagonal** com linha-guia até o centro:

```python
ANG = math.radians(232)   # diagonal superior-esquerda
px, py = C + r*math.cos(ANG), C + r*math.sin(ANG)
guia += f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{C:.0f}" y2="{C:.0f}" stroke="rgba({V_RGB},.16)" stroke-width="1"/>'
```

2. **Chips por cima dos rótulos.** Distribua os chips só no arco que sobra, evitando a faixa da diagonal:

```python
ang = math.radians(-58 + i*(292/n))   # 292° de arco útil, não 360°
```

**O anel interno em preto** (não a primária) marca que ali está a causa — os demais são consequência.

---

## Escolha rápida

| A peça é… | Formato |
|---|---|
| duas metades que se completam | **1. Diagrama de conjuntos** |
| uma tese que se sustenta sozinha | **2. Citação** |
| regular × errático | **3. Contraste de padrão** |
| piora antes de melhorar | **4. Curva em U** |
| desproporção entre itens | **5. Proporção visual** |
| núcleo determina a periferia | **6. Anéis concêntricos** |
