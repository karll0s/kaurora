# Arquitetura do kaurora
Sistema pessoal atômico/imutável (KDE) sobre Aurora/Universal Blue, via BlueBuild.
## Camadas (stack)
receita = base/canal (stable|latest|dx) + modules/common.yml + modules/hosts/<host>.yml + modules/profiles/<perfil>.yml
- common: tudo compartilhado (apps, identidade, TLP, zram, snapshots, splash, Plymouth)
- hosts: hardware especifico (ex.: thinkpad-t14)
- profiles: conjuntos opcionais (futuro: gaming, minimal)
## Variantes
kaurora, kaurora-latest, kaurora-dx, kaurora-thinkpad, kaurora-thinkpad-latest, kaurora-thinkpad-dx
Imagens: ghcr.io/karll0s/<nome>:latest
## Identidade
Paleta em docs/paleta.md. Logo K em engrenagem KDE, monocromatica.
Splash Plasma pulsando; Plymouth BGRT (logo firmware + watermark kaurora).
## Decisoes
- TLP automatico puro (sem tlp-pd/tuned/ppd)
- zram 50% RAM zstd, sem swap em disco (sem hibernacao)
- Snapshots Btrfs so da home, semanais, manter 4; scrub mensal
- chezmoi opcional; skel como padrao
- Cosign adiado
