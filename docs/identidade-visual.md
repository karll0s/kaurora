# Guia da minha identidade visual

Paleta oficial de tudo que eu faço: kaurora, karllos.log, karllos.dev e Planner Universitário.
Extraída dos projetos em 02/01/2027. Se um projeto novo nascer, nasce com estas cores.

## Cores

| Nome | Hex | Uso |
|---|---|---|
| Fundo profundo | `#060A14` | fundo de tudo: sites, capas, ícones, splash, theme-color |
| Azul-marinho | `#0A1226` | superfícies, gradientes, cards |
| Borda | `#1C2B4A` | bordas e divisores sobre o fundo |
| Teal | `#2DD4BF` | acento principal: links, anel dos ícones, seleção, detalhes |
| Teal claro | `#5EEAD4` | hover e brilho do teal |
| Roxo aurora | `#7C5CFF` | acento secundário, só em detalhes (aurora, gráficos) |
| Texto | `#E6EDF3` | texto principal |
| Texto secundário | `#9FB3C8` | descrições e legendas |
| Texto apagado | `#7D93AD` | rodapés, metadados |
| Preto BGRT | `#000000` | só o Plymouth com logo do firmware |

Regra: fundo sempre escuro navy, teal é a cor da marca, roxo é tempero (nunca fundo
nem texto). Branco puro `#FFFFFF` só em logo sobre fundo escuro; texto corrido é `#E6EDF3`.

## Tipografia

- Títulos e texto: sans do sistema (Inter/Noto Sans quando embutida), peso 700 nos títulos.
- Código e terminal: JetBrainsMono Nerd Font.
- Wordmarks sempre em minúsculas: `kaurora`, `karllos.log`, `karllos.dev`.

## Ícones

- Família k.: anel teal sobre fundo `#060A14`, `k` branco + sufixo teal numa linha
  (`k.dev`, `k.log`), respiro de 7% nas bordas (16% no maskable).
- kaurora: engrenagem teal com K dentro; wordmark = engrenagem + `kaurora` branco
  (fundo escuro) ou azul-marinho (fundo claro).
- Favicon, PWA (192/512/maskable), apple-touch e ícone de APK saem do mesmo desenho.

## Capas e cards (1200×675)

- Fundo `#060A14` com círculos teal escuros no canto.
- Badge em caixa alta com borda teal no topo, título branco grande, subtítulo teal,
  texto de apoio em `#9FB3C8`.
- Sem slogan. Nome do projeto em primeira pessoa ("meu sistema pessoal", "meu blog").

## Onde cada cor vive hoje

- **kaurora**: paleta documentada em `docs/paleta.md`; splash, Plymouth, esquema Plasma,
  wallpapers e wordmark seguem a tabela.
- **karllos.log**: tema navy/teal, theme-color e manifest em `#060A14`, ícones k.log,
  capas no template 1200×675.
- **karllos.dev**: mesmos tokens no CSS (`#060A14`, `#0A1226`, `#1C2B4A`, `#2DD4BF`,
  `#E6EDF3`, `#9FB3C8`), ícones k.dev, cards com as capas dos projetos.
- **Planner Universitário**: ainda fora — fundo `#151515`, roxo `#8B5CF6` e teal
  `#14B8A6` no ícone e no tema. Pra combinar: fundo `#060A14`, acento `#2DD4BF`,
  roxo só em detalhe `#7C5CFF`, ícone no estilo da família.

## Divergências encontradas (pra corrigir depois da aprovação)

1. Planner inteiro fora da paleta (acima) — é o maior desvio.
2. karllos.log tem um theme-color duplicado `#2E2E33` (padrão do PaperMod) além do
   `#060A14` certo.
3. A descrição do manifest do blog ainda está em terceira pessoa ("o blog do Karllos").

## Modo claro (off-white frio)

Escolhido em 2027-01-02 — branco puro cega; o claro usa off-white frio.

| Papel | Cor |
|---|---|
| Fundo | `#EEF2F5` |
| Card/superfície | `#F8FAFC` |
| Input/hover | `#E2EAF0` |
| Borda | `#D8E2EA` |
| Texto | `#0A1226` |
| Texto secundário | `#46586B` |
| Teal (claro) | `#0F766E` |
| Roxo aurora (claro) | `#6D4BD8` |

No claro, teal e roxo escurecem pra manter contraste; os tons vivos (`#2DD4BF`/`#7C5CFF`) são do modo escuro.
