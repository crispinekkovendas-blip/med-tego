# -*- coding: utf-8 -*-
"""Gera os PDFs do caderno com o Chrome sem janela: um por área (não há PDF
completo: cada apostila é uma área, paginada, com o índice dizendo a página
de cada ficha).

    python ferramentas/pdf.py            -> pdf/caderno-<area>.pdf, um por área
    python ferramentas/pdf.py cm         -> só o de Clínica Médica

Cada área é impressa DUAS vezes: a primeira para ler, com o PyMuPDF, em que
página cada ficha começou (a etiqueta "PROVA ANO · Questão NN" só sai no
cabeçalho da ficha); a segunda com essas páginas na URL (?paginas=6,10,…),
que o caderno escreve no índice (mapa de temas e gabarito) no lugar da
estimativa do navegador. Depois confere o PDF final: o rodapé "Página 1 de
N" bate com o número de páginas e o índice bate com as fichas. Sai 1 se
algo não bater.

Cada questão começa no alto de uma página (2026-12-01). A 1ª passada também
mede, ficha a ficha, o branco no pé da última página dela (o ponto mais baixo
pintado na área útil — texto, imagem ou traço que não seja fundo branco); a
2ª passa esses milímetros pela URL (?sobra=…, menos FOLGA_MM), e o caderno os
soma à pauta "Minhas anotações": o quadriculado vai até o fim da folha. A
conferência exige cada ficha no alto da sua página (cabeçalho a até
TOPO_MAX_MM do topo), nas mesmas páginas da 1ª passada, e no máximo
SOBRA_MAX_MM em branco no pé da última página de cada uma. Quando a pauta
cresce, o Chrome às vezes a reparte de outro jeito entre as páginas e ainda
sobra branco: da 3ª passada em diante (até MAX_PASSADAS) a ficha que ficou
com branco ganha o que faltou; a que empurrar a ficha seguinte para outra
página volta ao tamanho anterior e não cresce mais. A primeira ficha vem
embaixo do divisor da área, que tem DIVISOR_MM a mais no alto da página.

As opções do caderno vão pela URL (?area=ped&materia=pagina…), que caderno.js
lê sem gravar; o padrão é Sobre a matéria depois do comentário, com figuras
e quadriculado. O caderno é servido por um http.server local (o file:// não serve para
o banco.js nem para as figuras) e impresso por um perfil próprio do Chrome,
para não brigar com o Chrome aberto. As páginas são contadas com PyMuPDF.
"""
import os, subprocess, sys, time, socket, urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
AREAS = ["obst", "gine", "onco", "repro", "masto"]
# só as áreas que já estão em meta.areas são impressas: as outras dariam um caderno vazio
PORTA = 8765
# perfil novo a cada corrida: o cache do Chrome guardava o caderno velho de
# 127.0.0.1:8765 (o http.server não manda cabeçalho de cache) e a página saía vazia
import tempfile
PERFIL = tempfile.mkdtemp(prefix="tego-pdf-chrome-")

def servidor():
    p = subprocess.Popen([sys.executable, "-m", "http.server", str(PORTA), "--bind", "127.0.0.1"], cwd=RAIZ,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(50):
        try:
            with socket.create_connection(("127.0.0.1", PORTA), timeout=0.2): return p
        except OSError: time.sleep(0.1)
    p.kill(); raise SystemExit("o http.server não subiu")

def meta_js():
    import json
    m = subprocess.run(["node", "-e", "console.log(JSON.stringify(require(%s)))" % json.dumps(os.path.join(RAIZ, "ferramentas", "meta.js"))], capture_output=True, text=True, encoding="utf-8")
    return json.loads(m.stdout)
# volumes impressos: meta.volumes[area] = cortes (o último número de cada volume); vol. 1 = caderno-<area>.pdf,
# vol. N = caderno-<area>-N.pdf; a área sem cortes sai inteira em caderno-<area>.pdf
CORTES = meta_js().get("volumes", {})
def volume_de(q):
    return 1 + sum(1 for c in CORTES.get(q["area"], []) if numero_na_area(q) > c)
def numero_na_area(q):
    return int(q["id"][len(q["area"]):])

def questoes_da_area(area):
    import json
    r = subprocess.run(["node", os.path.join(RAIZ, "ferramentas", "questoes_json.js")], capture_output=True, text=True, encoding="utf-8")
    return [q for q in json.loads(r.stdout) if q["area"] == area]

def rotulos(area, volume=None):
    """as etiquetas de origem das fichas da área (ou só do volume N, pelos cortes de meta.volumes), na ordem do caderno"""
    import json
    r = subprocess.run(["node", os.path.join(RAIZ, "ferramentas", "questoes_json.js")], capture_output=True, text=True, encoding="utf-8")
    qs = [q for q in json.loads(r.stdout) if q["area"] == area]
    if volume is not None: qs = [q for q in qs if volume_de(q) == volume]
    # a etiqueta do cabeçalho da ficha é "<rótulo da fonte> · Questão NN" (caderno.js, rotulo); o rótulo vem de meta.js.
    # Até 2026-12-01 procurava "Questão NN · <rótulo>", que é a linha de fonte do FIM do comentário: o índice
    # apontava a página em que a ficha terminava o comentário, não a em que começava
    m = subprocess.run(["node", "-e", "console.log(JSON.stringify(require(%s).fontes))" % json.dumps(os.path.join(RAIZ, "ferramentas", "meta.js"))], capture_output=True, text=True, encoding="utf-8")
    rotulo = {f["id"]: f["rotulo"] for f in json.loads(m.stdout)}
    return ["%s · Questão %02d" % (rotulo[q["fonte"]], q["numero"]) for q in qs]

def inicios(caminho, etiquetas):
    """em que página (1-based) cada ficha começa: a etiqueta só sai no cabeçalho dela"""
    import fitz
    doc = fitz.open(caminho); n = doc.page_count
    return [next((i + 1 for i in range(n) if doc[i].search_for(et)), None) for et in etiquetas]

def indice_do_mapa(caminho, quantas):
    """as páginas que o mapa de temas imprime na coluna da direita, de cima para
    baixo (as palavras do rodapé — "Página X de Y" — ficam na margem e saem)"""
    import fitz
    doc = fitz.open(caminho); n = doc.page_count; idx = []
    for i in range(1, n):
        texto = doc[i].get_text()
        if "Índice de questões" not in texto and not idx: continue
        if idx and "Referências" in texto: break    # acabou o índice (que pode ter mais de uma página): começaram as fichas
        r = doc[i].rect
        palavras = sorted([w for w in doc[i].get_text("words") if w[0] > r.width * 0.86 and w[3] < r.height - 36 and w[4].isdigit()], key=lambda w: (round(w[1]), w[0]))
        idx += [int(w[4]) for w in palavras]
        if len(idx) >= quantas: break
    return idx[:quantas]

# --- cada questão no alto de uma página; o pé da última página da ficha, quadriculado ----------
# A área útil é a do @page do caderno.css (16 mm de margem em cima e embaixo): as caixas de margem
# (cabeçalho, site, "Página X de Y") ficam fora dela e não contam como conteúdo.
MARGEM_MM = 16
PT_POR_MM = 72 / 25.4
FOLGA_MM = 1.5      # a pauta cresce um pouco menos que o branco medido: o arredondamento do Chrome não abre página
SOBRA_MAX_MM = 6    # conferência: no pé da última página de cada ficha sobram no máximo 6 mm em branco
TOPO_MAX_MM = 25    # conferência: o cabeçalho da ficha fica no alto da página (a primeira vem embaixo do divisor da área)
DIVISOR_MM = 15     # o divisor da área (abre a página da 1ª ficha): o cabeçalho dela pode descer isso a mais
MAX_PASSADAS = 5    # 1ª mede; da 2ª em diante a pauta cresce, e de novo onde ainda sobrou branco

def fim_do_conteudo(pagina):
    """a altura (pt, do topo da folha) do ponto mais baixo pintado na área útil da página: texto, imagem
    ou traço que não seja só fundo branco (o fundo branco da seção desce até o pé de toda página)"""
    import fitz
    alto = pagina.rect.height; m = MARGEM_MM * PT_POR_MM
    dentro = lambda r: r.y0 >= m - 2 and r.y1 <= alto - m + 2 and r.y1 > r.y0
    branco = lambda c: c is not None and all(x > 0.98 for x in c)
    ys = [d["rect"].y1 for d in pagina.get_drawings() if dentro(d["rect"]) and not (d.get("color") is None and (d.get("fill") is None or branco(d.get("fill"))))]
    ys += [fitz.Rect(b["bbox"]).y1 for b in pagina.get_text("dict")["blocks"] if dentro(fitz.Rect(b["bbox"]))]
    ys += [fitz.Rect(i["bbox"]).y1 for i in pagina.get_image_info() if dentro(fitz.Rect(i["bbox"]))]
    return max(ys) if ys else m

def sobras(caminho, ini):
    """os mm em branco no pé da última página de cada ficha: ela termina na véspera da seguinte; a última,
    na véspera do Gabarito resumido (ou do Meu resultado)"""
    import fitz
    doc = fitz.open(caminho); n = doc.page_count; m = MARGEM_MM * PT_POR_MM
    depois = next((i + 1 for i in range(ini[-1], n) if doc[i].search_for("As letras de todas as fichas") or doc[i].search_for("Meu resultado")), n + 1)
    ultimas = [p - 1 for p in ini[1:]] + [depois - 1]
    return [max(0.0, (doc[p - 1].rect.height - m - fim_do_conteudo(doc[p - 1])) / PT_POR_MM) for p in ultimas]

def conferir_pdf(caminho, etiquetas, ini_antes=None):
    """devolve a lista de problemas: rodapé e índice contra o conteúdo; cada ficha no alto de uma página,
    nas páginas da 1ª passada, com o pé da última página preenchido pelo quadriculado"""
    import fitz
    doc = fitz.open(caminho); n = doc.page_count; problemas = []
    if not doc[0].search_for("Página 1 de %d" % n): problemas.append("rodapé: a página 1 não diz 'Página 1 de %d'" % n)
    # a capa cabe numa página: a página 2 já é o mapa de temas (ou a folha de respostas)
    if n > 1 and not (doc[1].search_for("Índice de questões") or doc[1].search_for("Folha de respostas")): problemas.append("capa: a página 2 não começa o índice (a capa transbordou)")
    ini = inicios(caminho, etiquetas)
    for et, p in zip(etiquetas, ini):
        if p is None: problemas.append("ficha '%s' não encontrada" % et)
    idx = indice_do_mapa(caminho, len(etiquetas))
    if idx != ini: problemas.append("índice: o mapa diz %s… e as fichas começam em %s…" % (idx[:6], ini[:6]))
    if ini_antes is not None and ini != ini_antes: problemas.append("a pauta do pé da página empurrou fichas: na 1ª passada começavam em %s…, agora em %s…" % (ini_antes[:6], ini[:6]))
    m = MARGEM_MM * PT_POR_MM
    for i, (et, p) in enumerate(zip(etiquetas, ini)):
        if p is None: continue
        # a 1ª ficha vem logo embaixo do divisor da área, que abre a página: desconta a altura dele
        topo = (min(r.y0 for r in doc[p - 1].search_for(et)) - m) / PT_POR_MM - (DIVISOR_MM if i == 0 else 0)
        if topo > TOPO_MAX_MM: problemas.append("ficha '%s' não começa no alto da página %d (cabeçalho a %.0f mm do topo)" % (et, p, topo))
    if None not in ini:
        for et, s in zip(etiquetas, sobras(caminho, ini)):
            if s > SOBRA_MAX_MM: problemas.append("ficha '%s': %.0f mm em branco no pé da última página (o quadriculado não chegou ao fim da folha)" % (et, s))
    return problemas

def imprimir(nome, query):
    saida = os.path.join(RAIZ, "pdf", nome)
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    if os.path.exists(saida): os.remove(saida)
    url = "http://127.0.0.1:%d/caderno/?%s" % (PORTA, query)
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--user-data-dir=" + PERFIL,
           "--no-pdf-header-footer", "--virtual-time-budget=120000", "--run-all-compositor-stages-before-draw",
           "--print-to-pdf=" + saida, url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=900)
    if not os.path.exists(saida):
        print("FALHOU", nome); print(r.stderr[-2000:]); return None
    import fitz
    doc = fitz.open(saida)
    print("%-24s %4d páginas  %5.1f MB" % (nome, doc.page_count, os.path.getsize(saida) / 1e6), flush=True)
    return doc.page_count

if __name__ == "__main__":
    import re
    presentes = re.findall(r'"id": "(\w+)",\s*\n\s*"nome"', open(os.path.join(RAIZ, "banco.js"), encoding="utf-8").read())
    pedidas = sys.argv[1:] or [a for a in AREAS if a in presentes]
    p = servidor(); erros = 0
    try:
        for a in pedidas:
          volumes = [None] if not CORTES.get(a) else list(range(1, len(CORTES[a]) + 2))
          for vol in volumes:
            ets = rotulos(a, vol); nome = "caderno-%s.pdf" % a if vol in (None, 1) else "caderno-%s-%d.pdf" % (a, vol); caminho = os.path.join(RAIZ, "pdf", nome)
            consulta = "area=" + a + ("" if vol is None else "&volume=%d" % vol); etiqueta = a if vol is None else "%s vol. %d" % (a, vol)
            # 1ª passada: onde cada ficha começa e quanto branco sobra no pé da última página dela
            if imprimir(nome, consulta) is None: erros += 1; continue
            ini = inicios(caminho, ets)
            if None in ini: print("   !", etiqueta, "ficha sem etiqueta na 1ª passada", flush=True); erros += 1; continue
            sob = sobras(caminho, ini)
            print("   %s: 1ª passada, branco no pé das fichas: média %.0f mm, maior %.0f mm" % (etiqueta, sum(sob) / len(sob), max(sob)), flush=True)
            # 2ª passada: o índice exato e a pauta até o pé da página, pela URL; da 3ª em diante, só se
            # alguma ficha ainda deixou branco no pé: ela ganha o que faltou (a que empurrar a seguinte
            # volta ao tamanho anterior e trava)
            pauta = [max(0.0, s - FOLGA_MM) for s in sob]; antes = [0.0] * len(pauta); travadas = set()
            historico = {k: ["%.0f" % s] for k, s in enumerate(sob)}; falhou = False
            for passada in range(2, MAX_PASSADAS + 1):
                if imprimir(nome, "%s&paginas=%s&sobra=%s" % (consulta, ",".join(map(str, ini)), ",".join("%.1f" % x for x in pauta))) is None: falhou = True; break
                agora = inicios(caminho, ets)
                if None in agora: break
                if agora != ini:
                    j = next(k for k in range(len(ini)) if agora[k] != ini[k])
                    if j == 0 or passada == MAX_PASSADAS: break
                    pauta[j - 1] = antes[j - 1]; travadas.add(j - 1)
                    print("   %s: %dª passada, a pauta da ficha '%s' empurrou a seguinte: volta a %.1f mm" % (etiqueta, passada, ets[j - 1], pauta[j - 1]), flush=True)
                    continue
                falta = sobras(caminho, agora)
                for k, w in enumerate(falta): historico[k].append("%.0f" % w)
                crescer = [k for k, w in enumerate(falta) if w > SOBRA_MAX_MM and k not in travadas]
                if not crescer or passada == MAX_PASSADAS: break
                antes = list(pauta)
                for k in crescer: pauta[k] += falta[k] - FOLGA_MM
                print("   %s: %dª passada, %d ficha(s) ainda com branco no pé: a pauta delas cresce de novo" % (etiqueta, passada, len(crescer)), flush=True)
            if falhou: erros += 1; continue
            problemas = conferir_pdf(caminho, ets, ini)
            for pr in problemas: print("   !", etiqueta, pr, flush=True)
            for k, h in historico.items():
                if len(h) > 1 and float(h[-1]) > SOBRA_MAX_MM: print("     (branco no pé de '%s', mm por passada: %s; pauta +%.1f mm)" % (ets[k], " → ".join(h), pauta[k]), flush=True)
            print("   %s: %s" % (etiqueta, "índice e rodapé conferem" if not problemas else "%d problema(s)" % len(problemas)), flush=True)
            erros += len(problemas)
    finally:
        p.kill()
    sys.exit(1 if erros else 0)
