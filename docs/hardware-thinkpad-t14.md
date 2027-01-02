# Validação de hardware — ThinkPad T14 Gen 2i

Checklist datado da Fase 5. Regra: nada é "validado" só porque existe na
configuração — só entra como testado com data, imagem e resultado observados.

**Estado em 02/01/2027:** teste real iniciado; os bugs de
wallpapers/splash/Plymouth encontrados foram corrigidos e republicados, mas o
**reteste após a correção ainda não foi registrado**. Todo o resto abaixo
está **não testado** de forma registrada.

| Item | Data | Imagem (variante/tag/digest) | Resultado | Observações |
|---|---|---|---|---|
| Boot + login (KDE Plasma/Wayland) | — | — | não testado (registrado) | uso inicial relatado, sem registro datado |
| Plymouth (BGRT + watermark) pós-correção | — | — | não testado | correção publicada, reteste pendente |
| Splash do Plasma pós-correção | — | — | não testado | idem |
| Wallpapers kaurora pós-correção | — | — | não testado | idem |
| Wi-Fi | — | — | não testado | |
| Bluetooth | — | — | não testado | |
| Áudio (alto-falante/microfone/fone) | — | — | não testado | |
| Vídeo (aceleração Intel, vídeo externo) | — | — | não testado | intel-media-driver via RPM Fusion |
| Suspensão/retomada | — | — | não testado | sem hibernação por design (zram) |
| Bateria + TLP (limites de carga) | — | — | não testado | |
| PlasmaVantage (funções no ThinkPad) | — | — | não testado | widget é focado em Legion/IdeaPad |
| Fingerprint (fprintd) | — | — | não testado | |
| Btrfs: snapshots da home + scrub | — | — | não testado | timers na imagem |
| zram | — | — | não testado | |
| Tailscale + SSH | — | — | não testado | aprovar dispositivo pendente |
| bootc upgrade + rollback | — | — | não testado | ver [rollback.md](rollback.md) |
| Screenshots reais do sistema | — | — | pendente | para README/site |

Ao testar: preencher a linha, anotar a imagem exata (`bootc status`) e
qualquer problema + solução. Screenshots vão para `assets/` quando existirem.
