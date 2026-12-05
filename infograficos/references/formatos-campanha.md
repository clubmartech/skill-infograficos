# Formatos de campanha

Quatro formatos de carrossel institucional (peças de marca em 1080×1350 — a mesma
proporção desta skill), recompostos aqui em HTML/CSS.

Eles falam **da marca e da oferta**, não de um conceito. Um infográfico
explica algo que o leitor não sabia; uma peça de campanha afirma algo que a
marca quer que ele lembre. Não misture: se há dado para explicar, use um
arquétipo analítico.

---

## AF · Nuvem de pílulas

Cápsulas de contorno colorido, rotacionadas entre −7° e +8°, sobrepostas em
coluna. Comunica **amplitude** — "o escopo é deste tamanho" — de um jeito que
lista com marcador não consegue.

**É o único formato onde todas as cores da paleta (marca, semântica e apoio) podem aparecer juntas.** Isso é
legítimo aqui porque a cor é *identidade de item*, não escala semântica:
nenhuma frente vale mais que outra, a cor só separa. Em qualquer outro
formato, cor tem significado — veja a escala em `SKILL.md`.

### A armadilha: sobreposição que engole texto

Pílula rotacionada ocupa mais área do que parece. Sem controle de
empilhamento, a de baixo cobre o texto da de cima.

```python
# cada pílula mora numa LINHA própria e parte CENTRADA; o translateX afasta
# do eixo, e a linha carrega o z-index crescente
for i, (txt, cor, rot, dx, fs) in enumerate(pilulas):
    f'<div style="display:flex;justify-content:center;position:relative;'
    f'z-index:{i + 1};margin:-6px 0">'
    f'  <div style="...;transform:translateX({dx}px) rotate({rot}deg)">{txt}</div></div>'
```

**Meça o deslocamento a partir do centro, não das bordas.** Com
`flex-start`/`flex-end` as pílulas encostam nas margens e a nuvem se
esparrama; partindo do centro dá para dosar quão agrupada ela fica. Faixa
que funciona: **±150px**, alternando o sinal e deixando duas ou três perto
de zero. O conjunto sai com ~630px de largura numa peça de 1080 — nuvem
coesa, ainda irregular o bastante para não parecer lista.

Confira o centramento medindo, não pelo olho:

```python
# desvio do eixo: acima de ~30px já pende visivelmente para um lado
xs = [x for y in range(260, 1250, 3) for x in range(0, W, 2) if sum(px[x, y]) > 90]
print(((min(xs) + max(xs)) / 2) - W / 2)
```

Ainda assim, duas pílulas longas com rotações opostas colidem. Se o teste
visual mostrar texto encoberto, **reduza a rotação da de cima** (10° → 4,5°)
antes de mexer no deslocamento.

- Fundo opaco (`background:#000000`), nunca transparente — é ele que recorta
  a pílula de trás.
- `margin:-6px 0` cria a sobreposição; `justify-content:space-between` no
  contêiner distribui as pílulas por toda a altura.
- 12 itens em 1080×1350 é o limite: acima disso o texto precisa encolher
  demais.

---

## AG · Cor primária sangrada

A cor primária da marca ocupa a tela inteira e o texto vira **preto** (ou branco,
conforme o contraste: confira ≥ 4,5:1 com a primária real). Inverte a hierarquia
usual (primária como destaque sobre fundo neutro) e por isso para o scroll.

Use para anúncio, virada de capítulo, afirmação única. **Não use para
conteúdo denso** — cor saturada cansa sob bloco de texto longo. Três
linhas de apoio é o teto.

### A armadilha: o logo sobre a cor da marca

Se o logo tem a mesma cor (ou um tom próximo) da primária, ele perde definição
sobre o fundo sangrado. Recolorir o logo é proibido, e pastilha de fundo resolve a
perda mas cria uma caixa que compete com a peça.

**Escolha a variante do logo pelo contraste medido, sem pastilha.** Meça a razão de
contraste do logo contra a primária (≥ 4,5:1 para o wordmark): primária média ou
clara pede o logo escuro; primária escura pede o logo claro (`_LW`). Se nenhuma
variante passar, a base do logo é uma decisão de marca — pergunte ao usuário em vez
de improvisar. O texto da peça segue a mesma escolha, para que o conjunto fique coerente.

Na troca de logo entre variantes, substitua pelo valor base64, não pelo
nome: o HTML chega a você com a f-string já resolvida.

```python
h = h.replace(_LB, _LW)      # certo
h = h.replace('src="{_LB}"', ...)   # não casa com nada
```

### Elementos que fazem o formato

- **Recorte em quarto de círculo** no canto: `border-bottom-left-radius:100%`
  num quadrado preto de ~210px. É o que dá o ar de peça montada.
- **Divisor pontilhado**: desenhe os círculos um a um num flex com
  `justify-content:space-between`. Com `background-image:radial-gradient` o
  Chrome headless renderiza irregular.
- **Pílula vazada** sangrando pela borda (`left:-40px`).

### Variante de tema

`inverter_tema()` não serve — a peça não tem `class="card"` e o fundo *é* a
cor da marca. Troque os papéis manualmente: a primária vira tipografia sobre
fundo escuro, e o logo passa de `_LB` para `_LW`.

---

## AH · Faixa de padrões

Coluna lateral de ~190px com 6 blocos geométricos (xadrez, arco, alvo,
listras diagonais, letra vazada, semicírculos) + conteúdo à esquerda.

A faixa é decorativa e assume isso: dá ritmo e ancora a marca sem competir
com o texto. Todos os padrões são CSS puro — nenhuma imagem.

**Correção em relação à referência:** no original o conteúdo ocupava só a
metade de cima e sobrava meia tela. Aqui a coluna de texto é flex com
`flex:1` em cada bloco, distribuindo por toda a altura.

Bom para oferta com 3–4 entregas. Com 5 ou mais, cada bloco fica estreito
demais e o formato perde para uma grade comum.

---

## AI · Cápsula centrada

Rótulo em cápsula vazada, título em caixa alta centralizado, cartões
numerados embaixo. Formato de **abertura** — pouca informação, uma ideia só.

### A armadilha: o vazio que o vetor herda da foto

A referência preenchia o miolo com uma **foto grande**. Sem foto, sobram
~250px acima e abaixo do título, e nenhum ajuste de `justify-content`
resolve — `center` divide a sobra em dois, `space-between` joga tudo para as
pontas.

Três correções combinadas:

1. **Título grande de verdade** — 78px, não 72px, e em caixa alta. Em peça
   de abertura o título *é* o conteúdo.
2. **Cartões DEITADOS no lugar da régua** — quatro linhas com número, rótulo
   e duas frases. Em coluna eles ficavam ocos; deitados, cada um tem a
   altura do seu texto.
3. **Título e parágrafo colados no topo** (`flex-shrink:0`), cartões com
   `flex:1` embaixo. Assim não há folga entre os dois blocos.

Isso levou a sobra de 693px para 128px, o mesmo patamar das demais peças.

### Medir em vez de adivinhar

Não confie no olho para julgar sobra. O detector:

```python
# faixa "vazia" = linha horizontal quase toda na cor do fundo
fundo = px[6, 6]
vaz = [sum(1 for x in range(0, W, 7) if igual(px[x, y])) >= n - 1 for y in range(H)]
# reporta só corridas > 60px: respiro menor que isso é intencional
```

Sobra total abaixo de ~140px é normal (são as margens). Acima de 200px numa
faixa só, a peça tem buraco.

**O medidor tem um ponto cego: vazio DENTRO de um contêiner.** Ele só detecta
faixas que atravessam a peça inteira. Um cartão alto com pouco texto acusa
"128px de sobra" e mesmo assim está oco por dentro. Duas conclusões:

1. **Sempre olhe o PNG depois de medir.** O número não substitui o olho —
   ele só diz onde procurar.
2. **Não force altura em contêiner com pouco conteúdo.** Se quatro cartões
   em coluna não têm texto para encher meia peça, o formato errado é a
   coluna. Deitados em linha, cada um fica do tamanho do seu texto e o
   conjunto preenche de verdade.

E o inverso também morde: `flex:1` sem `min-height:0` faz um filho assumir
min-content e **empurrar o resto da coluna para fora do card** — texto sobre
o rodapé, cartões cortados na margem. O medidor não pega isso tampouco,
porque transbordo não é vazio.
