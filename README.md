<p align="center"><img src="assets/wordmark.png" alt="kaurora" width="420"></p>

![licença](https://img.shields.io/badge/licença-GPL--3.0-0A1226?style=flat-square&labelColor=060A14&color=2DD4BF) ![base](https://img.shields.io/badge/base-Aurora%20·%20Universal%20Blue-0A1226?style=flat-square&labelColor=060A14&color=2DD4BF) ![desktop](https://img.shields.io/badge/desktop-KDE-0A1226?style=flat-square&labelColor=060A14&color=2DD4BF)

Meu sistema pessoal sobre [Aurora](https://getaurora.dev) (Universal Blue),
buildado com [BlueBuild](https://blue-build.org). Tudo empilhável:
canal + common + host + perfil.

## Variantes
| Imagem | Base | Host |
|---|---|---|
| `ghcr.io/karll0s/kaurora` | Aurora stable | genérico |
| `ghcr.io/karll0s/kaurora-latest` | Aurora latest | genérico |
| `ghcr.io/karll0s/kaurora-dx` | Aurora DX | genérico |
| `ghcr.io/karll0s/kaurora-thinkpad` | Aurora stable | ThinkPad T14 Gen 2i |
| `ghcr.io/karll0s/kaurora-thinkpad-latest` | Aurora latest | ThinkPad T14 Gen 2i |
| `ghcr.io/karll0s/kaurora-thinkpad-dx` | Aurora DX | ThinkPad T14 Gen 2i |

## Usar
```bash
sudo bootc switch --transport registry ghcr.io/karll0s/kaurora-thinkpad:latest
sudo reboot
```
### ISO instalável
Já no kaurora (BlueBuild CLI vem na imagem):
```bash
sudo bluebuild generate-iso --iso-name kaurora.iso image ghcr.io/karll0s/kaurora-thinkpad:latest
```
Em qualquer outro Linux, sem switch antes:
```bash
bash <(curl -s https://raw.githubusercontent.com/blue-build/cli/main/install.sh)
sudo bluebuild generate-iso --iso-name kaurora.iso image ghcr.io/karll0s/kaurora-thinkpad:latest
```
Grave no pendrive com o Fedora Media Writer e instale pelo Anaconda
(particionamento manual liberado; layout padrão: EFI + /boot ext4 + Btrfs).

## O que vem
- Apps Flatpak padrão (ZapZap, Spotify, VS Code, Steam, OBS, Obsidian...)
- zsh + Oh My Zsh + Powerlevel10k, JetBrainsMono Nerd Font no sistema todo
- Papirus-Dark, cursor Bibata Original Classic Right, Konsole padrão
- TLP automático (sem tuned/ppd), zram 50% da RAM
- Snapshots Btrfs semanais da home + scrub mensal, Btrfs Assistant
- Firefox RPM do Aurora + FirefoxPWA, Handy (ditado offline), kitty, Stacer, QEMU/KVM + libvirt
- Tailscale + SSH, fastfetch com logo braille
- Identidade kaurora: splash Plasma, Plymouth BGRT, paleta própria, wallpapers
- chezmoi opcional para dotfiles

## Estrutura
```
recipes/          uma por variante (canal + host)
modules/
  common.yml      compartilhado por todas
  hosts/          hardware específico
files/system/     vai para / na imagem (skel, temas, configs)
files/scripts/    identidade, splash, wallpaper
dotfiles/         fonte editável (+ formato chezmoi)
docs/             arquitetura, paleta, roadmap, pendências
```

## Documentação
- [Arquitetura e decisões](docs/arquitetura.md)
- [Paleta de cores](docs/paleta.md)
- [Roadmap](docs/roadmap.md) · [Pendências](docs/pendencias.md)
- [Para IAs e contribuidores](AGENTS.md)

## Pós-instalação (conta existente, uma vez)
```bash
chsh -s /usr/bin/zsh
cp /etc/skel/.zshrc ~/.zshrc
cp -r /etc/skel/.config/fastfetch ~/.config/
sudo usermod -aG libvirt "$USER"
```

## Licença

Meu sistema é software livre sob a [GPL-3.0](LICENSE): pode usar, estudar e modificar — derivados distribuídos continuam abertos na mesma licença.
