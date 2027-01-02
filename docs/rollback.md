# Atualização, rollback e recuperação

Procedimento documentado. **Estado honesto em 02/01/2027: documentado, ainda
não validado de ponta a ponta** — nenhum rollback real foi executado e
registrado até aqui.

## Procedimento (bootc)

```bash
sudo bootc status     # imagem atual e anterior
sudo bootc upgrade    # baixa o build mais recente da variante
sudo reboot
sudo bootc rollback   # volta para a implantação anterior
sudo reboot
```

- Dados pessoais ficam fora da imagem (home com snapshots Btrfs semanais);
  rollback troca o sistema, não a home.
- Limite conhecido: o rollback volta **uma** implantação. Se duas
  atualizações seguidas quebrarem, a saída é `bootc switch` para uma tag
  anterior conhecida ou reinstalação.
- Recuperação de boot quebrado: escolher a implantação anterior no menu do
  bootloader (OSTree mantém a anterior selecionável), quando ele aparece.

## Plano de validação (não executado)

1. **VM primeiro** (QEMU/KVM): instalar uma variante, `bootc upgrade`,
   quebrar algo de propósito (ex.: serviço essencial mascarado numa imagem
   de teste), `bootc rollback`, registrar resultado e tempo.
2. **Notebook depois, com aprovação do dono**: upgrade real seguido de
   rollback real, registrando data, imagens envolvidas e comportamento dos
   dados persistentes em [hardware-thinkpad-t14.md](hardware-thinkpad-t14.md).
3. Só depois disso o README pode trocar "rollback documentado" por
   "rollback validado".
