# infograficos

> Skill para agentes de IA (Claude Code, Codex, Antigravity e outros que leem `SKILL.md`) · grupo **Design e visual**
> Autor: **Dionatha Rodrigues - Club Martech** · licença MIT

Criar infográficos e peças visuais educativas com formato conforme a posição em HTML/CSS exportadas como PNG: arquétipo de layout pelo conteúdo (comparação, matriz, grade, fluxo, ciclo, camadas, gráfico), partir do script base, regras inegociáveis (sem sobra vertical, três camadas de cor, marca em toda peça, fonte em todo dado), versões clara e escura e validação por script.

**Quando usar.** Use para "infográfico", "peça de feed", "diagrama", "fluxograma", "gráfico", "comparativo visual", "explica isso numa imagem", "cheat sheet".

**Quando não usar.** NÃO use para capa fotográfica (`imagens-de-destaque`), multi-slide (`carrossel`) nem diagrama técnico em HTML/SVG para artigo, aula ou documentação (`diagram-design`).

Funciona para qualquer empresa, nicho, mercado e país: o que é do seu negócio vem da configuração abaixo,
não do texto da skill.

## Como usar

1. Na primeira vez, rode `python3 scripts/baixar_icones.py` na pasta da skill para baixar os ícones.
2. Tenha o marca.json (ou use a paleta neutra embutida) e os dados com fonte, período e unidade já definidos.
3. Peça a peça dizendo o conteúdo, a posição (feed, artigo, story) e se quer versão clara, escura ou as duas.
4. A skill escolhe o arquétipo (comparação, fluxo, ciclo, camadas, gráfico), parte de scripts/base.py e exporta PNG.
5. Rode scripts/validar.py nas peças e olhe cada PNG no tamanho de leitura antes de publicar.

## Exemplo

**Pedido ao agente:**

> Faz um infográfico comparando custo mensal de três planos de hospedagem para uma loja virtual no México, com os valores em pesos e a fonte no rodapé.

**O que você recebe:**

Peça 1080x1350 em arquétipo de comparação, com três colunas, valores em MXN com data da consulta, destaque na cor primária da marca, logo e fonte no rodapé; versões clara e escura exportadas em PNG; validação de logo, cor primária e ausência de sobra vertical sem problemas.

**Script da skill, para conferir instalação e opções** — rode dentro da pasta da skill (`infograficos/` neste repositório ou `~/.claude/skills/infograficos/` depois de instalar):

```bash
python3 scripts/validar.py --help
```

## O que vem no repositório

```
.gitignore
SKILL.md
assets/
  .gitkeep
references/
  arquetipos.md
  contexto-do-projeto.md
  diagramas.md
  estilo-editorial.md
  formatos-campanha.md
  formatos-dados.md
  formatos-editoriais.md
  graficos.md
  interface.md
  regras-e-fluxo.md
  templates-carrossel.md
scripts/
  baixar_icones.py
  base.py
  icones-nomes.json
  medir.py
  validar.py
```

## Configuração

## Contexto do projeto

A skill se adapta ao seu negócio, mercado e país pelo arquivo `CONTEXTO-DO-PROJETO.md` na raiz do projeto
(ou o caminho em `CONTEXTO_PROJETO`). O modelo completo vem neste repositório
(`CONTEXTO-DO-PROJETO.modelo.md`); a skill lê só os campos abaixo. Se faltar algum, o agente pergunta só o que
a tarefa precisa e oferece gravar — nunca inventa.

| Campo | O que é / exemplo |
| --- | --- |
| `marca.nome` | Empresa Exemplo |
| `marca.config_visual` | caminho do `marca.json` (paleta, fontes, logo) |
| `marca.tom_de_voz` | ex.: direto e próximo; técnico e sóbrio; divertido |
| `mercado.idioma` | ex.: pt-BR, pt-PT, es-MX, en-US |
| `mercado.moeda` | ex.: BRL, EUR, MXN, USD |
| `publico.principal` | quem compra/usa, em uma frase |
| `publico.dores` | 3 a 5 dores |
| `canais.ativos` | site, blog, e-mail, Instagram, LinkedIn, YouTube, WhatsApp, comunidade, mídia paga… |
| `operacao.repositorio_ativos` | onde ficam imagens, vídeos, sons (ver `ATIVOS_DIR`) |
| `operacao.aprovacao` | quem aprova antes de publicar |

Detalhes, exemplos e o que acontece sem cada campo: `references/contexto-do-projeto.md` dentro da skill.

### Variáveis de ambiente

| Variável | Obrigatória | Segredo | Para que serve | Como preencher |
| --- | --- | --- | --- | --- |
| `ATIVOS_DIR` | não | não | Pasta de ativos (imagens, vídeos, sons, logos). | padrão $PROJETO_RAIZ/ativos Ex.: `/caminho/ativos`. |
| `CHROME` | não | não | Executável do Chrome/Chromium (CHROME_PATH também aceito) | autodetecta caminhos comuns Ex.: `/usr/bin/google-chrome`. |
| `CHROME_PATH` | não | não | Lida pelos scripts da skill. |  |
| `ICONES_URL_BASE` | não | não | Lida pelos scripts da skill. |  |
| `MARCA_CONFIG` | não | não | Caminho do `marca.json` (paleta, fontes, logo). | padrão $PROJETO_RAIZ/marca.json; sem ele usa paleta neutra e avisa no stderr Ex.: `/caminho/marca.json`. |
| `PROJETO_RAIZ` | não | não | Raiz do seu projeto. | padrão: diretório atual Ex.: `/caminho/do/projeto`. |

## Identidade visual (`marca.json`)

Os scripts e modelos visuais leem cores, fontes e logo do `marca.json` (caminho em `MARCA_CONFIG`; padrão
`marca.json` na raiz do projeto). Sem ele, usam uma paleta neutra e avisam. Partida: `marca.exemplo.json`
deste repositório. Para criar a identidade do zero, use a skill
[`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca).

## Requisitos

**Pacotes Python** (Python 3.10+)

```bash
python3 -m pip install pillow
```

## Instalação

```bash
gh repo clone clubmartech/skill-infograficos
cd skill-infograficos
./instalar.sh                                  # Claude Code, para você (~/.claude/skills)
./instalar.sh claude --projeto ~/meu-projeto   # só num projeto (recomendado: já prepara o contexto)
```

Outros agentes: `./instalar.sh codex` (`~/.agents/skills`), `./instalar.sh antigravity`
(`~/.antigravity/skills`) ou `./instalar.sh todos`. Qualquer agente que leia `SKILL.md` com frontmatter
`name` + `description` funciona: copie a pasta da skill para onde ele procura skills.

Versão já instalada é guardada ao lado como `.<nome>.antes-<data>`; nada é apagado.

Com `--projeto`, o instalador também cria no projeto o `CONTEXTO-DO-PROJETO.md` (a partir do modelo) e o
`marca.json` (a partir do exemplo), **só se ainda não existirem**. Preencha os dois com os dados do seu negócio.

Em terminal interativo, o `instalar.sh` pergunta cada variável do `.env.example` e grava em
`~/.config/skills/skills.env` (permissão 600); as chaves de API que os scripts sabem ler do Keychain do macOS
podem ir para lá. Para carregar as variáveis em todo terminal:

```bash
echo '[ -f "$HOME/.config/skills/skills.env" ] && source "$HOME/.config/skills/skills.env"' >> ~/.zshrc
```

Prefere à mão? `cp .env.example .env`, preencha e rode `set -a; source .env; set +a` antes dos scripts.

Depois, abra uma sessão nova do agente.

## Como conferir

1. Abra uma sessão nova e peça algo que case com "Quando usar".
2. O agente deve carregar a skill `infograficos` (no Claude Code, `/skills` lista as instaladas).
3. Rode um script com `--help` para conferir dependências e variáveis antes do uso real.

## Skills relacionadas

Da mesma suíte (cada uma tem repositório próprio e todas estão em [`Skills`](https://github.com/clubmartech/Skills)). Sem elas, esta skill funciona e só não encaminha:

- [`carrossel`](https://github.com/clubmartech/skill-carrossel)
- [`componentes-visuais-layout`](https://github.com/clubmartech/skill-componentes-visuais-layout)
- [`dados-e-metricas`](https://github.com/clubmartech/skill-dados-e-metricas)
- [`ganchos-de-video`](https://github.com/clubmartech/skill-ganchos-de-video)
- [`identidade-de-marca`](https://github.com/clubmartech/skill-identidade-de-marca)
- [`imagens-de-destaque`](https://github.com/clubmartech/skill-imagens-de-destaque)
- [`redacao-editorial`](https://github.com/clubmartech/skill-redacao-editorial)
- [`roteador-de-skills`](https://github.com/clubmartech/skill-roteador-de-skills)

---

**Autor:** Dionatha Rodrigues - Club Martech · [clubmartech.com.br](https://clubmartech.com.br) · Licença [MIT](LICENSE): use, adapte e redistribua mantendo o aviso de copyright.
