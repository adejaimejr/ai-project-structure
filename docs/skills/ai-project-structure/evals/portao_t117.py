#!/usr/bin/env python3
"""Portao da T-117 (spec 0009): revisao com as DEC-011 a DEC-018 do usuario (2026-12-04).

1. spec 0009: DEC-011 a DEC-018 presentes, DEC-010 marcada como substituida, T-117 listada, sem pergunta aberta sobre PHP;
2. a decisao de stack nao e mais opcional: `SKILL.md` e `stack.md` trazem os quatro degraus na ordem (usar framework ou
   nao, qual framework, qual variante, nenhum framework), "Avançar" adia e nunca autoriza o agente, a rota
   "analisa a stack" continua, e os evals 15 e 16 refletem isso;
3. Laravel PHP fora: nenhum arquivo da skill (SKILL.md, README, stack.md, frameworks/, evals 15 e 16, CHANGELOG da
   secao 2.16.0) o cita como candidato ou opcao;
4. Laravel Rust e a recomendacao inicial em `SKILL.md`, `stack.md` e `laravel.md`, com Go pelos criterios e a
   velocidade de build como criterio de menor peso;
5. o formato tem oito secoes: README dos frameworks, `FRAMEWORK_SECOES` do verificador, `laravel.md` e o CHANGELOG da skill;
6. as regras "teste verde nao basta", ler a documentacao instalada antes de codar e token de API aparecem em
   `stack.md` e `laravel.md`, com a lista de testes de seguranca do guard;
7. `portao_t112.py` e `portao_t113.py` verdes;
8. memoria: DECISIONS.md, CHANGELOG da raiz e SESSION.md registram a revisao, T-117 esta em TASKS.md com o portao
   como `(verifica:)`, a skill continua em 2.16.0 e a entrada antiga de DECISIONS nao deixa DEC-010 como pendente;
9. `--strict` na raiz sem erros nem avisos.
"""

import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portao_consenso_lib import ROOT, SKILL, check, ler, norm, resumo, validar  # noqa: E402

REF = SKILL / "references"
EVALS = SKILL / "evals"
GRAUS = ["usar framework ou nao", "qual framework", "qual variante", "nenhum framework"]


def na_ordem(texto, trechos):
    pos = -1
    for t in trechos:
        i = texto.find(t, pos + 1)
        if i < 0:
            return False
        pos = i
    return True


def rodar(nome):
    p = subprocess.run([sys.executable, str(EVALS / nome)], capture_output=True, text=True,
                       env={"PATH": "/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1"})
    ultima = (p.stdout.strip().splitlines() or [""])[-1]
    return p.returncode == 0, ultima


def main():
    spec = ler(ROOT / "docs" / "specs" / "0009-analise-de-stack.md")
    sn = norm(spec)
    decs = ["DEC-0%d" % n for n in range(11, 19)]
    dec10 = re.search(r"- \*\*DEC-010 \((.*?)\):\*\*", spec)
    check(all(("**%s (" % d) in spec for d in decs) and bool(dec10) and "substituida" in norm(dec10.group(1))
          and "- T-117:" in spec and "- DEC-010:" not in spec.split("## Perguntas Abertas")[-1].split("## Evidencia")[0],
          "1. spec 0009 com DEC-011 a DEC-018, DEC-010 substituida, T-117 listada e sem pergunta aberta sobre PHP")

    skill, stack = norm(ler(SKILL / "SKILL.md")), norm(ler(REF / "stack.md"))
    evals = {e["id"]: e for e in __import__("json").loads(ler(EVALS / "evals.json"))["evals"]}
    e15, e16 = norm(evals[15]["expected_output"] + evals[15]["prompt"]), norm(evals[16]["expected_output"])
    p6 = re.search(r"\*\*6\. qual a decisao de stack do projeto\?\*\*.*?(?=\n```)", skill, re.S)
    check(bool(p6) and na_ordem(p6.group(0), GRAUS[:3]) and "nenhum framework" in p6.group(0)
          and na_ordem(stack, ["## passo 3: decida em quatro degraus"] + ["1. **" + g for g in ["usar framework ou nao"]] + ["2. **qual framework", "3. **qual variante"])
          and "nunca decide sozinho" in stack and "avancar" in stack and "nunca autorizam" in stack
          and "## analisar a stack" in skill and "analisa a stack" in skill
          and "nao e opcional" in e15 and "nao e opcional" not in e16 and "nenhum framework" in e16 and "avancar" in e15,
          "2. decisao de stack nao opcional: quatro degraus na ordem em SKILL.md e stack.md, Avancar adia, rota analisa a stack, evals 15 e 16")

    arquivos = {
        "SKILL.md": skill, "README.md": norm(ler(SKILL / "README.md")), "stack.md": stack,
        "frameworks/README.md": norm(ler(REF / "frameworks" / "README.md")),
        "laravel.md": norm(ler(REF / "frameworks" / "laravel.md")), "eval 15": e15, "eval 16": e16,
    }
    ch = re.search(r"^## 2\.16\.0 - .*?(?=^## )", ler(SKILL / "CHANGELOG.md"), re.M | re.S)
    arquivos["CHANGELOG 2.16.0"] = norm(ch.group(0)) if ch else ""
    citam = []
    for nome, n in arquivos.items():
        n = re.sub(r"\s+", " ", n)
        if nome == "CHANGELOG 2.16.0":  # unica mencao admitida: diz que Laravel PHP nao faz parte da skill
            n = n.replace("laravel php nao faz parte da skill", "")
        if nome == "eval 15":  # o eval manda checar que PHP nao e citado
            n = n.replace("laravel php nao e citado", "")
        for m in re.finditer(r"laravel php|laravel boost|agent kit|\bphp\b", n):
            citam.append("%s:%s" % (nome, n[max(0, m.start() - 25):m.end() + 10].replace("\n", " ")))
    check(not citam and "nao faz parte da skill" in re.sub(r"\s+", " ", arquivos["CHANGELOG 2.16.0"]),
          "3. Laravel PHP fora da skill (SKILL.md, README, stack.md, frameworks/, evals 15 e 16; o CHANGELOG so diz que nao faz parte)",
          "; ".join(citam[:4]))

    lara = arquivos["laravel.md"]
    esc = re.search(r"^## Escolha Entre Variantes\s*$(.*?)(?=^## )", ler(REF / "frameworks" / "laravel.md"), re.M | re.S)
    e_n = norm(esc.group(1)) if esc else ""
    check("laravel rust" in skill and "prioridade" in skill and "laravel rust" in stack and "recomendacao inicial" in stack
          and "laravel go" in stack and "ponto de partida: laravel rust" in e_n and "menor peso" in e_n
          and "velocidade de build" in e_n and "quando nada aponta para outra, a recomendacao e laravel rust" in e_n
          and "decisao final e do usuario" in lara,
          "4. Laravel Rust como recomendacao inicial (SKILL.md, stack.md, laravel.md), Go pelos criterios, build de menor peso")

    verif = ler(EVALS / "verify_repository.py")
    secoes = re.search(r"FRAMEWORK_SECOES = \[(.*?)\]", verif, re.S)
    n_sec = len(re.findall(r'"[^"]+"', secoes.group(1))) if secoes else 0
    check(n_sec == 8 and '"Ecossistema"' in verif and "oito secoes" in arquivos["frameworks/README.md"]
          and re.search(r"^## Ecossistema\s*$", ler(REF / "frameworks" / "laravel.md"), re.M)
          and "oito secoes" in arquivos["CHANGELOG 2.16.0"] and "sete secoes" not in " ".join(arquivos.values()),
          "5. formato de oito secoes: README dos frameworks, FRAMEWORK_SECOES, laravel.md e CHANGELOG da skill", "%d secoes" % n_sec)

    laravel_txt = ler(REF / "frameworks" / "laravel.md")
    token = re.search(r"^### Token De API Para App Mobile Ou Desktop\s*$(.*)", laravel_txt, re.M | re.S)
    t_n = norm(token.group(1)) if token else ""
    check("teste verde nao basta" in stack and "teste verde nao basta" in lara and "acting_as" in stack and "actingas" in lara
          and "antes de escrever codigo" in stack and "antes de escrever codigo" in lara and "docs-path" in lara
          and "token de api" in stack and bool(token) and "nao trazem token de api pronto" in t_n
          and all(x in t_n for x in ("lacuna explicada", "sim dele", "docs/decisions.md", "token invalido", "revogado",
                                     "outro usuario", "revisao por outro modelo", "nulo")),
          "6. teste verde nao basta, ler a doc instalada antes de codar e token de API (guard com lacuna, sim, DECISIONS, testes e revisao) em stack.md e laravel.md")

    ok12, r12 = rodar("portao_t112.py")
    ok13, r13 = rodar("portao_t113.py")
    check(ok12 and ok13, "7. portao_t112.py e portao_t113.py verdes", "%s | %s" % (r12, r13))

    dec = ler(ROOT / "docs" / "DECISIONS.md")
    nova = re.search(r"^## 2026-12-04 - Decisao de stack no scaffold.*?(?=^## )", dec, re.M | re.S)
    dn = norm(nova.group(0)) if nova else ""
    velha = re.search(r"^## 2026-12-04 - Analise de stack opcional.*?(?=^## )", dec, re.M | re.S)
    vn = norm(velha.group(0)) if velha else ""
    tasks = ler(ROOT / "docs" / "TASKS.md")
    t117 = [l for l in tasks.splitlines() if re.search(r"\bT-117:", l)]
    ses = ler(ROOT / "docs" / "SESSION.md")
    topo = re.search(r"^## 2026-12-04 - .*?(?=^## )", ses, re.M | re.S)
    cr = ler(ROOT / "docs" / "CHANGELOG.md").split("\n## ", 2)[1]
    versao = re.search(r"^version:\s*(\S+)", ler(SKILL / "SKILL.md"), re.M)
    check(bool(nova) and all(x in dn for x in ("laravel php sai", "nenhum framework", "laravel rust", "ecossistema", "token", "teste verde nao basta", "nada foi publicado"))
          and "a ratificar pelo usuario" not in vn and "substituida" in vn
          and len(t117) == 1 and "portao_t117.py" in t117[0] and "(verifica:" in t117[0]
          and bool(topo) and "t-117" in norm(topo.group(0)) and "t-117" in norm(cr)
          and bool(versao) and versao.group(1).strip("\"'") == "2.16.0",
          "8. DECISIONS.md, CHANGELOG da raiz e SESSION.md registram a revisao; T-117 em TASKS.md com o portao em verifica; skill segue em 2.16.0",
          "versao=%s" % (versao.group(1) if versao else None))

    codigo, saida, _ = validar(ROOT, "--strict")
    check(codigo == 0, "9. raiz limpa em --strict", saida[-1] if saida else "")
    return resumo("T-117")


if __name__ == "__main__":
    sys.exit(main())
