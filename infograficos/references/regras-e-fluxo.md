# Infográficos — regras, método e fluxo detalhados

> Detalhamento do `SKILL.md`: script base, arquétipos, as oito regras com a justificativa de cada uma, escala semântica de cor, validação e checklist. Os dados da sua marca (cores, fontes, logo) vêm do `marca.json`; os do negócio, do contexto do projeto (`contexto-do-projeto.md`).

Peças educativas em **1080×1350** desenhadas em HTML/CSS e exportadas como PNG, na identidade da sua marca.

A tese por trás: **o infográfico funciona por estrutura, não por decoração**. Um punhado de arquétipos de layout resolve praticamente qualquer assunto. Escolher o arquétipo certo é 80% do trabalho — o resto é preencher com conteúdo e deixar o sistema cuidar da estética.

## Comece pelo script base, não do zero

`scripts/base.py` já traz CSS, cabeçalho, rodapé, paleta, 60 ícones e o export para PNG. Importe em vez de reescrever:

```python
import os, sys
from pathlib import Path
sys.dont_write_bytecode = True   # evita __pycache__ em pasta sincronizada
# Raiz do projeto: variável PROJETO_RAIZ (ou o diretório atual). NUNCA fixe /Users/<usuário>/...
# — o mesmo projeto pode abrir em máquinas com usuários diferentes.
RAIZ = Path(os.environ.get("PROJETO_RAIZ") or Path.cwd())
sys.path.insert(0, "<pasta desta skill>/scripts")   # onde a skill foi instalada
from base import CSS, head, foot, edhead, edfoot, ico, render, V, LAV, MINT, MINTG, PINK, PINKG, CORAL, CORALG, BLUE

peca = f"""<div class="card light">
{head("título em caixa baixa<br>com quebra manual", "categoria · subtítulo")}
<div class="main">
  ... conteúdo ...
</div>
{foot('frase de fechamento que deixa um pensamento')}
</div>"""

render([peca], "nome-da-peca", out_dir="saida")   # gera .html e .png 1080×1350
```

Rode `python3 scripts/base.py` para listar os 60 ícones disponíveis.

**Identidade da marca.** O `base.py` lê o `marca.json` (variável `MARCA_CONFIG`; padrão `$PROJETO_RAIZ/marca.json`): `cores.primaria` vira `V` (barra do cabeçalho, numerais, destaques), `cores.secundaria` é a superfície escura, `cores.texto` é a tinta sobre fundo claro, `cores.destaque` e `cores.apoio` entram na paleta de codificação, `fontes.titulo`/`fontes.texto` entram no CSS e `logo.claro`/`logo.escuro` viram a assinatura do rodapé. Sem o arquivo, o script usa uma paleta neutra (primária `#2563EB`, texto `#111827`, fonte Inter) e avisa no stderr; sem logo, usa o nome da marca em texto. Para construir o `marca.json` de uma marca nova, use a skill `identidade-de-marca`. Para usar os tons derivados nos seus geradores (em vez de hex fixo), importe `V_RGB`, `INK`, `SOFT`, `V_MED`, `CINZA_CLA`, `FONTE` etc. do `base.py`.

Dois scripts checam o resultado — rode os dois antes de dar a peça por pronta:

```bash
python3 scripts/medir.py saida/*.png      # sobra vertical (regra 1)
python3 scripts/validar.py saida          # dimensão, cor primária, logo, matiz, duplicata
```

`medir.py` reporta faixas horizontais vazias maiores que 60px. Sobra total
até ~140px são as margens; acima de 200px numa faixa só, a peça tem buraco.
Julgue por esse número, não pelo olho — a diferença entre respiro e buraco
não é óbvia numa miniatura.

Escreva o gerador com **Write, nunca heredoc de shell** — `$`, crase e acentos se corrompem no heredoc, e as peças usam muito f-string.

## Antes de tudo: qual universo?

Se o seu projeto tem **dois sistemas visuais distintos** (por exemplo, a identidade da empresa e a identidade pessoal de um fundador ou criador), decida primeiro qual deles a peça usa; se tem um só, pule esta seção.

| | **Universo da marca (empresa)** | **Universo pessoal** (se existir) |
|---|---|---|
| Voz | Empresa, plural, autoridade de mercado | Pessoa, primeira pessoa, opinião |
| Estética | Gráfica, geométrica, dados | Editorial, foto de pessoas |
| Assinatura | Logo da marca | Avatar + `@handle` |
| Serifa | Conforme o guia de marca | Conforme o guia pessoal |

**Esta skill produz o universo da marca.** Se o pedido é opinião pessoal com rosto, cena ou tom de "eu acho", o instrumento certo é o carrossel fotográfico (skill `carrossel`), não um infográfico vetorial.

Regra de bolso: *fala como empresa e mostra dado/produto → infográfico. Fala como pessoa e mostra rosto/opinião → carrossel.*

## Escolha do arquétipo

O conteúdo determina o layout. Se você está forçando o conteúdo em um formato, é o formato errado.

| O conteúdo é… | Arquétipo | Referência |
|---|---|---|
| Duas opções em oposição | **Comparação** — 2 colunas espelhadas, cor oposta em cada lado | `references/arquetipos.md` |
| Problemas com solução correspondente | **Matriz** — 3 colunas: rótulo / o que acontece / como resolver | `references/arquetipos.md` |
| Lista de N conceitos independentes | **Grade** — cartões numerados 3×3 ou 2×3 | `references/arquetipos.md` |
| Mesma coisa com nomes diferentes | **Equivalência** — grade única com coluna de conceito à esquerda | `references/arquetipos.md` |
| Um processo com etapas ligadas | **Fluxo** — nós conectados por setas | `references/diagramas.md` |
| Um processo que se repete | **Ciclo** — diagrama circular | `references/diagramas.md` |
| Camadas de uma stack | **Camadas** — blocos empilhados com seta entre eles | `references/diagramas.md` |
| Números que se comparam | **Gráficos** — área, barras horizontais, donut | `references/graficos.md` |

**Formatos de circulação social** — construídos para parar o scroll e gerar identificação:

| O conteúdo é… | Formato | Referência |
|---|---|---|
| Sintomas que o leitor reconhece em si | **Lista numerada** com barra lateral | `references/formatos-editoriais.md` |
| Etapas com ferramentas em cada uma | **Faixas empilhadas** com chips | `references/formatos-editoriais.md` |
| Processo que demora e frustra | **Timeline serpenteante** | `references/formatos-editoriais.md` |
| Desorganização × método | **Antes × depois** | `references/formatos-editoriais.md` |
| Autoclassificação em níveis | **Escala A/B/C** | `references/formatos-editoriais.md` |
| Procedimento verificável | **Checklist** 2×2 | `references/formatos-editoriais.md` |

**Dado como protagonista** — o número é o conteúdo. Os de maior autoridade analítica:

| O conteúdo é… | Formato | Referência |
|---|---|---|
| Ordenar N itens por uma métrica | **Ranking** com barras e medalha | `references/formatos-dados.md` |
| Um número que provoca sozinho | **Dado-soco** (big number) | `references/formatos-dados.md` |
| Classificar em dois eixos | **Matriz 2×2** de posicionamento | `references/formatos-dados.md` |

**Registro editorial** — uma ideia só, com muito respiro e quase nenhuma cor. Para tese e provocação, não para referência:

| O conteúdo é… | Formato | Referência |
|---|---|---|
| Duas metades que se completam | **Diagrama de conjuntos** de círculos vazados | `references/estilo-editorial.md` |
| Uma tese que se sustenta sozinha | **Citação** editorial | `references/estilo-editorial.md` |
| Regular × errático | **Contraste de padrão** | `references/estilo-editorial.md` |
| Piora antes de melhorar | **Curva em U** | `references/estilo-editorial.md` |
| Desproporção entre itens | **Proporção visual** | `references/estilo-editorial.md` |
| Núcleo determina a periferia | **Anéis concêntricos** | `references/estilo-editorial.md` |

**Peça de campanha** — são os formatos de carrossel institucional. Servem para falar da marca e da oferta, não para explicar um conceito:

| O conteúdo é… | Formato | Referência |
|---|---|---|
| A amplitude de um escopo (N frentes, nenhuma mais importante) | **Nuvem de pílulas** | `references/formatos-campanha.md` |
| Uma afirmação única que precisa parar o scroll | **Cor primária sangrada** | `references/formatos-campanha.md` |
| Uma oferta com 3–4 entregas | **Faixa de padrões** | `references/formatos-campanha.md` |
| Abertura de carrossel ou virada de capítulo | **Cápsula centrada** | `references/formatos-campanha.md` |

Leia o arquivo de referência do arquétipo escolhido **antes de escrever o código** — cada um tem armadilhas específicas que custaram iterações para descobrir.

## As oito regras que não se negociam

Estas vieram de erros reais. Cada uma custou pelo menos uma rodada de correção.

Duas delas têm verificação automática: sobra vertical (`scripts/medir.py`, regra 1) e presença da cor primária (regra 3). As outras cinco se conferem no checklist do fim.

### 1. Nada de sobra vertical

**Se o rodapé não encosta na margem inferior, a peça não está pronta.** Espaço vazio no fim faz a peça parecer inacabada.

A correção não é adicionar conteúdo — é **escalar o que já existe**. Para elementos flexíveis, `flex:1` resolve:

```css
.main { flex:1; display:flex; flex-direction:column; }
.grade, .diagrama { flex:1; }
```

Para elementos de dimensão fixa (SVG, diagrama posicionado), a folga vira **tamanho maior, não margem**: aumente o raio do ciclo, o corpo dos ícones, o tipo dos cartões. No ciclo de CRO isso significou ir de raio 246 para 278px e nós de 190×124 para 232×148.

**A exceção que confunde — layouts de linha (matriz, camadas):** ali `flex:1` por linha faz a folga virar *padding interno*, que é o oposto do que esta regra pede. E aumentar o corpo do texto para compensar muda a quantidade de linhas de cada célula, que muda a altura de novo — vira um loop.

A saída é inverter a ordem: **primeiro calibre a copy para que todas as linhas tenham a mesma contagem de linhas de texto** (todas as células da coluna 2 em 3 linhas, por exemplo), e só então ajuste o corpo. Faixas com alturas desiguais são o sintoma de que a copy ainda não está nivelada.

**Componente único (diagrama, gráfico, ilustração):** ele deve ficar **centrado no espaço disponível**, sem faixa morta acima nem abaixo. Duas ferramentas, e a escolha entre elas importa:

| Situação | Use |
|---|---|
| Um bloco só no miolo | `.main { justify-content:center }` — centra de verdade |
| Dois ou três blocos que devem preencher | `.main { justify-content:space-between }` — distribui |

Aplicar `space-between` num miolo de bloco único é o erro que *cria* a sobra em vez de eliminá-la: ele empurra o conteúdo para as pontas e abre um vão no centro.

### 2. Três camadas de cor, no máximo

O erro comum nos infográficos de referência do mercado é usar oito matizes saturadas sem hierarquia — as peças não parecem de uma marca, parecem de um gênero. A disciplina que diferencia:

| Camada | Uso | Cores |
|---|---|---|
| **1 — Estrutura** | sempre | `#FFFFFF` ou `#000000` (nunca cinza), bordas `rgba(0,0,0,.10)` no claro / `rgba(255,255,255,.14)` no escuro |
| **2 — Marca** | sempre | `V` = `cores.primaria` do `marca.json` (barra, numerais, destaques) · `LAV` = a primária clareada (apoio no escuro) |
| **3 — Codificação** | **máximo 3 por peça** | verde, rosa, coral, azul, ciano… — **só as da escala semântica, de `cores.destaque` e de `cores.apoio`** |

Peça sem oposição conceitual usa apenas as camadas 1 e 2. E cor semântica é separada de cor de marca: verde e rosa dizem *estado*, a cor primária diz *a marca*.

**Contraste por fundo:** `MINT`/`PINK` para texto sobre fundo claro; `MINTG`/`PINKG` (neon) para fundo escuro e bordas. Trocar isso produz texto ilegível — verde-neon (`#5BFCAF`) sobre branco não tem contraste.

### 3. Logo e cor primária em toda peça, sem exceção

**O logo aparece em todas as peças.** Assinatura em texto (nome da marca + slogan) não substitui a marca — ela complementa. No registro editorial use `edfoot()`, que já traz o logo à direita; nos demais, `foot()`.

**Toda peça precisa de pelo menos um componente na cor primária (`V`).** Uma peça sem a primária pode estar bonita e ainda assim não parecer da marca. Onde colocar, em ordem de preferência:

| Onde | Como |
|---|---|
| Barra do cabeçalho | já vem em `head()` — mas ela sozinha é pouco |
| Borda esquerda de bloco | `border-left:6px solid {V}` |
| Numerais de sequência | círculo na primária com halo |
| Bloco de destaque/fecho | `background:{V_FUNDO1}` (primária a 6%) + `border:1px solid rgba({V_RGB},.28)` |
| Ícones | quando rotulam texto (ver regra 5) |
| Elemento principal do diagrama | linha do gráfico, anel interno, barra dominante |

**Verificação objetiva** — rode antes de entregar:

```python
from PIL import Image
import sys; sys.path.insert(0, "<pasta desta skill>/scripts")
from base import V, LAV, V_MED, V_TXT_ESC, OTIMO       # tons da primária, lidos do marca.json
def hex2rgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
VIO = [hex2rgb(c) for c in (V, LAV, V_MED, OTIMO, V_TXT_ESC)]
im = Image.open("peca.png").convert("RGB"); W,H = im.size; px = im.load()
vio = tot = 0
for y in range(0,H,4):
    for x in range(0,W,4):
        p = px[x,y]; tot += 1
        if any(all(abs(p[i]-v[i])<=26 for i in range(3)) for v in VIO): vio += 1
print(f"{100*vio/tot:.2f}% na cor primária")   # abaixo de 0,25% = insuficiente
```

#### A escala semântica — a cor comunica estado

Antes de escolher uma cor, pergunte **que estado ela representa**. A escala é fixa e o leitor a lê antes do texto:

| Estado | Cor | Constante (escuro / claro) |
|---|---|---|
| **melhor estado possível** | **a cor primária da marca** | `OTIMOG` (= `V`) / `OTIMO` (= `V` escurecida 10%) |
| **transição positiva** | verde | `BOMG #5BFCAF` / `BOM #028748` |
| **transição em andamento** | azul | `ANDAMENTOG #0D81FF` / `ANDAMENTO #0070EB` |
| **atenção / alerta** | lima | `ALERTAG #DAFF8D` / `ALERTA #568000` |
| **negativo contornável** | coral | `RUIMG #FE766D` / `RUIM #E91002` |
| **negativo grave** | vermelho | `CRITICOG #FF4040` / `CRITICO #EB0000` |
| **nulo / inexistente** | cinza | `NULOG #8A8A99` / `NULO #747486` |

**Sufixo G = fundo escuro. Sem sufixo = fundo claro** (mesmo matiz, luminosidade ajustada para contraste ≥4.5:1).

**Vermelho e coral são só para o que é ruim.** Usá-los como "estágio intermediário" ou "categoria 2" confunde — foi exatamente o erro da primeira versão da escala A/B/C, onde coral significava apenas "meio do caminho". Se o conteúdo tem três níveis neutros, a progressão correta é **primária → azul → cinza**, não primária → coral → cinza.

Quando a cor é **só distinção visual** (quatro camadas de uma stack, quatro séries de um gráfico) e nenhum item é melhor que outro, use a rampa de matiz sem carga: `cores.apoio` do `marca.json` ou, sem ela, ciano, periwinkle, lilás, rosa.

**Toda cor vem de três fontes — nunca invente um tom.** (1) A **marca**: `cores.primaria`, `cores.secundaria`, `cores.destaque` do `marca.json`; (2) a **escala semântica** acima (estado); (3) as **cores de apoio**: `cores.apoio` do `marca.json` ou, quando a marca não define apoio, a rampa neutra do `base.py`. O `base.py` já expõe as constantes. Se falta uma cor para o que você quer expressar, escolha outra dessas fontes ou use a versão escurecida; **não crie um matiz novo**. A rampa neutra de apoio, em ordem de matiz:

`#DAFF8D` lima · `#5BFCAF` menta · `#7CDEF8` ciano · `#94ABFF` periwinkle · `#0D81FF` azul · `#2C4EF6` azul profundo · `#BC83FF` lilás · `#FC7EBB` rosa · `#FF3A90` fúcsia · `#FF4040` vermelho · `#FE766D` coral

**Conflito entre marca e semântica.** Se a primária da sua marca é verde, vermelha ou outra cor que a escala semântica já usa para estado, a leitura "ótimo = primária" colide com "bom = verde" ou "grave = vermelho". Resolva assim: use `cores.destaque` (ou outra cor de apoio) para o estado ótimo e deixe a primária só na estrutura (barra, numerais, logo); registre a escolha no guia da marca.

Erros que já aconteceram em peças reais: inventar âmbar `#E8912D` onde a paleta não tem laranja (use lima ou coral), um verde `#0E9E6E` fora da escala (use o verde da escala), um rosa avulso `#D4478E` (use o rosa de apoio).

**As versões escurecidas preservam o matiz original** e só baixam a luminosidade para dar contraste ≥4.5:1 sobre branco:

| Constante | Fundo escuro | Fundo claro | Matiz |
|---|---|---|---|
| menta | `MINTG #5BFCAF` | `MINT #028748` | 151° |
| rosa | `PINKG #FC7EBB` | `PINK #E50572` | 331° |
| coral | `CORALG #FE766D` | `CORAL #E91002` | 4° |
| ciano | `CYANG #7CDEF8` | `CYAN #0980A0` | 193° |
| azul | `BLUE #0D81FF` | `BLUE #0D81FF` | 211° |

Peças com escala própria ainda precisam da cor primária: use-a no nível de destaque, e as demais cores da paleta nos outros níveis.

### 4. Todo dado cita a fonte — e a fonte é real

**Se a peça traz um número, o rodapé traz a fonte.** Use `foot_fonte()` em vez de `foot()`:

```python
{foot_fonte('a frase de fechamento',
            'Instituição, Nome da Pesquisa 2025 (n=400 respondentes) · publicado em maio/2025', dark=True)}
```

Cite **instituição + nome do estudo + ano**, e quando houver, amostra e data de publicação. Isso é o que separa autoridade de chute.

**A regra que importa mais que o rodapé: nunca invente um número.** É tentador criar uma estatística que "soa plausível" para preencher o formato — `47 mil por ano`, `31% dos leads`. Isso é fabricar evidência: a peça circula sozinha, ninguém pode conferir, e quem confiar no número toma decisão com base em ficção.

Se você não tem dado real:
- **Busque um.** Institutos de pesquisa, consultorias, órgãos estatísticos do seu país e as próprias plataformas do setor publicam pesquisas com metodologia aberta.
- **Ou mude o formato.** Nem todo assunto precisa de número. Uma matriz de análise ou um checklist funcionam sem estatística — e a matriz pode ser entregue como *modelo a preencher* ("preencha com os números do seu último trimestre").
- **Nunca preencha com o plausível.**

**Dado envelhece.** Benchmark, preço e participação de mercado mudam. Ponha o ano no eyebrow (`participação média no orçamento, 2025`) para que a peça se date sozinha.

### 5. Uma única biblioteca de ícone

Traço 2px, cor da paleta, tamanho 26–44px. **Zero emoji, zero ilustração raster, zero logo de produto como decoração.** Essa é a correção da maior fraqueza do material original, que mistura as quatro coisas na mesma peça.

**Ícone ao lado de título usa cor diferente do título.** Quando os dois compartilham a mesma cor, eles se fundem num bloco só e o ícone deixa de funcionar como âncora visual — vira ruído colorido. Duas cores criam a hierarquia: o olho pousa no ícone e desliza para o texto.

**A paleta de ícone tem exatamente três cores: branco, preto e a cor primária da marca (`V`).** Ícone não recebe cor semântica — cor semântica é trabalho do texto, da borda e da tag. Manter o ícone nessas três cores é o que impede a peça de virar arco-íris e o que mantém o traço reconhecível como da marca.

| Fundo | Ícone | Título ao lado |
|---|---|---|
| **Escuro** | **branco** `#FFFFFF` | primária clareada (`LAV`) |
| **Claro** | **primária** (`V`) | preto, ou a cor da categoria |

**A regra vale para ícone rotulando texto — não para diagrama.** São situações diferentes:

| Situação | Cor do ícone | Por quê |
|---|---|---|
| **Ícone + título lado a lado** (matriz, camadas, cartão de grade) | branco, preto ou primária | O ícone é âncora visual de um rótulo. Se repetir a cor do texto, os dois viram um bloco só |
| **Dentro de um nó de fluxo ou ciclo** | **a cor semântica do nó** | Ali a cor *é* a informação — ela identifica o tipo de componente e casa com a borda do nó. Trocar pela primária fixa apaga essa leitura |

Na dúvida: se a cor do ícone diz algo que o texto não diz, mantenha-a. Se ela só repete o que o título já diz, troque pelas três cores da marca.

Em fundo escuro, a primária só serve de ícone se tiver contraste suficiente (≥ 3:1 contra o preto); se for escura, ela se perde e ainda se confunde com o título na primária clareada. Branco resolve os dois problemas. Em fundo claro a primária é a escolha — separa do título e carrega a assinatura da marca. O preto entra quando o ícone acompanha um título já na primária.

A regra do par vale para ícone e título **na mesma linha**. Em cartão onde o ícone fica isolado no topo e o título abaixo, a proximidade é menor e a distinção importa menos — mas a paleta de três cores continua valendo: use a primária no claro, branco no escuro. Se o cartão precisa indicar categoria, quem faz isso é a **tag colorida no rodapé**, não o ícone.

### 6. Grade em `fr`, nunca em `%`

Porcentagens que somam 100% **mais** o `gap` estouram o container: com três colunas e `gap:20px`, o grid fica 40px mais largo que o espaço disponível e a última coluna transborda para fora da margem. O texto encosta na borda ou é cortado, e o defeito é sutil o bastante para passar despercebido.

```python
GRID = "26fr 46fr 28fr"     # ✅ o grid desconta o gap sozinho
GRID = "26% 46% 28%"        # ❌ soma 100% + gap → estoura 40px
```

Os números são os mesmos e continuam legíveis como proporção — `26fr 46fr 28fr` é idêntico em proporção a 26%/46%/28%, sem o defeito. Declare a grade **uma vez em variável** e reuse no cabeçalho e nas linhas: é isso que mantém as colunas alinhadas entre as duas.

### 7. Quebra manual em todo texto curto de coluna estreita

Texto que quebra sozinho quebra no lugar errado — "as 9 métricas que / dizem se seu site converte", ou pior, "dado / genético / ou / biométrico" em uma célula estreita.

Use `<br>` no ponto semântico em **todos** estes lugares, não só no título:

| Onde | Regra |
|---|---|
| **Título (`h1`)** | Caixa baixa, 1–2 linhas, 70px. Se não couber, reduza para 62–66px em vez de virar três linhas |
| **Rótulo de linha** (col. 1 da matriz) | Sempre 2 linhas, com `<br>` explícito |
| **Célula de solução** (col. 3 da matriz) | Sempre 2 linhas |
| **Cabeçalho de coluna** | **2 a 3 palavras, no máximo.** Ele usa `.tag` (21px + tracking 2px + caixa alta), que é largo — "onde ele entra sem você notar" não cabe em 43% de 1080px; "onde ele entra" cabe |
| **Rótulo de nó** em diagrama | 1–2 linhas |

Um `<br>` manual só funciona se o corpo do texto couber na largura — se ainda assim quebrar sozinho por cima da sua quebra, o corpo está grande demais para a coluna. Reduza o corpo ou alargue a coluna, não adicione mais `<br>`.


### 8. Peso de fonte controlado

Títulos pesados demais deixam a peça "gritada" e quebram a harmonia com o corpo. A régua (vale para a fonte da marca em `fontes.titulo`/`fontes.texto`; confirme que ela tem os pesos 300 a 600; se a família só tem 400 e 700, use 400 no corpo e 700 no título e reduza o tamanho do título para não "gritar"):

| Elemento | Peso | Tracking |
| --- | --- | --- |
| Título da peça (60–80px) | **600** | −0,5 a −1 px |
| Número-herói (≥100px) | **600** (ou 500) | até −3 px |
| Nome de item, subtítulo, cabeçalho de coluna | 500–600 | −0,3 px |
| Corpo | 400 | 0 |
| Rótulo, eyebrow, legenda | 500–600 | +2 a +3 px, caixa alta |
| Selo, botão, número de passo (≤ 24px) | 600–700 | 0 |

**Nunca 800/900** (o logotipo é imagem, não fonte). Ênfase dentro de uma frase: contraste **300 × 600**. `validar.py` lista os HTML com 800/900 ou título grande em 700. Ao ver o PNG, o título deve parecer firme, não grosso: se as aberturas de a, e e o fecham, o peso está alto demais.

## Voz

A marca fala em **segunda pessoa informal, capitalização vigente e emojis visuais condicionais**. O título é uma afirmação ou pergunta direta, não um rótulo de categoria.

| Em vez de | Escreva |
|---|---|
| "Webhooks vs Polling: Um Comparativo" | "webhook ou polling?" |
| "Métricas de Performance Web" | "as 9 métricas que dizem se seu site converte" |
| "Modos de Falha de Cache" | "por que seu site cai justo na campanha" |

O **rodapé é onde mora a ideia que fica**, não um resumo. Ele fecha com um pensamento, uma provocação ou o alerta prático:

> "cada seta é um ponto de falha possível. o webhook é o único que avisa na hora — o resto você descobre depois."

> "quem pula 'observar' testa o que imagina. quem pula 'medir' comemora ruído."

O eyebrow (`.lbl`) é factual e curto: `categoria · o que a peça entrega`.

**E o eyebrow precisa ser verdadeiro.** Uma peça circula sem contexto e sem a chance de corrigir depois — número errado, nome de produto desatualizado ou citação de lei imprecisa viram correção pública. Dois cuidados que a prática mostrou serem necessários:

- **Se o usuário pede "os 5 tipos" e a fonte tem 8**, agrupar é legítimo, mas o eyebrow não pode dizer "os 5 tipos do artigo 5º" — diga "5 grupos" ou "os principais". Avise o usuário do agrupamento em vez de deixar a peça afirmar algo falso.
- **Nomes de produto e equivalências entre plataformas** mudam. Confira antes de publicar.

## Toda peça existe nas duas versões

O feed alterna claro e escuro, e a mesma ideia precisa funcionar nos dois fundos. Em vez de escrever a peça duas vezes, monte uma e gere a outra:

```python
from base import inverter_tema, render

peca_dark = f'''<div class="card dark"> … </div>'''
peca_light = inverter_tema(peca_dark)
render([peca_dark, peca_light], "minha-peca")
```

**O que a inversão troca:** classe do card, logo, tons de borda e opacidade, e a variante de cada cor semântica (sufixo G ↔ escurecida).

**O que ela preserva:** o matiz. Verde continua verde, vermelho continua vermelho — só a luminosidade muda, para manter contraste ≥4.5:1 no novo fundo. A semântica da cor não pode depender do tema.

**Barra de gráfico usa escala absoluta, não relativa ao máximo.** Normalizar pelo primeiro colocado faz 30,6% e 22,0% parecerem quase iguais — o leitor lê a barra, não o número. Fixe um teto (`ESCALA = 40.0`) e desenhe `v/ESCALA*100`, com régua de referência ao fundo.

**Sempre olhe as duas.** A inversão automática cobre o caso comum, mas texto escrito com cor literal (`color:#0B0A10`) some no fundo novo se não estiver na tabela de troca — foi um bug real. Se aparecer texto invisível, adicione o par em `inverter_tema()` no `base.py`, não no gerador da peça.

## Fluxo de trabalho

1. **Escolha o tema e o arquétipo.** Se o usuário não deu um tema específico, proponha 3 a 5 assuntos tirados do que o público da marca precisa decidir ou entender (`publico.dores` e `oferta.produtos` no contexto do projeto) e deixe o usuário escolher.
2. **Leia o `references/` do arquétipo escolhido.**
3. **Escreva o gerador** importando de `base.py`.
4. **Renderize e olhe o PNG.** Isso não é opcional — quase todo problema real (colisão, corte, sobra, contraste) só aparece na imagem, nunca no código.
5. **Corrija e re-renderize** até que: o rodapé encoste na margem, nada esteja cortado, nenhum elemento colida, e o texto seja legível a 1080px reais.
6. **Salve** em `$ATIVOS_DIR/infograficos/` (padrão `$PROJETO_RAIZ/ativos/infograficos/`) ou onde o usuário indicar. Se houver uma ferramenta de entrega de arquivo disponível (`SendUserFile` ou equivalente), mostre o PNG por ela; se não houver, informe o caminho.

### Série de várias peças

`render()` aceita uma lista — passe todas de uma vez e ele numera os PNGs (`nome_1.png`, `nome_2.png`…), gerando um único HTML navegável com todas empilhadas:

```python
render([peca_a, peca_b, peca_c], "serie-privacidade", out_dir="saida")
```

Numa série, **alterne fundo claro e escuro** para dar ritmo — é o mesmo princípio do carrossel da marca. E mantenha o arquétipo variando: três grades seguidas cansam; grade → matriz → fluxo prende.

## Checklist antes de entregar

- [ ] Fundo preto/branco puro ou cor da marca autorizada — nunca cinza inventado
- [ ] Barra na cor primária (`V`) no cabeçalho
- [ ] **Logo presente** — `foot()` ou `edfoot()`, versão correta para o fundo
- [ ] **Cor primária ≥ 0,25% da área** — rode a verificação da regra 3
- [ ] **Componente principal centralizado**, sem faixa vazia acima ou abaixo dele
- [ ] Título em caixa baixa com quebra manual
- [ ] Máximo 3 cores da camada 3
- [ ] Família consistente: emojis se todos têm equivalentes; senão ícones de traço
- [ ] **Ícone ao lado de título tem cor diferente do título**
- [ ] **Rodapé encosta na margem inferior** — sem sobra vertical
- [ ] **Grade em `fr`** — nenhuma coluna transbordando a margem
- [ ] Nada cortado nas bordas, nada colidindo
- [ ] **Nenhum texto quebrou sozinho por cima de um `<br>` manual**
- [ ] **Em layout de linha: todas as faixas com a mesma altura**
- [ ] Cabeçalhos de coluna em 2–3 palavras
- [ ] Texto em segunda pessoa informal
- [ ] Rodapé com uma ideia, não um resumo
- [ ] **Todo número tem fonte real citada no rodapé** (`foot_fonte`) — nenhum dado inventado
- [ ] Ano no eyebrow quando o dado envelhece

## Referências — abra a seção, não o arquivo

São 8 documentos e ~1.400 linhas somadas. **Cada um traz de 3 a 6 formatos, e você usa um por peça** — abrir o arquivo inteiro para copiar um layout carrega cinco que não interessam. O mapa de seções abaixo existe para você ler só o trecho certo (`sed -n` ou `Read` com faixa de linha).

| Arquivo | Linhas | Seções |
|---|---:|---|
| `references/arquetipos.md` | 222 | §1 Comparação (duas opções em oposição) · §2 Matriz (problema → solução) · §3 Grade (N conceitos independentes) · §4 Equivalência (mesma coisa, nomes diferentes) |
| `references/diagramas.md` | 209 | §1 Fluxo (nós e setas) · §2 Ciclo (processo que se repete) · §3 Camadas (stack empilhada) — **traz a matemática do posicionamento** |
| `references/formatos-editoriais.md` | 197 | §1 Lista numerada · §2 Faixas com chips · §3 Timeline serpenteante · §4 Antes × depois · §5 Escala A/B/C · §6 Checklist · §Escolha rápida |
| `references/estilo-editorial.md` | 199 | §O que muda · §Cabeçalho e rodapé editoriais · §1 Diagrama de conjuntos · §2 Citação · §3 Contraste de padrão · §4 Curva em U · §5 Proporção · §6 Anéis concêntricos · §Escolha rápida |
| `references/formatos-campanha.md` | 181 | §AF Nuvem de pílulas · §AG Cor primária sangrada · §AH Faixa de padrões · §AI Cápsula centrada — **peça de marca/oferta, não de conceito** |
| `references/graficos.md` | 158 | §A regra de cor dos gráficos (leia sempre) · §1 Área com gradiente · §2 Barras horizontais · §3 Donut · §Composição da peça |
| `references/formatos-dados.md` | 118 | §1 Ranking com barras · §2 Dado-soco · §3 Matriz 2×2 · §Alerta comum aos três |
| `references/templates-carrossel.md` | 101 | §As 11 categorias · §Anatomia do slide · §O que difere dos infográficos · §Padrões que valem aqui · §Carrossel ou infográfico · §Acesso |
| `assets/icones.json` | `scripts/baixar_icones.py` | Geometria dos 60 ícones de traço, baixada na instalação (lista em `scripts/icones-nomes.json`; licença da biblioteca gravada ao lado) |
| `scripts/base.py` | — | CSS, cabeçalho, rodapé, paleta, `ico()` e `render()` |

**Duas seções se leem inteiras, sempre que o arquivo for aberto:** §A regra de cor em `graficos.md` e §Alerta comum em `formatos-dados.md`. As duas são o erro recorrente do formato, não a receita de um layout.

**Orçamento:** uma peça se faz com **uma** referência. Precisou de duas, provavelmente são duas peças — ou o arquétipo escolhido está errado (volte a `## Escolha do arquétipo`).



## Padrões visuais por posição

Consultar [estruturas, configurações e presets](../../componentes-visuais-layout/references/estruturas-e-posicionamentos.md). As diretrizes desta referência que fixavam 1080×1350 em todos os canais, proibiam emojis visuais ou fixavam todos os acentos na cor primária são específicas do primeiro conjunto de templates e cedem à decisão vigente. Cards centralizam verticalmente o texto. Identidade, dados reais, legibilidade e publicação autorizada continuam obrigatórios.

## Substituição da cor primária — pedido explícito do usuário

Quando o usuário pedir outras cores ou cores complementares, substituir a cor primária nos elementos que recebiam essa cor (linhas, contornos, títulos, nós, destaques, grafismos e efeitos) pela cor escolhida da paleta da marca. Preservar os fundos e a composição previstos; o pedido não autoriza preencher o slide/cena de cor. Fundo colorido exige pedido explícito de fundo colorido. Conferir contraste do acento substituto. Logo oficial e cores nativas dos emojis permanecem preservados.


## Logo: variante e uso

Use a variante do logo definida em `logo.claro`/`logo.escuro` do `marca.json`; assinatura em texto não substitui o logo. Em fundo escuro, use a variante para fundo escuro; se a marca só tem uma variante, ponha-a sobre uma base clara com contraste, sem recolorir. A regra não exige acrescentar logo a uma família que não o previa (por exemplo, notícia extraída) nem recolorir marcas externas.
