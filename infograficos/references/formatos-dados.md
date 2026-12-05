# Formatos de dado como protagonista

Três layouts em que **o número é o conteúdo**, não uma ilustração do texto. Vieram da biblioteca editorial em `{{CONTEUDOS}}/Carrossel/Documentos de Estilo/` (estilos 14 e 15) e das referências de benchmark.

São os formatos de maior autoridade analítica do conjunto — e os que mais dependem de os números estarem certos. Confira a fonte antes de publicar.

Todos assumem `from base import head, foot, ico, V, LAV, OTIMOG, BOMG, ANDAMENTOG, ALERTAG, RUIMG, CRITICOG, NULOG`.

---

## 1. Ranking com barras

**Quando usar:** ordenar N itens por uma métrica única. Ferramentas, canais, táticas, fornecedores.

**Fundo escuro.** Estrutura de linha: medalha · nome + nota · barra proporcional · valor.

```python
itens = [("e-mail próprio", 92, OTIMOG, "base sua, custo previsível"), ...]
MEDALHA = [V, LAV, LILAC]   # 1º, 2º, 3º — a marca coroa o topo

for i, (nome, v, cor, nota) in enumerate(itens, 1):
    med  = MEDALHA[i-1] if i <= 3 else "rgba(255,255,255,.10)"
    tcol = "#FFFFFF" if i <= 3 else "rgba(255,255,255,.55)"
    linhas += f"""<div style="display:grid;grid-template-columns:56px 1fr 300px 92px;gap:22px;
      align-items:center;padding:20px 0;{brd}flex:1">
      <div style="width:44px;height:44px;border-radius:50%;background:{med};
           display:grid;place-items:center;font-size:20px;font-weight:600;color:{tcol}">{i}</div>
      <div>… nome + nota …</div>
      <div style="height:18px;background:rgba({V_RGB},.14);border-radius:9px;overflow:hidden">
        <div style="width:{v}%;height:100%;background:{cor};border-radius:9px"></div></div>
      <div style="font-size:30px;font-weight:600;color:{cor};text-align:right;
           font-variant-numeric:tabular-nums">{v}</div>
    </div>"""
```

**Detalhes:**
- **Medalha na cor primária para os 3 primeiros** — a marca coroa o topo, e é o que garante a primária suficiente na peça
- **A cor da barra é semântica**, não decorativa: o 1º lugar na cor de "ótimo" (a primária da marca), o último em vermelho (crítico). A escala de cor *reforça* a ordem
- `font-variant-numeric: tabular-nums` no valor — sem isso os números dançam
- Trilho da barra em `rgba({V_RGB},.14)`, não em cinza: mantém a peça na marca
- **Diga como o índice foi construído** no rodapé. Ranking sem critério explícito é opinião disfarçada de dado

---

## 2. Dado-soco (big number)

**Quando usar:** um número que provoca reação sozinho. É o formato de maior retenção no scroll — o leitor para no número antes de ler o título.

**Regra do estilo 15:** *um dado por peça, o número domina 40–60% da área, o resto é respiro.*

```python
# gráfico ao fundo, discreto — contextualiza sem competir
graf = f"""<svg width="{Wg}" height="{Hg}" style="position:absolute;left:0;bottom:0;opacity:.55">
  … área com gradiente + linha …
</svg>"""

# o número
<div style="font-size:150px;font-weight:600;letter-spacing:-3px;line-height:.92;color:#FFFFFF">€ 47 mil</div>
<div style="font-size:30px;font-weight:600;color:{CRITICOG};margin-top:10px">por ano, em média…</div>

# três dados de apoio em cartões, escala de gravidade crescente
[("14h","…",ALERTAG), ("31%","…",RUIMG), ("2,3x","…",CRITICOG)]
```

**Detalhes:**
- **Número em branco, contexto na cor semântica.** O número não deve competir com a cor — ele é grande, ela é o significado
- `letter-spacing:-3px` e `line-height:.92` em corpo 150px: sem isso o número parece solto
- **O gráfico ao fundo a 55% de opacidade** dá contexto sem roubar a atenção. Se ele competir, reduza mais
- Os três cartões de apoio em **gravidade crescente** (alerta → ruim → crítico) constroem o argumento

---

## 3. Matriz 2×2 de posicionamento

**Quando usar:** classificar itens em dois eixos independentes. Custo × retorno, esforço × impacto, urgência × importância.

É o formato mais analítico do conjunto e o que mais muda uma conversa — porque força a explicitar os dois critérios.

```python
S = 760
# rótulo no CANTO EXTERNO do quadrante; pontos no MIOLO — é isso que evita colisão
quadrantes = [
    (0.16, 0.10, "premium",   "alto retorno · alto custo",  OTIMOG,  [("ABM", 0.22, 0.30), …]),
    (0.84, 0.10, "alavanca",  "alto retorno · baixo custo", BOMG,    [("e-mail", 0.68, 0.28), …]),
    (0.16, 0.90, "armadilha", "baixo retorno · alto custo", CRITICOG,[…]),
    (0.84, 0.90, "manutenção","baixo retorno · baixo custo",NULOG,   […]),
]
al = "left" if fx < .5 else "right"   # alinhamento do rótulo segue o lado
```

**Fundo de quadrante em 5% da cor semântica** — dá a leitura sem pesar:

```python
<rect x="26" y="26" width="{S/2-26}" height="{S/2-26}" fill="rgba({V_RGB},.05)"/>   # premium
<rect x="{S/2}" y="26" … fill="rgba(91,252,175,.05)"/>                                  # alavanca
<rect x="26" y="{S/2}" … fill="rgba(255,64,64,.05)"/>                                   # armadilha
<rect x="{S/2}" y="{S/2}" … fill="rgba(138,138,153,.05)"/>                              # manutenção
```

**Detalhes:**
- **Ponto = círculo de 14px com halo escuro** (`box-shadow: 0 0 0 4px rgba(0,0,0,.55)`) — destaca do fundo do quadrante
- **Coluna "como ler" à direita** transforma o gráfico em recomendação. Sem ela a matriz é bonita e inerte
- Rótulos de eixo nos quatro lados, em caixa alta e baixa opacidade
- **Cuidado de escala:** com `S=760` sobra pouco espaço para a coluna lateral. Se os rótulos invadirem, reduza `S` antes de reduzir o texto

---

## Alerta comum aos três

**Estes formatos afirmam fatos.** Um ranking errado, um número desatualizado ou uma classificação injusta viram correção pública — e, diferente de uma peça conceitual, aqui não há como alegar interpretação.

Antes de publicar:
- [ ] O número tem fonte e data?
- [ ] O critério do ranking está explícito na peça?
- [ ] Se cita produto de terceiro, o nome está correto e atual?
- [ ] Se a peça envelhece (benchmark, preço), vale datar no eyebrow?

**Sobre logos de terceiros:** as referências originais usam logos de OpenAI, Anthropic e Google nos rankings. Em peça de marca própria isso tem risco — prefira **nome em texto com borda ou ponto colorido**, como no arquétipo de equivalência.
