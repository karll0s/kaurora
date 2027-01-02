<p align="center"><img src="assets/wordmark.png" alt="kaurora" width="420"></p>

Meu sistema pessoal: uma imagem atômica e imutável com KDE, construída sobre
o [Aurora](https://getaurora.dev) (Universal Blue) com o
[BlueBuild](https://blue-build.org). Em vez de instalar e configurar tudo na
mão a cada máquina, eu descrevo o sistema em receitas e módulos neste
repositório, o CI constrói as imagens e eu só faço `bootc switch` para a
imagem pronta. Atualização é trocar de imagem; se algo quebrar, volto para a
anterior com um comando.

🌐 **Site do projeto:** [karll0s.github.io/kaurora](https://karll0s.github.io/kaurora/)

## Arquitetura

Cada variante é uma pilha de camadas — eu mudo uma camada sem tocar nas
outras:

```mermaid
flowchart TD
    subgraph base["1 · Base / canal (recipes/)"]
        A1["Aurora stable"]
        A2["Aurora latest"]
        A3["Aurora DX (dev)"]
    end
    C["2 · modules/common.yml<br/>apps, identidade, TLP, zram,<br/>snapshots, splash, Plymouth"]
    subgraph host["3 · Host (modules/hosts/)"]
        H1["genérico<br/>(sem módulo de host)"]
        H2["thinkpad-t14.yml<br/>thermald, intel-media-driver,<br/>fprintd, PlasmaVantage"]
    end
    P["4 · Perfil / dotfiles (opcional)<br/>skel por padrão, chezmoi se eu quiser"]
    base --> C --> host --> P
    P --> IMG["Imagem publicada<br/>ghcr.io/karll0s/&lt;variante&gt;:latest"]
```

- **Base/canal** — de qual Aurora a imagem parte: `stable`, `latest` ou
  `DX` (a variante de desenvolvimento do Aurora, com mais ferramentas).
- **`modules/common.yml`** — tudo que é igual em qualquer máquina minha:
  apps, identidade visual, energia, snapshots e ajustes do sistema.
- **Host** — o que depende do hardware. Hoje só existe o módulo do meu
  ThinkPad; as variantes genéricas simplesmente não incluem camada de host.
- **Perfil/dotfiles** — minhas configurações pessoais. O padrão é o
  `/etc/skel` que vai na imagem; o [chezmoi](dotfiles/chezmoi/README.md) é
  opcional. Conjuntos ligáveis (gaming, minimal) são ideia futura, ainda não
  existem.

Os arquivos que vão para a raiz da imagem ficam em `files/system/`
(temas, configs, serviços), os scripts de build em `files/scripts/` e a
fonte editável dos dotfiles em `dotfiles/`. Detalhes e decisões em
[docs/arquitetura.md](docs/arquitetura.md).

## Variantes

Seis imagens, publicadas no GHCR a cada build verde do
[workflow](.github/workflows/build.yml):

| Imagem | Base | Host |
|---|---|---|
| `ghcr.io/karll0s/kaurora` | Aurora stable | genérico |
| `ghcr.io/karll0s/kaurora-latest` | Aurora latest | genérico |
| `ghcr.io/karll0s/kaurora-dx` | Aurora DX | genérico |
| `ghcr.io/karll0s/kaurora-thinkpad` | Aurora stable | ThinkPad T14 Gen 2i |
| `ghcr.io/karll0s/kaurora-thinkpad-latest` | Aurora latest | ThinkPad T14 Gen 2i |
| `ghcr.io/karll0s/kaurora-thinkpad-dx` | Aurora DX | ThinkPad T14 Gen 2i |

## Hardware testado

| Dispositivo | Variante | Estado |
|---|---|---|
| ThinkPad T14 Gen 2i | `kaurora-thinkpad` | em teste no meu notebook |

É o único hardware onde eu rodo o kaurora de verdade. As variantes genéricas
buildam e publicam, mas não foram testadas por mim em outra máquina — se
você testar, me conta como foi.

## Instalação e uso

Num sistema atômico compatível (Aurora/Universal Blue), troque para a imagem
que quiser — no meu caso, a do ThinkPad:

```bash
sudo bootc switch --transport registry ghcr.io/karll0s/kaurora-thinkpad:latest
sudo reboot
```

### ISO instalável

Já no kaurora (a CLI do BlueBuild vem na imagem):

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

### Pós-instalação (conta existente, uma vez)

```bash
chsh -s /usr/bin/zsh
cp /etc/skel/.zshrc ~/.zshrc
cp -r /etc/skel/.config/fastfetch ~/.config/
sudo usermod -aG libvirt "$USER"
```

## O que vem na imagem

- Apps Flatpak padrão (ZapZap, Spotify, VS Code, Steam, OBS, Obsidian...)
- zsh + Oh My Zsh + Powerlevel10k, JetBrainsMono Nerd Font no sistema todo
- Papirus-Dark, cursor Bibata Original Classic Right, Konsole padrão
- TLP automático (sem tuned/ppd), zram de 50% da RAM
- Snapshots Btrfs semanais da home + scrub mensal, Btrfs Assistant
- Firefox RPM do Aurora + FirefoxPWA, Handy (ditado offline), kitty, Stacer,
  QEMU/KVM + libvirt
- Tailscale + SSH ligados por padrão, fastfetch com logo braille
- **Acesso remoto do dono embutido**: a imagem traz minha chave pública em
  `authorized_keys` no esqueleto de novos usuários
  (`files/system/usr/etc/skel/.ssh/authorized_keys`) e `sshd`/`tailscaled`
  habilitados — ou seja, quem instalar o kaurora como está concede acesso
  SSH a essa chave. Se for usar, remova/troque essa chave antes.
- Identidade kaurora: splash do Plasma, Plymouth com logo do firmware
  (BGRT), paleta própria ([docs/paleta.md](docs/paleta.md)), wallpapers
- chezmoi opcional para dotfiles

## Manutenção e rollback

Como o sistema é uma imagem, manutenção é trocar de imagem:

```bash
# atualizar para o build mais recente da variante atual
sudo bootc upgrade
sudo reboot

# voltar para a imagem anterior (se uma atualização quebrar algo)
sudo bootc rollback
sudo reboot

# ver em qual imagem estou e qual é a anterior
sudo bootc status
```

Meus dados ficam fora da imagem: a home tem snapshots Btrfs semanais
(mantenho os 4 últimos) e scrub mensal, configurados em `files/system/`.
Trocar de variante é o mesmo `bootc switch` da instalação, apontando para
outra imagem da tabela acima.

## Limitações (honestas)

- **Imagens sem assinatura**: o build roda com `--no-sign`; a assinatura com
  Cosign está adiada até eu gerar meu par de chaves e cadastrar o secret.
  Ou seja, hoje você confia no GHCR e neste repositório, sem verificação
  criptográfica da imagem.
- **Teste em andamento**: rodo o kaurora no meu ThinkPad e ainda estou
  validando o uso diário (boot, splash, Plymouth, energia). Espere arestas.
- **Um host só**: só o ThinkPad T14 Gen 2i tem módulo e teste reais.
- **Sem hibernação**: uso zram sem swap em disco, então hibernar não é uma
  opção nesta configuração.
- **Perfis ainda não existem**: gaming/minimal são planos, não recursos.

## Roadmap

- [x] Seis variantes buildando e publicando no GHCR
- [x] Identidade própria (logo, paleta, splash, Plymouth, wallpapers)
- [x] Snapshots da home + scrub, TLP, zram
- [ ] Terminar a validação no ThinkPad (uso diário)
- [ ] Assinatura das imagens com Cosign
- [ ] Tailscale + SSH confirmados no notebook
- [ ] Perfis ligáveis (gaming, minimal)
- [ ] Limpeza de apps da base Aurora
- [x] Validação estática no repo (`tests/validar.py`: YAML, estrutura,
  referências, clones fixados, segredos) — integração ao CI pendente
- [ ] Testes das variantes no CI (inspeção da imagem publicada)

Detalhe vivo em [docs/roadmap.md](docs/roadmap.md) e
[docs/pendencias.md](docs/pendencias.md).

## Documentação

- [Arquitetura e decisões](docs/arquitetura.md)
- [Identidade visual](docs/identidade-visual.md) · [Paleta de cores](docs/paleta.md)
- [Roadmap](docs/roadmap.md) · [Pendências](docs/pendencias.md)
- [Meus dotfiles](dotfiles/README.md)
- [Para IAs e contribuidores](AGENTS.md)

## Licença

Meu sistema é software livre sob a [GPL-3.0](LICENSE): pode usar, estudar e
modificar — derivados distribuídos continuam abertos na mesma licença.
