# Arquétipos de conteúdo estruturado

Os quatro layouts que resolvem conteúdo em texto e tabela. Para diagramas (fluxo, ciclo, camadas) veja `diagramas.md`; para números, `graficos.md`.

Todo exemplo assume `from base import head, foot, ico, V, MINT, PINK, BLUE`.

---

## 1. Comparação — duas opções em oposição

**Quando usar:** dois caminhos mutuamente exclusivos onde a decisão importa. Webhook × polling, sessão × JWT, batch × stream, SQL × NoSQL.

**A regra que faz funcionar:** as duas colunas são **rigorosamente simétricas em estrutura** e **rigorosamente opostas em cor**. A simetria permite comparar; a cor separa. Se um lado tem três itens e o outro tem cinco, a comparação quebra.

**Estrutura:** contexto comum no topo → duas colunas com o mecanismo → duas colunas com "quando usar".

```python
peca = f"""<div class="card light">
{head("webhook ou<br>polling?", "integrações · o que muda na prática")}
<div class="main">

  <div style="border:1px solid rgba(0,0,0,.10);border-radius:16px;padding:38px 34px;
              text-align:center;margin-bottom:30px">
    <div class="body" style="font-size:26px">um lead novo acabou de entrar no seu CRM.<br>
    <strong>como sua ferramenta de automação descobre?</strong></div>
  </div>

  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-bottom:24px;flex:1.35">
    <div class="cardbox lb" style="border-top:6px solid {PINKG};display:flex;flex-direction:column">
      <div style="display:flex;align-items:center;gap:14px;margin-bottom:20px">
        {ico("refresh-cw", 44, V)}          <!-- ícone na primária, título rosa: cores distintas -->
        <div class="tag" style="color:{PINK}">polling</div>
      </div>
      <div class="body" style="font-size:25px">ela <strong>pergunta</strong> de tempos em tempos</div>
      <div style="margin-top:auto">
        <div style="font-size:58px;font-weight:600;letter-spacing:-1px">15 min</div>
        <div class="body" style="opacity:.6;font-size:22px">de atraso estrutural</div>
      </div>
    </div>
    <!-- coluna B: estrutura idêntica, cor oposta -->
  </div>

  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;flex:1">
    <!-- dois cartões "quando usar" -->
  </div>

</div>
{foot('<strong style="color:{V}">antes de assinar:</strong> pergunte a política de retry.')}
</div>"""
```

**Detalhes que importam:**
- `border-top: 6px solid` na cor do lado — é o que identifica cada coluna à distância
- O número grande (`58px/600`) vai em `margin-top:auto` para alinhar entre as duas colunas mesmo com textos de altura diferente
- `flex:1.35` no bloco principal e `flex:1` no secundário distribui a altura sem sobra

---

## 2. Matriz — problema → solução

**Quando usar:** N problemas, cada um com causa e solução correspondente. Modos de falha, erros comuns, tipos de risco.

**É o layout mais denso e mais didático do conjunto.** Funciona bem em fundo escuro.

### Antes de escrever o código, calibre a copy

Este arquétipo tem um loop de convergência traiçoeiro: aumentar o corpo do texto muda a contagem de linhas de uma célula, que muda a altura da linha, que desalinha as faixas. Você corrige uma e quebra outra.

**Resolva primeiro no texto, depois no CSS:**

1. Escreva as N linhas com a **mesma contagem de linhas de texto** em cada coluna — por exemplo, todas as células da coluna 2 em exatamente 3 linhas
2. Coloque `<br>` manual nas colunas 1 e 3 (estreitas), fixando 2 linhas em cada
3. Só então ajuste o corpo do texto

Faixas de alturas desiguais é o sintoma de que a copy não está nivelada — não tente resolver com padding.

### Larguras de coluna — use `fr`, nunca `%`

**Padrão:** `26fr 46fr 28fr`. A coluna do meio é a mais larga porque carrega a explicação.

**Por que `fr` e não `%`:** porcentagens que somam 100% **mais** o `gap` estouram o container. Com `gap:20px` em três colunas, o grid fica 40px mais largo que o espaço disponível e a terceira coluna transborda para fora da margem direita — o texto encosta na borda ou é cortado. O `fr` distribui o espaço **já descontado o gap**, então a soma sempre fecha.

Os números continuam sendo os mesmos e legíveis como proporção: `26fr 46fr 28fr` tem exatamente a mesma proporção que 26%/46%/28%, sem o defeito.

**Ajuste conforme o rótulo:** os 26 da coluna 1 assumem rótulos curtos ("expiração em bloco"). Termos longos — jurídicos, técnicos, nomes compostos — não cabem. Se o rótulo passa de ~20 caracteres por linha, use **`29fr 43fr 28fr`**.

Declare a grade **uma vez em variável** e reuse no cabeçalho e nas linhas — é o que garante que as colunas fiquem alinhadas:

```python
GRID = "26fr 46fr 28fr"
```

**Cabeçalho de coluna: 2 a 3 palavras.** Ele usa `.tag` (21px, tracking 2px, caixa alta) e é largo. "onde ele entra sem você notar" quebra em duas linhas e desalinha da régua na cor primária; "onde ele entra" cabe.

### Quanto texto cabe

Limites medidos em 1080px — passar deles força quebra automática por cima do seu `<br>`:

| Coluna | Largura | Cabe |
|---|---|---|
| **1 — rótulo** (`.tag` 21px, caixa alta) | 29% | ~14 caracteres por linha, 2 linhas |
| **2 — explicação** (corpo 21px) | 43% | ~46 caracteres por linha, 3 linhas |
| **3 — solução** (corpo 21px, negrito) | 28% | ~30 caracteres por linha, 2 linhas |

**Teto de 4 a 6 linhas por peça.** Com 6 linhas de 3 linhas de texto o layout fica no limite. Acima disso, vire grade ou divida em duas peças — apertar mais só produz texto ilegível.

```python
rows = [("clock", "expiração<br>em bloco",
         "muitas páginas saem do cache no mesmo segundo e todo o tráfego bate no servidor",
         "TTL com variação aleatória"), ...]

rh = ""
for i, (icn, nome, problema, solucao) in enumerate(rows):
    brd = "border-bottom:1px solid rgba(255,255,255,.14);" if i < len(rows)-1 else ""
    rh += f"""<div style="display:grid;grid-template-columns:{GRID};gap:20px;
               padding:32px 0;{brd}align-items:center;flex:1">
      <div style="display:flex;align-items:center;gap:14px">
        {ico(icn, 34, "#FFFFFF")}   <!-- fundo escuro: ícone branco, título na primária clareada -->
        <div class="tag" style="color:{LAV};line-height:1.3;font-size:21px">{nome}</div>
      </div>
      <div class="body" style="font-size:21px">{problema}</div>
      <div class="body" style="font-size:21px;color:{MINTG};font-weight:600">{solucao}</div>
    </div>"""

peca = f"""<div class="card dark">
{head("por que seu site cai<br>justo na campanha", "performance · os 4 modos de falha", dark=True)}
<div class="main">
  <div style="display:grid;grid-template-columns:{GRID};gap:20px;
              padding-bottom:18px;border-bottom:2px solid {V}">
    <div class="tag" style="opacity:.5">falha</div>
    <div class="tag" style="opacity:.5">o que acontece</div>
    <div class="tag" style="opacity:.5">como resolver</div>
  </div>
  <div style="flex:1;display:flex;flex-direction:column">{rh}</div>
</div>
{foot('os quatro têm sintomas diferentes — e soluções diferentes.', dark=True)}
</div>"""
```

**Detalhes que importam:**
- O wrapper `flex:1;display:flex;flex-direction:column` + `flex:1` em cada linha é o que **distribui as linhas por toda a altura** em vez de amontoá-las no topo
- Cabeçalho separado por `border-bottom:2px solid` na cor primária
- A coluna de solução em cor de sucesso (`MINTG` no escuro) cria o contraste problema/resolução

---

## 3. Grade — N conceitos independentes

**Quando usar:** lista de itens sem relação de ordem ou causalidade. Métricas, técnicas, princípios, tipos.

**Grade 3×3 ou 3×2.** Cada cartão tem: ícone + numeral, título, descrição, tag de categoria.

```python
COL = {"servidor": BLUE, "percepção": V, "payload": PINK}

cards = ""
for i, (icn, titulo, desc, categoria) in enumerate(itens, 1):
    c = COL[categoria]
    cards += f"""<div class="cardbox lb" style="display:flex;flex-direction:column">
      <div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:12px">
        {ico(icn, 38, V)}
        <div style="font-size:50px;font-weight:300;color:rgba(0,0,0,.15);line-height:1">{i:02d}</div>
      </div>
      <div style="font-size:31px;font-weight:600;letter-spacing:-.5px;line-height:1.15;
                  margin-bottom:12px">{titulo}</div>
      <div class="body" style="font-size:21px;flex:1;line-height:1.45">{desc}</div>
      <div class="tag" style="font-size:17px;color:{c};margin-top:16px">▸ {categoria}</div>
    </div>"""

# grid-template-rows:repeat(3,1fr) + flex:1 → cartões de altura igual ocupando tudo
grade = f"""<div style="display:grid;grid-template-columns:repeat(3,1fr);
            grid-template-rows:repeat(3,1fr);gap:20px;flex:1">{cards}</div>"""
```

**Detalhes que importam:**
- **Numeral em weight 300** e cinza claro — é elemento gráfico, não conteúdo. Não deve competir com o título
- A **tag de categoria no rodapé do cartão** cria uma subcategorização que a maioria dos infográficos de referência não faz, e é o que transforma nove itens soltos em três grupos de três
- O ícone fica na **cor primária** (paleta de ícone: branco, preto ou primária). Quem codifica a categoria é a **tag colorida**, não o ícone
- `grid-template-rows:repeat(3,1fr)` força altura igual; sem isso os cartões encolhem para o conteúdo

---

## 4. Equivalência — a mesma coisa com nomes diferentes

**Quando usar:** o mesmo conceito nomeado de formas distintas em plataformas diferentes. É o arquétipo com maior potencial de conteúdo original em martech.

**O erro que custou uma iteração:** usar N cartões independentes lado a lado. As linhas não se alinham entre colunas e a comparação — que é o ponto inteiro da peça — some.

**A correção:** uma **grade CSS única** com todas as colunas, mais uma coluna de conceito à esquerda.

```python
ROWS = [("settings", "automação de fluxo"), ("users", "agrupamento de contatos"), ...]
tools = [("HubSpot", "#FF7A59", ["Workflow", "List", ...]),
         ("Brevo", "#0B996E", ["Automação", "Segmentação", ...]), ...]

head_row = '<div class="tag" style="opacity:.42;font-size:17px">o conceito</div>'
for nome, cor, _ in tools:
    head_row += f'<div style="font-size:25px;font-weight:600;color:{cor};letter-spacing:-.3px">{nome}</div>'

rows_html = ""
for i, (icn, conceito) in enumerate(ROWS):
    bg = "background:rgba({V_RGB},.045);" if i % 2 == 0 else ""
    rows_html += f"""<div style="display:flex;align-items:center;gap:12px;{bg}
                     padding:26px 16px;border-radius:8px 0 0 8px">
      {ico(icn, 30, V)}   <!-- ícone na primária, conceito em preto: cores distintas -->
      <span class="body" style="font-size:21px;font-weight:600">{conceito}</span></div>"""
    for _, _, itens in tools:
        rows_html += f'<div class="body" style="font-size:22px;{bg}padding:26px 14px;color:#111">{itens[i]}</div>'

GRID = "grid-template-columns:1.25fr 1fr 1fr 1fr 1fr;gap:0 14px;align-items:center"
corpo = f"""
  <div style="display:grid;{GRID};padding-bottom:16px;border-bottom:2px solid {V};margin-bottom:8px">{head_row}</div>
  <div style="display:grid;{GRID}">{rows_html}</div>"""
```

**Detalhes que importam:**
- **A mesma string `GRID` no cabeçalho e no corpo** — é o que garante o alinhamento das colunas
- Faixas alternadas (`rgba({V_RGB},.045)`) ligam visualmente cada linha através das colunas
- A **coluna de conceito** diz o que a linha significa em vez de deixar o leitor inferir
- Borda colorida no nome da plataforma dispensa o logo — evita problema de direito de marca

**Cuidado editorial:** confira cada equivalência antes de publicar. Nomes de produto mudam, e uma tabela errada vira correção pública.
