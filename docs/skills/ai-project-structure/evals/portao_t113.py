#!/usr/bin/env python3
"""Portao da T-113 (spec 0009, ajustado pelas DEC-011 a DEC-018): `references/frameworks/laravel.md`.

1. as oito secoes do formato, na ordem (a oitava, Ecossistema), e so links https;
2. links oficiais de Rust e Go (documentacao, repositorio do framework com tags, seguranca e atualizacao; esqueleto
   so para o esqueleto; pkg.go.dev, docs.rs, security@laravel.com), so dominios oficiais, e nenhuma mencao a Laravel PHP, Boost ou Agent Kit;
3. regra de versao: arquivos do projeto (go.mod, Cargo.toml), "nunca" confiar no treino, ler a documentacao da
   versao instalada antes de codar (docs-path ou a tag);
4. os recursos nativos, cada linha com link oficial de Go e de Rust;
5. linhas para QUALITY.md por variante (testes, formato, analise, auditoria), a regra "teste verde nao basta"
   (sem ActingAs/acting_as como unica prova) e STACK.md sem fixar versao;
6. convivencia com AGENTS.md (skills oficiais mandam em codigo e API, AGENTS.md em processo, memoria e verificacao);
7. "Armadilhas Conhecidas" dos pilotos (500 sem guard, Postgres e DATABASE_URL, exemplos desatualizados no Rust) com
   instrucao de reconferir; escolha entre variantes com Laravel Rust como ponto de partida e velocidade de build de menor peso;
8. Ecossistema: Inertia, Vite, broadcasting e Reverb, Laravel Cloud e Cloud MCP, starters oficiais, Tauri 2, Wails,
   Flutter e React Native, e a regra do token de API (guard so com lacuna explicada, sim do usuario, DECISIONS.md,
   testes de seguranca, revisao por outro modelo, nunca guard que devolve nulo);
9. sem aviso de maturidade, "beta" nem "pre-1.0", sem numero de versao fora de URL;
10. arquivo curto (ate 190 linhas), ASCII e sem travessao.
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
          "Linhas Para STACK.md E QUALITY.md", "Escolha Entre Variantes", "Ecossistema"]
OFICIAIS = ("https://laravel.com/", "https://github.com/laravel/", "https://pkg.go.dev/go.laravel.com", "https://trust.laravel.com",
            "https://docs.rs/laravel-rust", "https://crates.io/api/v1/crates/laravel-rust",
            "https://inertiajs.com", "https://vite.dev", "https://viteplus.dev", "https://v2.tauri.app/",
            "https://github.com/tauri-apps/tauri", "https://github.com/wailsapp/wails", "https://flutter.dev", "https://reactnative.dev")
OBRIGATORIAS = [
    "https://laravel.com/rust/docs", "https://laravel.com/go/docs", "https://laravel.com/rust/docs/development", "https://laravel.com/go/docs/development",
    "https://github.com/laravel/rust-framework", "https://github.com/laravel/rust-framework/tags", "https://github.com/laravel/rust-framework/security/advisories",
    "https://github.com/laravel/rust-framework/security/policy", "https://github.com/laravel/rust-framework/blob/0.x/UPGRADE.md",
    "https://github.com/laravel/go-framework", "https://github.com/laravel/go-framework/tags", "https://github.com/laravel/go-framework/security/advisories",
    "https://github.com/laravel/go-framework/security/policy",
    "https://github.com/laravel/rust", "https://github.com/laravel/rust/releases", "https://github.com/laravel/go", "https://github.com/laravel/go/releases",
    "https://pkg.go.dev/go.laravel.com", "https://docs.rs/laravel-rust", "https://github.com/laravel/.github/blob/main/SECURITY.md",
    "https://laravel.com/go/docs/authentication#stateless-authentication", "https://laravel.com/rust/docs/authentication#request-guards",
    "https://laravel.com/go/docs/inertia", "https://laravel.com/rust/docs/inertia", "https://inertiajs.com", "https://laravel.com/go/docs/vite",
    "https://vite.dev", "https://laravel.com/go/docs/broadcasting", "https://laravel.com/rust/docs/websockets", "https://github.com/laravel/reverb",
    "https://github.com/laravel/echo", "https://laravel.com/cloud", "https://laravel.com/cloud/docs/mcp-server",
    "https://github.com/laravel/laravel-rust-flux-react", "https://github.com/laravel/cloud-starter-laravel-rust",
    "https://github.com/laravel/cloud-starter-laravel-go", "https://v2.tauri.app/", "https://github.com/wailsapp/wails",
    "https://flutter.dev", "https://reactnative.dev",
]
RECURSOS = ["autenticacao", "login social", "autorizacao", "validacao", "modelos e acesso a dados (orm)", "migrations", "cache",
            "armazenamento de arquivos", "filas", "notificacoes", "e-mail", "agendamento", "testes", "protecao csrf", "limite de requisicoes"]


def main():
    texto = ler(ARQ) if ARQ.is_file() else ""
    n = norm(texto)
    urls = [u.rstrip(".") for u in URL.findall(texto)]
    check(re.findall(r"^## (.+?)\s*$", texto, re.M) == SECOES and not [u for u in urls if u.startswith("http://")],
          "1. oito secoes do formato, na ordem (a oitava e Ecossistema), e so links https")
    faltando = [u for u in OBRIGATORIAS if u not in urls]
    fora = sorted({u for u in urls if not u.startswith(OFICIAIS)})
    php = [u for u in urls if "/php" in u or "composer" in u or "packagist" in u or "boost" in u]
    check(not faltando and not fora and not php and not re.search(r"\bphp\b|laravel boost|agent kit|composer", n),
          "2. links oficiais de Rust e Go (framework, esqueleto, pacote, seguranca), so dominios oficiais, nada de Laravel PHP, Boost ou Agent Kit",
          "faltando=%s fora=%s php=%s" % (faltando, fora, php))
    check(all(a in texto for a in ("go.mod", "Cargo.toml", "Cargo.lock", "docs-path.sh")) and "nunca confie na versao que lembra do treino" in n
          and "documentacao da versao instalada antes de escrever codigo" in n and "zero apis" in n,
          "3. regra de versao: arquivos do projeto, nunca o treino, ler a doc da versao instalada antes de codar")
    sec = re.search(r"^## Recursos Nativos\s*$(.*?)(?=^## )", texto, re.M | re.S)
    linhas = [l for l in (sec.group(1) if sec else "").splitlines() if l.startswith("- ")]
    sem = [r for r in RECURSOS if not any(norm(l).startswith("- " + r) and "https://laravel.com/go/docs/" in l and "https://laravel.com/rust/docs/" in l for l in linhas)]
    check(not sem, "4. os recursos nativos, cada linha com link oficial de Go e de Rust", ", ".join(sem))
    q = norm(re.search(r"^## Linhas Para STACK.*?(?=^## )", texto, re.M | re.S).group(0)) if re.search(r"^## Linhas Para STACK", texto, re.M) else ""
    check(all(c in q for c in ("go test ./...", "go vet ./...", "govulncheck", "cargo test", "cargo clippy", "cargo audit", "cargo fmt"))
          and "versao instalada" in q and "(verifica:" in q and "framework nao dispensa teste" in q
          and "teste verde nao basta" in q and "actingas" in q and "acting_as" in q and "unica prova" in q,
          "5. linhas de QUALITY.md por variante, versao lida do projeto, teste verde nao basta (sem ActingAs como unica prova) e verifica")
    check(".agents/skills" in n and "codigo e api" in n and "processo, memoria e verificacao" in n and "nao duplique" in n,
          "6. convivencia: skills oficiais mandam em codigo e API, AGENTS.md em processo, memoria e verificacao")
    arm = re.search(r"^### Armadilhas Conhecidas\s*$(.*?)(?=^##)", texto, re.M | re.S)
    a_n = norm(arm.group(1)) if arm else ""
    esc = re.search(r"^## Escolha Entre Variantes\s*$(.*?)(?=^## )", texto, re.M | re.S)
    e_n = norm(esc.group(1)) if esc else ""
    check(bool(arm) and "500" in a_n and "401" in a_n and "database_url" in a_n and "postgres" in a_n and "sqlite" in a_n
          and "i64" in a_n and "u64" in a_n and "reconfira" in a_n and "2026-12-04" in a_n
          and "ponto de partida: laravel rust" in e_n and "menor peso" in e_n and "clientes do projeto" in e_n
          and "desktop" in e_n and "mobile" in e_n and "robustez" in e_n,
          "7. Armadilhas Conhecidas (500, Postgres e DATABASE_URL, SQLite, i64 e u64, data e reconferir) e Escolha Entre Variantes com Rust de ponto de partida e build de menor peso")
    eco = re.search(r"^## Ecossistema\s*$(.*)", texto, re.M | re.S)
    c = norm(eco.group(1)) if eco else ""
    check(all(x in c for x in ("inertia", "react, vue ou svelte", "vite", "broadcasting", "reverb", "echo", "laravel cloud", "cloud mcp",
                               "starter", "tauri 2", "wails", "flutter", "react native", "nao trazem token de api pronto",
                               "request guard", "lacuna explicada", "docs/decisions.md", "token invalido", "revogado", "outro usuario",
                               "revisao por outro modelo", "nulo", "avise o usuario"))
          and re.search(r"mobile ou desktop", c),
          "8. Ecossistema: Inertia, Vite, tempo real, Cloud e Cloud MCP, starters, Tauri 2, Wails, Flutter, React Native e a regra do token de API")
    sem_url = URL.sub("", texto)
    check(not re.search(r"\bbeta\b|pre-1\.0|maturidade, estabilidade|instavel", n) and not re.search(r"\b\d+\.\d+(\.\d+)?\b|\b\d+\.x\b", sem_url),
          "9. sem aviso de maturidade, beta ou pre-1.0 e sem numero de versao fora de URL",
          ", ".join(sorted(set(re.findall(r"\b\d+\.\d+(?:\.\d+)?\b|\b\d+\.x\b", sem_url)))))
    check(len(texto.splitlines()) <= 190 and texto.isascii() and TRAVESSAO not in texto,
          "10. arquivo curto (ate 190 linhas), ASCII e sem travessao", "%d linhas" % len(texto.splitlines()))
    return resumo("T-113")


if __name__ == "__main__":
    sys.exit(main())
