# Formatos editoriais

Seis layouts derivados de infográficos que circulam bem em LinkedIn e Instagram. Diferente dos arquétipos de `arquetipos.md` (que organizam informação técnica), estes são construídos para **parar o scroll e provocar identificação** — o conteúdo é diagnóstico, temporal ou comparativo.

Todos assumem `from base import head, foot, ico, V, LAV, MINT, MINTG, PINK, PINKG, CORAL, CORALG, BLUE`.

---

## 1. Lista numerada com barra lateral

**Quando usar:** N sintomas, sinais ou erros que o leitor reconhece em si. É o formato de maior identificação — funciona porque o leitor vai marcando mentalmente quais se aplicam.

**Fundo escuro**, uma cor por linha, numeral gigante em opacidade baixa à direita.

```python
itens = [("triangle-alert", "a base não é sua",
          "você aluga audiência de uma plataforma que pode mudar o alcance amanhã", PINKG), ...]

for i, (icn, titulo, desc, cor) in enumerate(itens, 1):
    linhas += f"""<div style="display:flex;align-items:stretch;gap:0;flex:1;min-height:0">
      <div style="width:6px;background:{cor};border-radius:3px 0 0 3px;flex-shrink:0"></div>
      <div style="flex:1;background:rgba(255,255,255,.035);border:1px solid rgba(255,255,255,.10);
           border-left:none;border-radius:0 14px 14px 0;padding:20px 26px;display:flex;
           align-items:center;gap:22px">
        <div style="width:52px;height:52px;border-radius:14px;background:rgba(255,255,255,.06);
             display:grid;place-items:center;flex-shrink:0">{ico(icn, 26, "#FFFFFF")}</div>
        <div style="flex:1;min-width:0">
          <div style="font-size:27px;font-weight:600;color:{cor};margin-bottom:5px">{titulo}</div>
          <div class="body" style="font-size:19px;opacity:.66;line-height:1.35">{desc}</div></div>
        <div style="font-size:52px;font-weight:600;color:{cor};opacity:.22;
             letter-spacing:-2px;flex-shrink:0;line-height:1">{i:02d}</div>
      </div></div>"""
```

**Detalhes:**
- A **barra lateral colorida** é grudada no cartão (`border-left:none` no cartão, raio só à direita) — dá o efeito de aba
- **Numeral a 22% de opacidade** — é ritmo visual, não informação
- Ícone **branco** (regra geral de ícone rotulando texto); a cor semântica está na barra e no título
- 6 itens é o máximo confortável; 8 já aperta

**Abertura em destaque:** uma frase-tese num bloco na cor primária antes da lista prepara a leitura e evita que a peça comece fria.

---

## 2. Faixas empilhadas com chips

**Quando usar:** etapas de um processo onde cada uma tem várias ferramentas ou componentes. Funciona como um "mapa da operação".

Estrutura de cada faixa: **numeral grande | divisor | nome + chips | nota à direita**.

```python
chips = "".join(f"""<div style="display:flex;align-items:center;gap:9px;background:#fff;
  border:1px solid rgba(0,0,0,.09);border-radius:999px;padding:9px 17px 9px 12px">
  {ico(i, 20, V)}<span style="font-size:18px;font-weight:500">{t}</span></div>""" for i, t in ferramentas)

f"""<div style="display:flex;gap:24px;align-items:center;border:1px solid rgba(0,0,0,.10);
  border-left:7px solid {cor};border-radius:14px;padding:22px 26px;flex:1;background:#fff">
  <div style="width:74px;flex-shrink:0;text-align:center">
    <div style="font-size:44px;font-weight:600;color:{cor};line-height:1">{num}</div>
    <div style="font-size:14px;font-weight:600;letter-spacing:1.5px;text-transform:uppercase;
         opacity:.35;margin-top:4px">etapa</div></div>
  <div style="width:1px;align-self:stretch;background:rgba(0,0,0,.09);flex-shrink:0"></div>
  <div style="flex:1;min-width:0"> ... nome + chips ... </div>
  <div style="width:172px;flex-shrink:0;text-align:right">
    <div class="body" style="font-size:17px;color:{cor};font-weight:600">{nota}</div></div>
</div>"""
```

**Limite que custou uma iteração: 3 chips por faixa.** Com 4, eles quebram para uma segunda linha e desalinham as faixas entre si. Se precisar de mais, encurte os rótulos (`busca orgânica` → `orgânico`).

**A coluna de nota à direita** é o que eleva o formato — ela dá a leitura estratégica que os chips sozinhos não dão ("o custo aqui é de aquisição").

---

## 3. Timeline serpenteante

**Quando usar:** processo que leva tempo e cujo resultado não é linear. Ideal para combater expectativa irreal — o formato *mostra* a demora.

**Geometria:** 3 colunas × 2 linhas, com o trilho em S ligando os seis marcos.

```python
Wc, Hc = 952, 1010
COLS = [140, Wc/2, Wc-140]
ROWS = [180, 760]
R = 70   # raio do círculo do marco

# trilho: linha superior → curva à direita → linha inferior (sentido invertido)
d  = f"M {pts[0][0]} {pts[0][1]} L {pts[2][0]} {pts[2][1]}"
d += f" C {pts[2][0]+120} {pts[2][1]}, {pts[3][0]+120} {pts[3][1]}, {pts[3][0]} {pts[3][1]}"
d += f" L {pts[5][0]} {pts[5][1]}"
paths = f'<path d="{d}" fill="none" stroke="rgba({INK_RGB},.13)" stroke-width="24" stroke-linecap="round"/>'
```

**Detalhes:**
- **Trilho grosso (24px) em cinza claro** atrás dos círculos — é caminho, não seta
- Marcos **de início e fim preenchidos** com a cor; os intermediários com fundo branco e borda colorida. Isso marca começo e chegada sem precisar de legenda
- **"DIA" acima do número**, não abaixo — abaixo o olho lê o rótulo antes do valor
- Rótulos de texto **acima** dos círculos na linha de cima, **abaixo** na linha de baixo (`ty = y - R - 56 if r == 0 else y + R + 20`)
- **O bloco central** entre as duas linhas carrega a tese da peça — é o espaço que a serpentina cria naturalmente, e desperdiçá-lo deixa a peça vazia no meio

---

## 4. Antes × depois (caos × sistema)

**Quando usar:** contrastar desorganização com método. O formato mais retórico do conjunto — ele *mostra* a diferença antes de explicá-la.

**Metade de cima:** bolhas tracejadas soltas, tamanhos e posições irregulares, sem conexão.
**Metade de baixo:** grade CSS onde tudo se encaixa.

```python
# CAOS — posições absolutas, altura FIXA no container
caos = [("promove esse<br>webinar?", 262, 92, 196),   # (texto, x, y, diâmetro)
        ("precisamos<br>de leads!", 486, 60, 168), ...]
# container: height:452px; flex-shrink:0; overflow:hidden

# SISTEMA — grade de 6 colunas; os spans devem SOMAR múltiplos de 6 por linha
sistema = [("estratégia", 2, V), ("conteúdo consistente", 3, V), ("captura", 1, BLUE),   # 6
           ("nutrição", 1, BLUE), ("crm", 1, BLUE), ("dados e atribuição", 4, MINT),      # 6
           ("backlog de testes", 4, MINT), ("kpi", 2, MINT)]                              # 6
```

**Duas armadilhas:**
1. **Bolhas vazam do container.** Com `flex:1` a altura é imprevisível e as bolhas passam por cima do título. Fixe `height` e use `overflow:hidden`, posicionando as bolhas dentro desse limite.
2. **Spans que não somam 6** deixam buraco na grade — e buraco na metade "sistema" contradiz exatamente o que a peça afirma.

**O `<br>` manual nas bolhas** é obrigatório: texto em círculo pequeno quebra de forma imprevisível.

---

## 5. Escala de diagnóstico A/B/C

**Quando usar:** fazer o leitor se autoclassificar. Alto poder de identificação e de geração de comentário.

**Fundo escuro**, três níveis em **opacidade decrescente** (1 → .72 → .45) — a hierarquia é visual antes de ser textual.

```python
niveis = [("A", '"um número que eu defendo sem piscar"', "operação como sistema", V, True),
          ("B", '"uma estimativa, com algumas ressalvas"', "operação em transição", CORAL, False),
          ("C", '"depende de variável demais"', "operação no improviso", V_TXT_ESC, False)]

# letra em bloco quadrado à esquerda; o nível A tem fundo preenchido
<div style="width:104px;border:2px solid {cor};border-radius:14px;display:grid;place-items:center;
     {'background:'+cor if forte else ''}">
  <span style="font-size:52px;font-weight:600;color:{INK if forte else cor}">{letra}</span></div>
```

**A régua vertical à esquerda** (`writing-mode:vertical-rl`) rotulada *previsível → aposta* transforma três opções soltas numa escala:

```python
<div style="width:26px;display:flex;flex-direction:column;align-items:center;justify-content:space-between">
  <span style="writing-mode:vertical-rl;transform:rotate(180deg);font-size:13px;letter-spacing:3px;
        text-transform:uppercase;color:{LAV};font-weight:600">previsível</span>
  <div style="width:3px;flex:1;background:linear-gradient(180deg,{V},{CORAL});margin:12px 0;border-radius:2px"></div>
  <span style="...;color:rgba({SOFT_RGB},.3)">aposta</span></div>
```

**O fecho com borda esquerda** ("a maioria responde B ou C — não por falta de esforço, por falta de sistema") é o que converte diagnóstico em argumento.

**Paleta:** a escala vai da **primária** (nível A, o desejável) a **coral** (nível C), passando por tons intermediários — todos da paleta da marca e da escala semântica. Não invente âmbar ou laranja se a paleta não os tem.

---

## 6. Checklist operacional

**Quando usar:** procedimento com itens verificáveis, agrupados por momento ou responsável. Alto valor de salvamento — as pessoas guardam para usar.

**Grade 2×2** de blocos, cada um com número, ícone, título e caixas de seleção.

```python
checks = "".join(f"""<div style="display:flex;gap:12px;align-items:flex-start;margin-bottom:0">
  <div style="width:19px;height:19px;border:2px solid {cor};border-radius:4px;flex-shrink:0;margin-top:3px"></div>
  <span class="body" style="font-size:18px;line-height:1.32">{t}</span></div>""" for t in itens)

# distribui os itens por toda a altura do bloco, em vez de empilhar no topo
<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">{checks}</div>
```

**Detalhes:**
- **Caixa vazia com borda colorida**, nunca marcada — o leitor projeta o próprio progresso
- `justify-content:space-evenly` no contêiner dos itens é o que elimina a sobra dentro de cada bloco quando eles têm quantidades diferentes de itens
- **4 itens por bloco** mantém as alturas parecidas; variar entre 3 e 5 já desequilibra
- `border-top:6px solid` identifica o bloco

**Feche com a regra de ouro** num bloco na cor primária — o checklist entrega o "o quê"; o fecho entrega o "como fazer valer".

---

## Escolha rápida

| O conteúdo é… | Formato |
|---|---|
| sintomas que o leitor reconhece em si | **1. Lista numerada** |
| etapas com ferramentas em cada uma | **2. Faixas com chips** |
| processo que demora e frustra | **3. Timeline serpenteante** |
| desorganização × método | **4. Antes × depois** |
| autoclassificação em níveis | **5. Escala A/B/C** |
| procedimento verificável | **6. Checklist** |
