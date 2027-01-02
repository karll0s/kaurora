# Reprodutibilidade das imagens

Documento honesto, criado na Fase 5 (02/01/2027): o que é fixado, o que
flutua e por quê. **Não prometo builds bit a bit idênticas** — isso não foi
demonstrado e, com a base atual, nem é o objetivo. O objetivo é: nenhuma
dependência muda embaixo de mim sem registro ou decisão.

## Fixado (só muda de propósito, em commit)

- **Clones git** em commit exato (checkout de SHA nos snippets):
  Oh My Zsh, Powerlevel10k, zsh-autosuggestions, zsh-syntax-highlighting,
  zsh-completions e PlasmaVantage. Atualizar = trocar o SHA no módulo.
- **Cursor Bibata** v2.0.7 com verificação `sha256sum -c` no build
  (`38de477f…b9ff201`).
- **RPMs diretos com versão na URL**: Handy v0.10.3
  (sha256 `3f018419…ce83ee`) e PWAsForFirefox v2.21.0
  (sha256 `9cffb9aa…3d85`). Ressalva: eles entram pelo módulo `dnf`, que não
  verifica checksum — os hashes estão registrados aqui para conferência
  manual; mover para download+verificação em script é melhoria futura.
- **Configuração inteira versionada**: recipes, módulos, arquivos de sistema
  e scripts neste repositório; `tests/validar.py` confere YAML, estrutura,
  referências, clones fixados e ausência de segredos óbvios.

## Flutuante (consciente, registrado)

- **Base Aurora por tag móvel** (`stable`/`latest`/`dx`), sem digest fixado.
  É o comportamento desejado de um sistema atômico que acompanha o upstream;
  o preço é que dois builds do mesmo commit, em dias diferentes, podem ter
  bases diferentes. Decisão pendente do dono: fixar digest ou só registrar o
  digest usado em cada build.
- **Pacotes RPM sem versão**: o que Fedora/COPR/RPM Fusion tiverem no dia.
  Inclui o COPR de terceiro `quentium/Stacer`.
- **Flatpaks por ID, sem versão**: normal no ecossistema; atualização é
  contínua e fora da imagem.
- **Ferramentas do CI**: `blue-build/github-action@v1` (tag maior móvel) e
  `ubuntu-latest`. O Dependabot vigia actions semanalmente, mas `@v1` pode
  mudar sem PR. Fixar por SHA é melhoria futura barata.

## Procedimento de construção e validação

1. `python3 tests/validar.py` — validação estática (local e CI).
2. Build das 6 variantes no GitHub Actions (`.github/workflows/build.yml`),
   diário + push + manual, publicando no GHCR.
3. Validação de verdade é em hardware: ver
   [hardware-thinkpad-t14.md](hardware-thinkpad-t14.md). Build verde prova
   que a imagem monta, não que o sistema funciona no notebook.
