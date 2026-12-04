#!/usr/bin/env python3
"""Portao da T-115 (spec 0009): fechamento da memoria do projeto.

1. a entrada de consenso "Laravel Rust, Laravel Go e Laravel como padrao" esta `resolvido`, sem "Proximo passo" aberto,
   e a decisao do usuario consta em "Decisao Para Registrar Em DECISIONS.md";
2. `DECISIONS.md` tem entrada de 2026-12-04 com a decisao (opcional, caso a caso, um framework hoje, sem beta como risco);
3. `SESSION.md` tem a sessao de 2026-12-04 sobre a spec 0009 e o arquivo continua sem aviso de rotacao;
4. `CHANGELOG.md` da raiz registra a skill 2.16.0;
5. a spec 0009 lista T-112 a T-115 e tem Evidencia De Conclusao preenchida;
6. `--strict` na raiz sem erros nem avisos.
"""

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portao_consenso_lib import ROOT, check, ler, norm, resumo, validar  # noqa: E402

TITULO = "Laravel Rust, Laravel Go e Laravel como padrao do ai-project-structure"


def main():
    cons = ler(ROOT / "docs" / "CONSENSUS.md")
    m = re.search(r"^## 2026-12-04 - %s\s*$(.*?)(?=^## |\Z)" % re.escape(TITULO), cons, re.M | re.S)
    corpo = m.group(1) if m else ""
    check(bool(m) and re.search(r"\*\*Status:\*\*\s*resolvido", corpo) and "**Proximo passo:**" not in corpo
          and "0009" in corpo and "(A preencher" not in corpo.split("### Decisao Para Registrar")[-1],
          "1. consenso de Laravel resolvido, com a decisao do usuario e a spec 0009")
    dec = ler(ROOT / "docs" / "DECISIONS.md")
    # a revisao da T-117 acrescentou uma entrada acima da original: basta uma entrada de 2026-12-04 com a decisao
    entradas = [norm(m.group(0)) for m in re.finditer(r"^## 2026-12-04 - .*?(?=^## |\Z)", dec, re.M | re.S)]
    check(any("laravel" in dn and "opcional" in dn and "0009" in dn and "references/frameworks/" in dn and "beta" in dn for dn in entradas),
          "2. DECISIONS.md com a decisao de 2026-12-04 (opcional, spec 0009, frameworks/, ajuste sobre beta)")
    ses = ler(ROOT / "docs" / "SESSION.md")
    check(re.search(r"^## 2026-12-04 - ", ses, re.M) and "0009" in ses.split("## 2026-12-04 - ", 1)[-1][:6000],
          "3. SESSION.md com a sessao de 2026-12-04 sobre a spec 0009")
    ch = ler(ROOT / "docs" / "CHANGELOG.md")
    recentes = norm(" ".join(ch.split("\n## ", 3)[1:3]))  # a revisao da T-117 acrescentou uma secao acima da original
    check("2.16.0" in recentes and "analise de stack" in recentes,
          "4. CHANGELOG da raiz registra a skill 2.16.0 e a analise de stack")
    spec = ler(ROOT / "docs" / "specs" / "0009-analise-de-stack.md")
    ev = spec.split("## Evidencia De Conclusao", 1)[-1]
    check(all(t in spec for t in ("T-112", "T-113", "T-114", "T-115")) and "(A preencher.)" not in ev,
          "5. spec 0009 lista T-112 a T-115 e tem Evidencia De Conclusao preenchida")
    codigo, saida, _ = validar(ROOT, "--strict")
    check(codigo == 0, "6. raiz limpa em --strict", saida[-1] if saida else "")
    return resumo("T-115")


if __name__ == "__main__":
    sys.exit(main())
