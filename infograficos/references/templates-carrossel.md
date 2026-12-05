# Carrossel × infográfico — biblioteca editorial de carrosséis

Este arquivo situa o **carrossel** (multi-slide, fotográfico e narrativo) em relação ao infográfico desta skill (peça única, vetorial, densa). Quando o pedido cabe numa das categorias abaixo, o formato de carrossel já resolve o enquadramento editorial; a produção do carrossel em si é da skill `carrossel`.

Se o seu projeto tem uma biblioteca de modelos própria (Figma, Canva, HTML), registre o caminho em `operacao.repositorio_ativos` do contexto do projeto e consulte-a antes de criar do zero.

---

## Categorias editoriais de carrossel e para que serve cada uma

| Categoria | Finalidade | Quando usar |
|---|---|---|
| **Notícias** | Fato recente do setor, com o ângulo da marca | Lançamento, aquisição, mudança de plataforma, dado de mercado que acabou de sair |
| **Narrativas** | Tese longa em sequência — o carrossel *conta* algo | Reflexão sobre comportamento, mudança cultural, "o que está acontecendo com…" |
| **Estudos de caso** | O que uma empresa fez e o que dá para aprender | Caso real, com contexto → decisão → resultado |
| **Provocativos** | Provocação que gera comentário | Opinião contrária ao consenso, pergunta desconfortável, "todo mundo faz X e está errado" |
| **Tecnologia** | Explicação de ferramenta, protocolo ou capacidade nova | IA, automação, integração, o que muda na prática |
| **Disciplina / ofício** | Prática, tática ou conceito da área da marca | Funil, canal, mensagem, posicionamento — ou o equivalente no seu nicho |
| **Antes e depois** | Contraste entre dois estados | Como era × como é, erro × correção, amador × maduro |
| **Crescimento** | Aquisição, escala | Experimento, alavanca, métrica de crescimento |
| **Negócios** | Modelo, receita, decisão de empresa | Precificação, unit economics, estratégia |
| **Produto** | Construção e evolução de produto | Descoberta, roadmap, feedback, lançamento |
| **Institucional** | A marca falando de si | Oferta, comunidade, bastidor, convite |

Use as categorias que fizerem sentido para o seu mercado; a lista é um ponto de partida, não um catálogo fechado.

---

## Anatomia do slide

Um slide de carrossel segue, em geral, esta estrutura:

```
┌──────────────────────────────────────┐
│ @MARCA                  @AUTOR       │  ← cabeçalho fixo, caixa alta, pequeno
│                                      │
│  ┌────────────────────────────────┐  │
│  │                                │  │
│  │      IMAGEM PRINCIPAL          │  │  ← foto tratada, ocupa ~50–100%
│  │                                │  │
│  └────────────────────────────────┘  │
│                                      │
│  TÍTULO                              │  ← frase grande, 1 ideia por slide
│  LIDERANÇA                           │  ← subtítulo ou continuação
│                                      │
│  legenda                             │  ← texto de apoio, sublinhado quando é a tese
└──────────────────────────────────────┘
```

**Camadas nomeadas:** `Título` · `Liderança` · `Imagem Principal` · `Legenda`. O `@AUTOR` só existe quando a marca assina também com uma pessoa; sem ela, o cabeçalho leva só a marca.

---

## O que difere do carrossel para os infográficos da skill

| | Carrossel | Infográfico (esta skill) |
|---|---|---|
| **Base visual** | Fotografia tratada | Vetorial — formas, tipografia, dados |
| **Densidade** | 1 ideia por slide, muitos slides | Tudo numa peça |
| **Leitura** | Sequencial, deslizando | Simultânea, olhar percorre |
| **Cor** | Foto + cor de destaque em bloco sólido | Paleta semântica sobre preto/branco |
| **Produção** | Ferramenta de design, manual | HTML/CSS, gerado por script |
| **Serve para** | Narrativa, opinião, notícia | Referência, comparação, processo |

**Não são concorrentes.** Um assunto pode virar carrossel narrativo *e* infográfico de referência — o carrossel convence, o infográfico é salvo para consultar depois.

---

## Padrões visuais que valem para os infográficos

**1. Cor de destaque clara sobre foto escura.** Texto grande em cor clara e saturada (a de "atenção" da escala semântica, ou a `destaque` do `marca.json`) sobre fundo escuro dá contraste altíssimo — meça: acima de 7:1 é o alvo para título.

**2. Cabeçalho de assinatura nas duas pontas.** Marca à esquerda, autor à direita (quando houver), caixa alta, corpo pequeno, baixa opacidade. É a mesma estrutura do `edhead()` do registro editorial — a diferença é que o carrossel assina os dois nomes.

**3. Sublinhado como marcador de tese.** A frase que carrega o argumento aparece sublinhada em vez de negrito. Funciona bem sobre foto, onde negrito se perde.

**4. Bloco de cor primária sólida como slide de respiro.** Entre slides fotográficos entra um slide de fundo chapado na cor primária com só texto — quebra o ritmo e destaca a frase. Equivale ao bloco de destaque usado nos infográficos.

---

## Como decidir entre carrossel e infográfico

| O conteúdo… | Formato |
|---|---|
| tem uma tese que se desenvolve | **carrossel narrativo** |
| é uma notícia com ângulo | **carrossel de notícias** |
| provoca e pede comentário | **carrossel provocativo** |
| é referência para consultar depois | **infográfico** (esta skill) |
| compara N itens lado a lado | **infográfico** — arquétipo de comparação ou equivalência |
| mostra um processo com etapas ligadas | **infográfico** — fluxo ou timeline |
| tem números que se comparam | **infográfico** — gráficos |

**Regra prática:** se o leitor vai querer **salvar para usar depois**, é infográfico. Se vai querer **comentar ou compartilhar com opinião**, é carrossel.
