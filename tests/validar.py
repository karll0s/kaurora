#!/usr/bin/env python3
"""Validação estática do kaurora: YAML, estrutura, referências e segredos.
Rápido e sem rede — feito para rodar local e no CI antes do build."""
import re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
erros = []
def erro(msg): erros.append(msg)

# 1) Todo YAML de recipes/modules parseia
yamls = sorted((ROOT/"recipes").glob("*.yml")) + sorted((ROOT/"modules").rglob("*.yml"))
for p in yamls:
    try: yaml.safe_load(p.read_text())
    except Exception as e: erro(f"YAML inválido: {p.relative_to(ROOT)}: {e}")

# 2) Recipes: 6 variantes, campos obrigatórios, from-file existe
recipes = sorted((ROOT/"recipes").glob("*.yml"))
if len(recipes) != 6: erro(f"esperadas 6 recipes, achei {len(recipes)}")
for p in recipes:
    d = yaml.safe_load(p.read_text()) or {}
    for campo in ("name", "base-image", "image-version", "modules"):
        if campo not in d: erro(f"{p.name}: falta '{campo}'")
    for m in d.get("modules", []):
        if isinstance(m, dict) and "from-file" in m:
            alvo = (p.parent / m["from-file"]).resolve()
            if not alvo.exists(): erro(f"{p.name}: from-file inexistente: {m['from-file']}")

# 3) Módulos: scripts referenciados existem; clones git fixados em commit;
#    downloads diretos com versão na URL
texto_modulos = ""
for p in sorted((ROOT/"modules").rglob("*.yml")):
    texto_modulos += p.read_text() + "\n"
    d = yaml.safe_load(p.read_text()) or {}
    for m in d.get("modules", []):
        if isinstance(m, dict) and m.get("type") == "script":
            for s in m.get("scripts", []):
                if not (ROOT/"files"/"scripts"/s).exists():
                    erro(f"{p.name}: script inexistente: files/scripts/{s}")
for url in re.findall(r"git clone[^\"'\n]*", texto_modulos):
    pass  # a checagem de pin é por snippet, abaixo
for linha in texto_modulos.splitlines():
    if "git clone" in linha and "checkout" not in linha:
        erro(f"clone git sem commit fixado: {linha.strip()[:100]}")
    for url in re.findall(r"https://\S+?\.(?:rpm|tar\.xz|tar\.gz)", linha):
        if not re.search(r"v?\d+\.\d+", url):
            erro(f"download sem versão fixada na URL: {url}")

# 4) Estrutura mínima
for rel in ("files/system", "files/scripts", "docs", "README.md", "LICENSE"):
    if not (ROOT/rel).exists(): erro(f"estrutura: falta {rel}")

# 5) Sem segredos óbvios versionados
padroes = [r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
           r"ghp_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{30,}"]
for p in ROOT.rglob("*"):
    if p.is_file() and ".git" not in p.parts and p.suffix in (".yml",".yaml",".md",".sh",".py",".json",".toml",""):
        try: t = p.read_text(errors="ignore")
        except Exception: continue
        for pad in padroes:
            if re.search(pad, t): erro(f"possível segredo em {p.relative_to(ROOT)}")

if erros:
    print("FALHOU:"); [print(" -", e) for e in erros]; sys.exit(1)
print(f"OK: {len(recipes)} recipes, {len(yamls)} YAMLs, estrutura e referências válidas, sem segredos óbvios.")
