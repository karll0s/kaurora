# Assinatura das imagens com Cosign

**Estado em 02/01/2027: implementado.** O dono gerou o par de chaves
localmente, cadastrou a privada como secret `SIGNING_SECRET`, a pública
está em `cosign.pub` na raiz do repo e o módulo `signing` está ativo em
`modules/common.yml`. A chave privada nunca entrou no Git nem em chat.

Para verificar uma imagem:

```bash
cosign verify --key cosign.pub ghcr.io/karll0s/kaurora:latest
```

## Estratégia escolhida

Chave própria (keypair Cosign) em vez de keyless: simples, funciona com o
BlueBuild sem depender de OIDC, e a verificação pública é um arquivo só
(`cosign.pub`). O workflow já tem `id-token: write`, então migrar para
keyless no futuro continua possível.

## Como foi feito (na ordem)

1. **Dono gera o par de chaves localmente** (no notebook, nunca no CI):
   `cosign generate-key-pair` → `cosign.key` (privada, com senha) e
   `cosign.pub` (pública). Guardar a privada em local seguro com backup.
2. **Cadastrar o secret**: conteúdo de `cosign.key` como secret
   `SIGNING_SECRET` no GitHub (o workflow já referencia
   `cosign_private_key: ${{ secrets.SIGNING_SECRET }}`). A senha da chave,
   se houver, vai como secret separado conforme o BlueBuild pedir.
3. **Commitar `cosign.pub`** na raiz do repo (pública, pode e deve ser
   versionada) e descomentar `- type: signing` em `modules/common.yml`.
4. **Remover `--no-sign`** do `build_opts` em `.github/workflows/build.yml`.
5. **Validar**: após o primeiro build assinado, verificar de fora:
   `cosign verify --key cosign.pub ghcr.io/karll0s/kaurora:latest`
   (e nas demais variantes), registrando data e resultado aqui.
6. **Documentar para terceiros** no README/site: comando de verificação e
   onde pegar a chave pública. Opcional depois: política de verificação no
   próprio sistema (`/etc/containers/policy.json`).

## Validação

A verificação externa (`cosign verify`) deve ser registrada aqui com data e
resultado após o primeiro build assinado publicar.
