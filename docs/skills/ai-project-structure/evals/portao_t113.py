#!/usr/bin/env python3
"""Portao da T-113 (spec 0009): `references/frameworks/laravel.md`.

1. as sete secoes do formato, na ordem, e so links https;
2. links oficiais das tres variantes (documentacao, releases, seguranca, repositorio) e do Boost, e so dominios oficiais;
3. regra de versao: arquivos do projeto (composer.json, go.mod, Cargo.toml) e "nunca" confiar no treino;
4. os doze recursos nativos, cada linha com pelo menos um link oficial;
5. linhas para QUALITY.md por variante (testes, formato, analise, auditoria) e STACK.md sem fixar versao;
6. convivencia com AGENTS.md (skills oficiais mandam em codigo e API, AGENTS.md em processo, memoria e verificacao) e o que o Agent Kit e;
7. ajuste do usuario: nenhum aviso de maturidade, "beta" nem "pre-1.0", e nenhum numero de versao fora de URL;
8. nao copia documentacao: arquivo curto, sem acento e sem travessao.
"""

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portao_consenso_lib import SKILL, check, ler, norm, resumo  # noqa: E402

ARQ = SKILL / "references" / "frameworks" / "laravel.md"
TRAVESSAO = chr(0x2014)
URL = re.compile(r"https?://[^\s)`,;]+")
SECOES = ["Quando Serve", "Links Oficiais", "Regra De Versao", "Recursos Nativos", "Guias E Skills Oficiais",
          "Linhas Para STACK.md E QUALITY.md", "Escolha Entre Variantes"]
OFICIAIS = ("https://laravel.com/", "https://github.com/laravel/", "https://packagist.org/packages/laravel/",
            "https://pkg.go.dev/go.laravel.com", "https://trust.laravel.com")
OBRIGATORIAS = [
    "https://laravel.com/php/docs", "https://laravel.com/php/docs/releases", "https://laravel.com/php/docs/upgrade",
    "https://github.com/laravel/framework/releases", "https://github.com/laravel/framework/security/advisories",
    "https://laravel.com/go/docs", "https://github.com/laravel/go/releases", "https://github.com/laravel/go/security/advisories",
    "https://laravel.com/rust/docs", "https://github.com/laravel/rust/releases", "https://github.com/laravel/rust/security/advisories",
    "https://laravel.com/php/docs/boost", "https://github.com/laravel/boost",
    "https://laravel.com/go/docs/development", "https://laravel.com/rust/docs/development",
]
RECURSOS = ["autenticacao", "login social", "autorizacao", "validacao", "modelos e acesso a dados (orm)", "migrations", "cache",
            "armazenamento de arquivos", "filas", "notificacoes", "e-mail", "agendamento", "testes"]


def main():
    texto = ler(ARQ) if ARQ.is_file() else ""
    n = norm(texto)
    urls = [u.rstrip(".") for u in URL.findall(texto)]
    check(re.findall(r"^## (.+?)\s*$", texto, re.M) == SECOES and not [u for u in urls if u.startswith("http://")],
          "1. sete secoes do formato, na ordem, e so links https")
    faltando = [u for u in OBRIGATORIAS if u not in urls]
    fora = sorted({u for u in urls if not u.startswith(OFICIAIS)})
    check(not faltando and not fora, "2. links oficiais das tres variantes e do Boost, so dominios oficiais",
          "faltando=%s fora=%s" % (faltando, fora))
    check(all(a in texto for a in ("composer.json", "go.mod", "Cargo.toml")) and "nunca confie na versao que lembra do treino" in n
          and "documentacao da versao instalada" in n,
          "3. regra de versao: arquivos do projeto, nunca o treino, doc da versao instalada")
    sec = re.search(r"^## Recursos Nativos\s*$(.*?)(?=^## )", texto, re.M | re.S)
    linhas = [l for l in (sec.group(1) if sec else "").splitlines() if l.startswith("- ")]
    sem = [r for r in RECURSOS if not any(norm(l).startswith("- " + r) and "https://laravel.com/" in l for l in linhas)]
    check(not sem, "4. os recursos nativos, cada linha com link oficial", ", ".join(sem))
    q = norm(re.search(r"^## Linhas Para STACK.*?(?=^## )", texto, re.M | re.S).group(0)) if re.search(r"^## Linhas Para STACK", texto, re.M) else ""
    check(all(c in q for c in ("php artisan test", "pint", "composer audit", "go test ./...", "go vet ./...", "govulncheck",
                               "cargo test", "cargo clippy", "cargo audit", "cargo fmt"))
          and "versao instalada" in q and "(verifica:" in q and "framework nao dispensa teste" in q,
          "5. linhas de QUALITY.md por variante (teste, formato, analise, auditoria), versao lida do projeto e verifica")
    check("agent kit" in n and "construir" in n and "laravel boost" in n and ".agents/skills" in n
          and "codigo e api" in n and "processo, memoria e verificacao" in n and "nao duplique" in n,
          "6. convivencia: skills oficiais mandam em codigo e API, AGENTS.md em processo, memoria e verificacao; Agent Kit explicado")
    sem_url = URL.sub("", texto)
    check(not re.search(r"\bbeta\b|pre-1\.0|maturidade, estabilidade|instavel", n) and not re.search(r"\b\d+\.\d+(\.\d+)?\b|\b\d+\.x\b", sem_url),
          "7. sem aviso de maturidade, beta ou pre-1.0 e sem numero de versao fora de URL",
          ", ".join(sorted(set(re.findall(r"\b\d+\.\d+(?:\.\d+)?\b|\b\d+\.x\b", sem_url)))))
    check(len(texto.splitlines()) <= 140 and texto.isascii() and TRAVESSAO not in texto,
          "8. arquivo curto (ate 140 linhas), ASCII e sem travessao", "%d linhas" % len(texto.splitlines()))
    return resumo("T-113")


if __name__ == "__main__":
    sys.exit(main())
