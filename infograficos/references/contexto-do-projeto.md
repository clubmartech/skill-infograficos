# Contexto do projeto — campos que esta skill usa

Esta skill se adapta ao seu negócio pelo `CONTEXTO-DO-PROJETO.md` (ou o caminho em `CONTEXTO_PROJETO`) e pelo `marca.json` (`MARCA_CONFIG`). O método (arquétipos, regras, validação) está em [`regras-e-fluxo.md`](regras-e-fluxo.md); aqui ficam só os dados do seu negócio.

| Campo | Para que serve | Exemplo neutro | Obrigatório? |
|---|---|---|---|
| `marca.nome` | Cabeçalho de assinatura, logo em texto de reserva | Empresa Exemplo | sim |
| `marca.config_visual` | Caminho do `marca.json` (cores, fontes, logo) | `./marca.json` | sim (sem ele usa paleta neutra) |
| `marca.tom_de_voz` | Voz do título e do rodapé da peça | direto e próximo; segunda pessoa | recomendado |
| `marca.palavras_evitar` | Termos que não podem aparecer na peça | "revolucionário", "milagre" | opcional |
| `mercado.idioma` | Idioma da copy, formato de número e data (1.234,5 × 1,234.5) | pt-PT | sim |
| `mercado.moeda` | Unidade monetária em dados e exemplos | EUR | quando houver valor |
| `publico.principal` | Quem lê a peça: define vocabulário e profundidade | gestores de clínicas | recomendado |
| `publico.dores` | Fonte dos títulos "que nomeiam a dor" | agenda vazia; faltas | recomendado |
| `canais.ativos` | Canais de destino e proporção de cada um | Instagram feed, blog, LinkedIn | recomendado |
| `operacao.repositorio_ativos` | Onde guardar as peças (padrão `$ATIVOS_DIR/infograficos/`) | `./ativos` | opcional |
| `operacao.aprovacao` | Quem aprova antes de publicar | a diretora de marketing | recomendado |

## Sem o campo

- **Sem `marca.json`**: o `base.py` usa a paleta neutra (primária `#2563EB`, texto `#111827`, fonte Inter, logo em texto com o `marca.nome`) e avisa no stderr. Pergunte se o usuário quer criar o `marca.json` (skill `identidade-de-marca`) antes de produzir peças que vão ser publicadas.
- **Sem `mercado.idioma`**: pergunte; não assuma. Número, data e moeda seguem o idioma e o país.
- **Sem `publico.dores`**: peça uma dor concreta do leitor para o título; não invente.
- **Sem dado com fonte**: nunca preencha número; mude para formato sem estatística ou "modelo a preencher".
