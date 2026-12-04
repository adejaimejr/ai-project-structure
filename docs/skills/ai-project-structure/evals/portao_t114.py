#!/usr/bin/env python3
"""Portao da T-114 (spec 0009): regra no core, bump 2.16.0, verificador, evals, README e CHANGELOG.

1. versao coerente em 2.16.0 ou acima (frontmatter, prosa, marcadores, secao mais recente do CHANGELOG), com os
   marcadores do `AGENTS.md` da raiz na mesma versao;
2. as tres linhas da regra em "Como Trabalhar" do core do template, e o core da raiz identico ao do template;
3. um projeto montado dos assets (minimal, sem STACK.md) fica limpo no validador em `--strict`;
4. CHANGELOG da skill, secao 2.16.0, cita `references/stack.md`, `references/frameworks/`, pergunta 6 e o conserto do BASH_ENV;
5. README da skill lista `stack.md` e `frameworks/`;
6. `evals.json` tem os evals 15 e 16 sobre a analise de stack; o verificador tem a etapa `verificar_frameworks`;
7. a raiz (`--strict`) sem erros nem avisos e o verificador em exit 0.
"""

import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portao_consenso_lib import ASSETS, ROOT, SKILL, check, ler, montar, norm, resumo, validar, verify_ok, versao_coerente  # noqa: E402

NOVA = "2.16.0"
CORE = re.compile(r"<!--\s*ai-project-structure:core:start.*?ai-project-structure:core:end\s*-->", re.S)


def main():
    versao, ok_versao, recente, detalhe = versao_coerente(NOVA)
    marc_raiz = set(re.findall(r"ai-project-structure:(?:core|specs|loop|github):start\s+v(\d+\.\d+\.\d+)", ler(ROOT / "AGENTS.md")))
    marc_gh = set(re.findall(r"github:start\s+v(\d+\.\d+\.\d+)", ler(ASSETS / "partials" / "AGENTS-github-block.md")))
    check(ok_versao and marc_raiz == {versao} and marc_gh == {versao}, "1. versao coerente em %s ou acima, raiz e partial github na mesma" % NOVA,
          "%s; raiz=%s github=%s" % (detalhe, sorted(marc_raiz), sorted(marc_gh)))

    tmpl, raiz = ler(ASSETS / "AGENTS.md"), ler(ROOT / "AGENTS.md")
    trabalhar = re.search(r"^## Como Trabalhar\s*$(.*?)(?=^## )", tmpl, re.M | re.S)
    t = norm(trabalhar.group(1)) if trabalhar else ""
    regra = ("antes de criar infraestrutura (autenticacao, autorizacao, orm, migrations, cache, storage, filas, e-mail, notificacoes, agendamento, testes), confira `docs/stack.md`",
             "quando a stack trouxer guias ou agent skills oficiais, siga-os para codigo e api; este arquivo governa processo, memoria e verificacao.",
             "nunca escreva criptografia, hash de senha ou sessao a mao.")
    c_t, c_r = CORE.search(tmpl), CORE.search(raiz)
    check(all(r in t for r in regra) and bool(c_t and c_r and c_t.group(0) == c_r.group(0)),
          "2. as tres linhas da regra em Como Trabalhar e core da raiz identico ao do template")

    with tempfile.TemporaryDirectory() as tmp:
        proj = montar(tmp, "limpo")
        codigo, saida, _ = validar(proj, "--strict")
        check(codigo == 0, "3. projeto montado dos assets limpo em --strict", saida[-1] if saida else "")

    secao = re.search(r"^## %s - .*?(?=^## )" % re.escape(NOVA), ler(SKILL / "CHANGELOG.md"), re.M | re.S)
    s = secao.group(0) if secao else ""
    check(all(x in s for x in ("references/stack.md", "references/frameworks/", "pergunta 6", "BASH_ENV")),
          "4. CHANGELOG da skill, secao %s, cita stack.md, frameworks/, pergunta 6 e o BASH_ENV" % NOVA)
    rd = ler(SKILL / "README.md")
    check("stack.md" in rd and "frameworks/" in rd, "5. README da skill lista stack.md e frameworks/")

    import json
    evals = {e["id"]: e for e in json.loads(ler(SKILL / "evals" / "evals.json"))["evals"]}
    check(all(i in evals and "references/stack.md" in evals[i]["expected_output"] for i in (15, 16))
          and "def verificar_frameworks" in ler(SKILL / "evals" / "verify_repository.py"),
          "6. evals 15 e 16 sobre a analise de stack e etapa verificar_frameworks no verificador")

    codigo, saida, _ = validar(ROOT, "--strict")
    ok, detalhe_v = verify_ok()
    check(codigo == 0 and ok, "7. raiz limpa em --strict e verificador em exit 0", "%s; %s" % (saida[-1] if saida else "", detalhe_v))
    return resumo("T-114")


if __name__ == "__main__":
    sys.exit(main())
