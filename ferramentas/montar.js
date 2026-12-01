/* Monta banco.js: junta o texto da banca (questoes.json, de extrai_tego.py,
   com as imagens do caderno em figuras/banca/), o gabarito oficial
   e o que foi escrito à mão (entrada/<area>.js e, se houver, a mini-aula
   "Sobre a matéria" de materia/<area>.js, chave "fonte#numero"). Ids por área, na ordem de
   meta.areas; dentro da área, pelo lote (1 se a entrada não diz; o lote 2 são
   as questões que entraram depois que os ids do lote 1 já estavam publicados;
   o lote 3, as de alternativas em imagem),
   depois na ordem de meta.fontes e pelo número da questão na prova. Aborta em qualquer inconsistência — banco.js só
   existe se tudo bateu. Roda: `node ferramentas/montar.js` */
const fs = require("fs"), path = require("path");
const RAIZ = path.join(__dirname, "..");
const meta = require("./meta.js");
const { serializar } = require("./serializar.js");
const { normalizar } = require("./normalizar.js");
/* o que a extração anota quando as alternativas são imagens (sem texto nenhum) */
const ERRO_DE_IMAGEM = /^alternativa vazia \(imagem\)$|^alternativas \[/;
/* a figura de cada questão: fatos da máquina (figuras.json) + legenda à mão */
const figuras = JSON.parse(fs.readFileSync(path.join(RAIZ, "figuras", "figuras.json"), "utf8"));
const legendas = require("./legendas.js");

const questoesDe = {}, gabaritoDe = {};
for (const f of meta.fontes) {
  const base = path.join(RAIZ, f.caderno.replace(/\.txt$/, ""));
  questoesDe[f.id] = Object.fromEntries(JSON.parse(fs.readFileSync(base + "-questoes.json", "utf8")).map(q => [q.numero, q]));
  gabaritoDe[f.id] = Object.fromEntries(fs.readFileSync(path.join(RAIZ, f.gabarito), "utf8").trim().split(/\r?\n/).map(l => { const [n, x] = l.trim().split(/\s+/); return [Number(n), x]; }));
}
const ordemFonte = Object.fromEntries(meta.fontes.map((f, i) => [f.id, i]));
const questoes = [];
for (const a of meta.areas) {
  const arq = path.join(__dirname, "entrada", a.id + ".js");
  const entradas = fs.existsSync(arq) ? require(arq) : [];
  /* O arquivo de entrada tem de estar nesta ordem antes de ser ordenado: os ids
     (<area>NN) são dados pela posição, e legendas.js e as CONSULTAS do figuras.py
     são chaveados por id — na Reprodução, o bloco de Obstetrícia 2025 escrito
     depois do de Ginecologia 2022 deslocou figura e legenda de 20 questões. */
  const antes = entradas.map(e => e.fonte + "#" + e.numero);
  /* o lote vem antes da fonte: as 69 da reserva (2025 e 2022, lote 2) entram depois das de 2023 sem renumerá-las */
  const lote = e => e.lote === undefined ? 1 : e.lote;
  for (const e of entradas) if (!Number.isInteger(lote(e)) || lote(e) < 1) throw new Error(`entrada/${a.id}.js ${e.fonte}#${e.numero}: lote inválido (${e.lote})`);
  entradas.sort((x, y) => (lote(x) - lote(y)) || (ordemFonte[x.fonte] - ordemFonte[y.fonte]) || (x.numero - y.numero));
  const foraDeOrdem = antes.findIndex((c, i) => c !== entradas[i].fonte + "#" + entradas[i].numero);
  if (foraDeOrdem >= 0) {
    throw new Error(`entrada/${a.id}.js fora da ordem de meta.fontes a partir de ${antes[foraDeOrdem]} ` +
      `(posição ${foraDeOrdem + 1}, esperado ${entradas[foraDeOrdem].fonte}#${entradas[foraDeOrdem].numero}): ` +
      "reordene o arquivo, porque os ids e as legendas dependem da posição");
  }
  /* "Sobre a matéria": opcional por questão enquanto está sendo escrita; uma
     chave que não é entrada nenhuma é erro (número trocado) */
  const arqM = path.join(__dirname, "materia", a.id + ".js");
  const materias = fs.existsSync(arqM) ? require(arqM) : {};
  const chaves = new Set(entradas.map(e => e.fonte + "#" + e.numero));
  for (const k of Object.keys(materias)) if (!chaves.has(k)) throw new Error(`${a.id}: materia/${a.id}.js tem a chave ${k}, que não é nenhuma entrada`);
  const vistos = new Set();
  entradas.forEach((e, i) => {
    const onde = `${a.id} ${e.fonte} #${e.numero}`;
    if (!(e.fonte in questoesDe)) throw new Error(`${onde}: fonte desconhecida`);
    const q = questoesDe[e.fonte][e.numero];
    if (!q) throw new Error(`${onde}: número não existe no caderno`);
    if (q.area !== a.id) throw new Error(`${onde}: no caderno essa questão é do bloco ${q.area}`);
    /* alternativas em imagem: a extração marca a questão (as alternativas vêm sem texto) e a entrada
       diz, à mão, qual imagem da prova é cada letra (alternativasImagem, de A a D) */
    const emImagem = e.alternativasImagem !== undefined;
    if (q.erro && !(emImagem && ERRO_DE_IMAGEM.test(q.erro))) throw new Error(`${onde}: a extração marcou problema (${q.erro})`);
    if (emImagem && !q.erro) throw new Error(`${onde}: alternativasImagem numa questão cujas alternativas a extração leu como texto`);
    const g = gabaritoDe[e.fonte][e.numero];
    if (!g || g === "*") throw new Error(`${onde}: sem gabarito ou anulada (${g})`);
    if (vistos.has(e.fonte + "#" + e.numero)) throw new Error(`${onde}: repetida`);
    vistos.add(e.fonte + "#" + e.numero);
    for (const k of ["tema", "comentario", "simples"]) if (typeof e[k] !== "string" || !e[k].trim()) throw new Error(`${onde}: falta ${k}`);
    if (!Array.isArray(e.referencias) || !e.referencias.length) throw new Error(`${onde}: falta referencias`);
    const fonte = meta.fontes.find(f => f.id === e.fonte);
    const obj = { id: a.id + String(i + 1).padStart(2, "0"), area: a.id, tema: e.tema, fonte: e.fonte, edicao: fonte.edicao, numero: e.numero };
    if (lote(e) > 1) obj.lote = lote(e);
    if (q.texto) obj.texto = q.texto;       /* texto compartilhado, vindo do caderno */
    if (e.texto) obj.texto = e.texto;       /* ou escrito à mão (tabela em HTML) */
    const credito = `Imagem da prova · caderno da ${fonte.nomeOficial} (FEBRASGO)`;
    const daBanca = im => {
      const src = "figuras/banca/" + im.arquivo;
      if (!fs.existsSync(path.join(RAIZ, src))) throw new Error(`${onde}: falta a imagem da banca ${src}`);
      return { src, w: im.w, h: im.h };
    };
    let enunciado = q.enunciado, alternativas = q.alternativas, alternativasImagem;
    if (emImagem) {
      const arqs = e.alternativasImagem;
      if (!Array.isArray(arqs) || arqs.length !== 4 || new Set(arqs).size !== 4) throw new Error(`${onde}: alternativasImagem precisa de quatro arquivos diferentes, de A a D`);
      const doCaderno = Object.fromEntries((q.imagens || []).map(im => [im.arquivo, im]));
      for (const x of arqs) if (!doCaderno[x]) throw new Error(`${onde}: alternativasImagem cita ${x}, que a extração não tirou dessa questão`);
      if (q.alternativas.some(t => t.trim())) throw new Error(`${onde}: alternativasImagem, mas a extração achou texto numa alternativa`);
      alternativasImagem = arqs.map(x => Object.assign(daBanca(doCaderno[x]), { credito }));
      alternativas = arqs.map(() => "");
      /* no guia de 2023 a letra de uma alternativa em imagem pode grudar no fim do enunciado ("é: (C)") */
      enunciado = enunciado.replace(/\s*\([A-D]\)\s*$/, "");
    }
    /* imagem da banca: a questão que no caderno depende de figura traz a(s)
       imagem(ns) extraída(s) do próprio caderno; sem o arquivo, não entra.
       As que são alternativas ficam em alternativasImagem e saem daqui. */
    if (q.imagem) {
      if (!Array.isArray(q.imagens) || !q.imagens.length) throw new Error(`${onde}: o caderno marca imagem, mas a extração não guardou nenhuma`);
      const resto = q.imagens.filter(im => !(emImagem && e.alternativasImagem.includes(im.arquivo)));
      /* uma imagem que fica no enunciado é do enunciado, mesmo que a extração a tenha posto junto das alternativas */
      if (resto.length) obj.imagemBanca = resto.map(im => Object.assign(daBanca(im), { onde: emImagem ? "enunciado" : im.onde, credito }));
    }
    /* texto de apoio que é o começo do próprio enunciado, reorganizado à mão (uma tabela que a
       extração achatou numa linha): tem de reproduzir, palavra por palavra, o começo do enunciado,
       que então sai do enunciado e fica só no texto */
    if (e.textoDoEnunciado) {
      if (!e.texto) throw new Error(`${onde}: textoDoEnunciado sem texto`);
      const alvo = normalizar(e.texto), palavras = enunciado.split(/\s+/);
      const k = palavras.findIndex((_, i) => normalizar(palavras.slice(0, i).join(" ")) === alvo);
      if (k < 0) throw new Error(`${onde}: o texto escrito à mão não reproduz, palavra por palavra, o começo do enunciado da banca`);
      enunciado = palavras.slice(k).join(" ");
    }
    Object.assign(obj, { enunciado, alternativas });
    if (alternativasImagem) obj.alternativasImagem = alternativasImagem;
    Object.assign(obj, { correta: "ABCDE".indexOf(g), referencias: e.referencias, comentario: e.comentario, simples: e.simples });
    const fig = figuras[obj.id], leg = legendas[obj.id];
    if (fig && !leg) throw new Error(`${onde}: a figura ${fig.src} está sem legenda em ferramentas/legendas.js`);
    if (leg && !fig) throw new Error(`${onde}: há legenda para ${obj.id} em legendas.js, mas nenhuma figura em figuras/figuras.json`);
    if (fig) obj.figura = { src: fig.src, w: fig.w, h: fig.h, legenda: leg, fonte: fig.fonte, pagina: fig.pagina };
    const m = materias[e.fonte + "#" + e.numero];
    if (m !== undefined) {
      if (typeof m !== "string" || !m.trim()) throw new Error(`${onde}: matéria vazia`);
      /* escrita em linhas (uma tag de bloco por linha); guardada sem as quebras */
      obj.materia = m.split("\n").map(s => s.trim()).filter(Boolean).join("");
    }
    questoes.push(obj);
  });
}
fs.writeFileSync(path.join(RAIZ, "banco.js"), serializar({ meta, questoes }), "utf8");
console.log(`banco.js: ${questoes.length} questões (${meta.areas.map(a => `${a.id} ${questoes.filter(q => q.area === a.id).length}`).join(" · ")}) · ${questoes.filter(q => q.materia).length} com "Sobre a matéria"`);
