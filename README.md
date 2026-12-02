# Banco TEGO — FEBRASGO

Banco de questões comentadas de **Obstetrícia, Ginecologia, Oncologia,
Reprodução e Mastologia** para o **TEGO** — Exame de Suficiência para
obtenção do Título de Especialista em Ginecologia e Obstetrícia, da FEBRASGO
pela AMB. Questões **reais** das provas teóricas (quatro alternativas, como a
banca as faz), extraídas dos cadernos, com gabarito oficial, comentário,
referências, Simplificando, **uma figura por questão** (Wikimedia Commons,
licença livre) e, quando a questão depende dela, **a imagem da própria
prova**. Sem framework, sem build, sem servidor. Irmão dos bancos SUS-SP
(`med/susp/`) e AMRIGS (`med/amrigs/`), de onde herdou o motor inteiro
(caderno preto e branco, cinco QR codes por ficha, marca-texto e post-its em
OpenDyslexic, uma apostila por área). Desde 2026-12-01 cada questão começa no
alto de uma página, e o branco que ficaria no pé da página anterior vira
quadriculado de anotações (ver "Caderno: cada questão no alto da página").

| O quê | Onde |
|---|---|
| Banco na tela | https://tego-febrasgo.vercel.app/ |
| Caderno para imprimir | https://tego-febrasgo.vercel.app/caderno/ |
| Vídeos — página de revisão (para o cliente) | https://tego-febrasgo.vercel.app/videos/ (os links curtos dos QR codes: `/v/<id>/q`, `/m`, `/mais`, `/flash`, `/mapa`) |
| Deploy | Pelo GitHub Actions (`.github/workflows/conferir.yml`, a cada push na `main` ou à mão, desde 2026-11-12): o job `conferir` roda o harness, os testes, o README e os controles; o job `apostilas` imprime os PDFs com `pdf.py` (Chrome do runner) e publica com `vercel deploy --prod` usando o segredo `VERCEL_TOKEN` do repositório — sem o segredo, só guarda os PDFs no artefato `apostilas`. Projeto `tego`, domínio `tego-febrasgo.vercel.app` (`tego.vercel.app` já era de outra conta); git em `main`, remoto privado `crispinekkovendas-blip/med-tego`. `vercel.json` desliga o deploy automático do GitHub, porque um build a partir do git não teria os PDFs: o deploy é sempre pela CLI, no Actions ou local (`python ferramentas/pdf.py` e `npx vercel deploy --prod --yes` em `med/tego/`) |
| PDFs prontos | https://tego-febrasgo.vercel.app/pdf/caderno-obst.pdf (volume 1, obst01–obst50), `caderno-obst-2.pdf` (volume 2, obst51–obst110) e `caderno-obst-3.pdf` (volume 3, obst111–obst175), `caderno-gine.pdf` (volume 1, gine01–gine50) e `caderno-gine-2.pdf` (volume 2, gine51–gine87), `caderno-repro.pdf`, `caderno-onco.pdf` e `caderno-masto.pdf`: uma apostila por área (a Obstetrícia, com 175 questões, em três volumes; a Ginecologia, com 87, em dois), paginada, com o índice dizendo a página de cada ficha — links no painel do caderno |

## Números (2026-12-01, sessão 8: o lote 3 — as alternativas em imagem; as três edições inteiras, 360 de 360)

| Área | TEGO Ginecologia 2025 | TEGO Obstetrícia 2025 | TEGO Ginecologia 2022 | TEGO Obstetrícia 2022 | TEGO Ginecologia 2023 | TEGO Obstetrícia 2023 | Total |
|---|---|---|---|---|---|---|---|
| Obstetrícia | 0 | 56 | 0 | 59 | 1 | 59 | 175 |
| Ginecologia | 30 | 0 | 27 | 0 | 30 | 0 | 87 |
| Reprodução | 19 | 1 | 19 | 1 | 19 | 0 | 59 |
| Oncologia | 5 | 1 | 9 | 0 | 4 | 0 | 19 |
| Mastologia | 6 | 2 | 5 | 0 | 6 | 1 | 20 |
| **Total** | **60** | **60** | **60** | **60** | **60** | **60** | **360** |

Hoje o banco tem **360 questões** — as três edições (2025, 2022 e 2023)
inteiras, as 360 questões das seis provas. O **lote 3** entrou em 2026-12-01
(sessão 8): as nove questões cujas alternativas são imagens, que até então
ficavam fora — Ginecologia 2025 nº 45 (quatro ultrassonografias), Ginecologia
2022 nº 54 (quatro grades do POP-Q) e 55 (quatro tratamentos da incontinência)
e Ginecologia 2023 nº 1, 11 e 18 (miomas), 57 (postagens em rede social), 59
(portais da laparoscopia) e 27 (DIUs) —, `gine80`–`gine87` e `repro59`, com
`lote: 3`. Cada entrada traz `alternativasImagem`: os quatro arquivos de
`figuras/banca/`, de A a D, conferidos a olho na página da prova (no guia de
2023 a grade de imagens é A C / B D, não A B / C D). No mesmo lote, as duas
tabelas que a extração achatava em texto corrido (Obstetrícia 2023 nº 30, a
metanálise da covid-19, e nº 47, as titulações de VDRL — `obst80` e `obst97`)
viraram tabelas de verdade, em `texto` com `textoDoEnunciado: true`. O **lote 2** entrou em
2026-11-30 (sessão 7): a reserva que as seleções anteriores tinham deixado de
fora — as seis obstétricas do TEGO Obstetrícia 2025 que repetiam tema (nº 3, 7,
14, 19, 29 e 56), a Obstetrícia 2022 inteira (nº 1–57, 59 e 60; a nº 58 já
estava em Reprodução) e as quatro ginecológicas da Ginecologia 2022 que tinham
ficado fora (nº 18, 21, 56 e 58) — 69 questões, `obst111`–`obst175` e
`gine76`–`gine79`. Cada entrada do lote 2 leva `lote: 2` em
`ferramentas/entrada/`; o `montar.js` ordena por (lote, fonte, número), e assim
as novas vêm depois de todas as já publicadas, sem renumerar nenhum id.

A **terceira edição** entrou em 2026-11-27 (sessão 6):
o Guia da Aprovação TEGO 2024 do Estratégia MED, apesar do nome, reproduz a
prova do **TEGO 2023** inteira (Ginecologia e Obstetrícia, 60 + 60), e todas as
suas questões aproveitáveis estão no banco — 114, porque seis da Ginecologia
2023 têm alternativas em imagem (nº 1, 11, 18, 27, 57, 59; entraram no lote 3,
sessão 8). Por área: a
Obstetrícia 2023 inteira (59 obstétricas, mais a nº 3, de mama, em Mastologia)
e a nº 36 da Ginecologia 2023 (aborto legal) viraram `obst51`–`obst110`; a
Ginecologia 2023 rendeu 25 de Ginecologia (`gine51`–`gine75`), 18 de Reprodução
(`repro41`–`repro58`), 4 de Oncologia (`onco16`–`onco19`) e 6 de Mastologia
(`masto14`–`masto19`, com a Obstetrícia 2023 nº 3 em `masto20`). As fontes de
2023 ficam **depois** das de 2022 em `meta.fontes`, de propósito: os ids seguem
essa ordem, e inserir 2023 antes de 2022 renumeraria as questões já publicadas.
A Obstetrícia, com 175 questões, sai em **três volumes** impressos
(`caderno-obst.pdf` = obst01–obst50; `caderno-obst-2.pdf` = obst51–obst110;
`caderno-obst-3.pdf` = obst111–obst175; `?volume=1|2|3` no caderno). A
Ginecologia, com 87, sai em **dois** desde 2026-12-02 (`caderno-gine.pdf` =
gine01–gine50, as provas de 2025 e 2022; `caderno-gine-2.pdf` = gine51–gine87,
a de 2023 e os lotes 2 e 3). Os cortes ficam em `meta.volumes` (`{ obst: [50,
110], gine: [50] }`, o último número de cada volume),
lidos pelo caderno, pelo `pdf.py` e pelo harness; as outras áreas saem numa
apostila só.

As duas primeiras edições (sessões 1 a 5): as apostilas de **Obstetrícia** (as 50 da
prova de Obstetrícia do TEGO 2025; a prova tem 56 obstétricas, e seis que
repetiam tema ficaram para o lote 2), de **Ginecologia** (as 29 ginecológicas de
2025 e 21 das 25 de 2022; as outras quatro, no lote 2), de **Reprodução** (as 40 que as quatro provas
têm: 19 de cada prova de Ginecologia e uma de cada prova de Obstetrícia —
uma apostila de 40, porque as duas edições não rendem 50) e de **Oncologia**
(as 15 que as quatro provas têm: cinco da Ginecologia 2025, uma da
Obstetrícia 2025 e nove da Ginecologia 2022 — uma apostila de 15, tudo o que
as duas edições rendem) e de **Mastologia** (as 13 que as quatro provas têm:
seis da Ginecologia 2025, duas da Obstetrícia 2025 e cinco da Ginecologia
2022 — uma apostila de 13, tudo o que as duas edições rendem) completas — ver `selecao.md`; as áreas entram uma a uma, na ordem Obstetrícia → Ginecologia →
Oncologia → Reprodução → Mastologia, cada uma com as suas questões, figuras e
mini-aulas. Ids `obst01–obst50`, `gine01–…`, `onco01–…`, `repro01–…`,
`masto01–…`; dentro da área, primeiro o lote (o lote 2 vem inteiro depois do
lote 1, e o lote 3 depois do 2), depois as fontes na ordem de `meta.fontes` (Ginecologia 2025,
Obstetrícia 2025, Ginecologia 2022, Obstetrícia 2022, Ginecologia 2023,
Obstetrícia 2023), cada grupo pelo número da questão na prova. A lista e o motivo de cada escolha
ficam em `ferramentas/selecao.md`.

**O que as três edições rendem por área** (classificação à mão de todas as
360 questões, em `cadernos/<fonte>-areas.json`): Obstetrícia 175, Ginecologia
87, Reprodução 59, Oncologia 19, Mastologia 20. Desde o lote 3 (sessão 8), o
banco tem as 360 — inclusive as nove com alternativas em imagem —, e as três
edições estão esgotadas: para crescer, só com uma fonte nova. As edições
de 2024 e 2026 existem só na área do candidato (eduCAT, login de quem fez a
prova) e entram quando um caderno delas chegar.

Hoje: **0 vídeos da questão** e **0 da matéria** escolhidos, de 26 canais
(`conferir_readme.js` confere esta frase) — a camada de vídeos ainda não foi
preenchida para o TEGO; `EXIGE_VIDEOS = false` no harness, e os QR codes caem
na página `v/` até lá. A lista branca (`ferramentas/videos/canais.json`) é a
herdada do AMRIGS, a ser revista para GO.

## A prova e as fontes

Edital nº 995 (TEGO 2026): a 1ª fase são **duas provas teóricas de múltipla
escolha, 60 questões cada — Ginecologia e Obstetrícia —, quatro alternativas
(A–D), uma correta**, on-line na plataforma eduCAT, 4h30 (em 2026:
Ginecologia 8h–10h, Obstetrícia 10h30–12h30, em 26/07/2026). Vai à 2ª fase
(teórico-prática, presencial) quem faz **nota ≥ 6,00 em cada prova** (60%).
Cronograma de 2026 e o que se sabe de 2027 em `ferramentas/meta.js` (`prova`,
`cronograma`, `estrutura`, `numeros`), de onde a página e o caderno leem. O
conteúdo programático (39 temas de Ginecologia, 34 de Obstetrícia, 8 comuns)
e a bibliografia estão no edital (`cadernos/tego2026-edital.pdf`).

**As fontes são uma por prova**, porque a FEBRASGO numera Ginecologia e
Obstetrícia de 1 a 60 separadamente: `tego2025g` (TEGO Ginecologia 2025),
`tego2025o`, `tego2022g`, `tego2022o`. O comentário abre com "Questão 13
(TEGO Obstetrícia 2025)". Desde 2023 a FEBRASGO publica os cadernos e
gabaritos só na área do candidato (eduCAT, com login); o que existe em público
são as cópias dos cursinhos: o **caderno oficial de 2022** (as duas provas,
com o "Gabarito da prova", hospedado pelo Estratégia MED e conferido com a
cópia do Medgrupo) e a **prova de 2025 inteira, com o gabarito oficial,
reproduzida no Guia da Aprovação TEGO 2026 do Estratégia MED** (o PDF é de
outubro de 2025 e nenhuma questão citada nos recursos do TEGO 2026 está nele;
os comentários do cursinho não são usados — só o texto da prova, as figuras e
o gabarito). Tudo em `ferramentas/cadernos/`, com URL, tamanho e md5 em
`FONTES.md` — os PDFs ficam fora do git desde que o repositório é público
(2026-11-12; baixe-os das URLs de `FONTES.md`, e `testes.py` confere o md5
dos que estão na pasta). Nenhuma questão anulada nas duas edições. A FEBRASGO não
publica justificativas de recursos: `cadernos/<fonte>-recursos.json` fica
vazio e nenhum comentário tem o parágrafo "Nos recursos, a banca".

**A área de cada questão é dada à mão** (`cadernos/<fonte>-areas.json`): as
provas são só "Ginecologia" e "Obstetrícia", e as cinco apostilas são as que o
usuário pediu. Fronteiras: Mastologia = tudo cujo objeto é a mama (benigno,
câncer, imagem, mastite da lactação); Oncologia = lesões precursoras e câncer
de colo, endométrio, ovário, vulva e vagina, doença trofoblástica, câncer
hereditário, rastreamento, câncer na gestação; Reprodução = endocrinologia
ginecológica (puberdade, amenorreia, SOP, hiperandrogenismo,
hiperprolactinemia), infertilidade e reprodução assistida, anticoncepção e
planejamento familiar, climatério; Ginecologia = o resto da prova de
Ginecologia (SUA, miomas, endometriose, dor pélvica, DIP e ISTs,
vulvovaginites, uroginecologia, prolapso, cirurgia e complicações, anatomia,
malformações, sexualidade, ética); Obstetrícia = tudo o que é obstétrico.
As nove questões com alternativas em imagem (Ginecologia 2022 nº 54 e 55,
Ginecologia 2025 nº 45, Ginecologia 2023 nº 1, 11, 18, 27, 57 e 59) ficaram
fora até a sessão 8 e entraram no lote 3: as de miomas, prolapso,
incontinência, endometrioma, publicidade médica e laparoscopia em Ginecologia;
a do DIU, em Reprodução.

## Imagens da banca

A questão que depende de figura, gráfico ou foto da prova entra com a imagem
da própria prova: `extrai_tego.py` grava cada bloco de imagem em
`figuras/banca/<fonte>-NN.<ext>` e marca a questão; `montar.js` põe em
`imagemBanca` o arquivo, o tamanho e o crédito ("Imagem da prova · caderno
da Exame de Suficiência … — Prova de Obstetrícia, TEGO 2025 (FEBRASGO)"); a
página e a ficha mostram a imagem entre o enunciado e as alternativas (na
tela, clicar amplia; no papel, até 70 mm de altura; a opção "Figuras: Não" do
caderno não a tira, porque ela é parte da questão). O harness exige a imagem
exatamente nas questões em que o caderno a tem. 89 das 240 questões têm
imagem (105 arquivos). As folhas de contato foram conferidas a olho em
2026-11-11.

**Alternativas em imagem** (lote 3, sessão 8): quando as quatro alternativas
são imagens, a entrada dá `alternativasImagem` — os quatro arquivos de
`figuras/banca/`, de A a D, na ordem conferida a olho na página da prova. O
`montar.js` só aceita o campo quando a extração marcou a questão como
"alternativa vazia (imagem)" e não leu texto nenhum nas alternativas; o banco
fica com `alternativas: ["", "", "", ""]` e `alternativasImagem: [{ src, w, h,
credito }]`, e as outras imagens da questão (a foto do especular da
Ginecologia 2023 nº 18, a do prolapso da 2022 nº 54) vão para `imagemBanca`
com `onde: "enunciado"`. A página põe a imagem dentro do botão de cada letra;
a ficha, ao lado da letra (até 70 × 42 mm), e repete a imagem certa ao lado
do gabarito no comentário. O harness confere as quatro imagens, o arquivo, o
tamanho, o crédito e que nenhuma imagem do caderno ficou sem lugar. O
`extrai_tego.py` passou a recompor sobre fundo branco a imagem cujo desenho
está todo na máscara do PDF (as grades do POP-Q saíam um retângulo preto) e
recusa qualquer imagem de uma cor só.

**Tabelas** (lote 3): quando o enunciado da prova traz uma tabela que a
extração achata em texto corrido, a entrada dá `texto` (o trecho em HTML, com
`<table>`) e `textoDoEnunciado: true`; o `montar.js` confere, palavra por
palavra (normalizado), que o `texto` reproduz o começo do enunciado da banca
e o corta do enunciado, que fica só com a pergunta.

## Arquivos

```
index.html            casca: fontes do Google + app.css + banco.js + app.js
banco.js              window.BANCO = { meta, questoes } — GERADO por ferramentas/montar.js
app.js  app.css       a página na tela (áreas e edições lidas de meta)
caderno/              o banco em papel (index.html, caderno.js, caderno.css; qrcode.js = qrcode-generator 1.4.4, MIT, Kazuhiko Arase;
                      fontes/ = OpenDyslexic, SIL OFL 1.1, com a OFL.txt — a letra dos post-its)
figuras/              <id>.jpg, uma por questão (≤ 1400 px, ≤ 600 KB) + FONTES.md (proveniência);
                      banca/ — as imagens da própria prova; candidatos.json,
                      escolhas.json e figuras.json ficam fora do ar
pdf/                  os PDFs do caderno (gerados por ferramentas/pdf.py; fora do git, no ar)
videos.json           os vídeos de cada questão (q, m, busca) — GERADO por ferramentas/videos.py gerar
v/                    os links curtos /v/<id>/<q|m|mais|flash|mapa>: destino.js (função pura) + index.html
videos/               a página de revisão dos vídeos, para o cliente (revisao.js + index.html)
vercel.json           desliga o deploy automático do GitHub na Vercel (o deploy é pela CLI, com os PDFs) e reescreve /v/<id>/<qual> para a página v/
verificar.js          o harness — não vai para o ar (.vercelignore)
controles.js          os controles negativos do harness — idem
ferramentas/          fora do ar: metadados, extração, montagem, figuras, vídeos, testes, seleção, cadernos
docs/superpowers/     spec e plano — fora do ar
```

### ferramentas/

- `meta.js` — banca, prova, **áreas** e **fontes**. É daqui que `banco.js`
  ganha o `meta`, e é de lá que página, caderno e harness leem a lista de
  áreas e de edições (`tego2025g`, `tego2025o`, `tego2022g`, `tego2022o`,
  cada uma com `nomeOficial`, que entra no crédito das imagens da banca).
  Área nova = uma linha aqui + dois tokens de cor (`--<id>`, `--<id>-bg`) em
  `app.css` e `caderno/caderno.css` (os cinco ids já têm os tokens).
- `cadernos/` — os documentos-fonte (PDF e texto), com `FONTES.md` dizendo de
  onde veio cada um; `<fonte>-areas.json` é o mapa de áreas escrito à mão.
  `baixar.js` rebaixa o que faltar.
- `extrai_tego.py` — lê a prova com PyMuPDF em dois leiautes (`caderno`, o
  oficial de 2022: "QUESTÃO" numa linha e o número embaixo, alternativas
  "A - …"; `guia`, o do Estratégia: "NN-" e "A)", páginas de uma ou duas
  colunas, imagem de fundo ignorada), trata os hifens de fim de linha com as
  regras de `extrai_questoes.py` (relatório em `<fonte>-hifens.txt`), separa as
  questões, copia a área do mapa e grava as imagens da banca. Saída:
  `<fonte>.txt` (só o texto, referência de fidelidade) e
  `<fonte>-questoes.json` (com `imagem`, `imagens`, `area`, `erro`). A
  Obstetrícia de 2025 vem numerada 61–120 no guia: `--faixa 61-120 --desloca 60`.
- `gabarito_tego.py` — o gabarito em linhas `NN X`, lido do quadro do caderno
  ("Gabarito da prova") ou do guia ("Questões / Respostas"), conferido com um
  segundo PDF quando há (`--confere`), e `<fonte>-recursos.json` vazio.
- `extrai_fundatec.py`, `parse_fundatec.py`, `extrai_questoes.py`,
  `parse_gabarito.py` — as ferramentas dos bancos irmãos, mantidas pelas
  funções que `extrai_tego.py` importa (`separar_fundatec`, `eh_rotulo`,
  `juntar_hifens`) e pelos testes.
- `entrada/<area>.js` — **o que é escrito à mão**: para cada questão,
  `{ fonte, numero, tema, referencias, comentario, simples }`.
- `legendas.js` — **também à mão**: a legenda da figura de cada questão, pelo
  id (`obst01: "…"`). Toda questão tem figura e toda figura tem legenda;
  `montar.js` aborta se faltar um lado.
- `materia/<area>.js` — **também à mão**: a página de livro-texto de cada
  questão ("Sobre a matéria"), pela chave `"fonte#numero"` da entrada, em
  HTML escrito em linhas (uma tag de bloco por linha; `montar.js` tira as
  quebras). Seis partes, nesta ordem, cada uma aberta por `<h4>`: Objetivos
  de aprendizagem (ul, 3–4), Termos-chave (dl, 3–6), O essencial (3–5 p),
  Ponto clínico (`div.ponto` com h4 e 1–2 p), Resumo (ul, 3–6), Verifique o
  que aprendeu (ol, 2–3 li com `<details><summary>Resposta</summary>…`).
- `figuras.py` + `commons.py` — a busca e o download das figuras no Wikimedia
  Commons (só CC0, domínio público, CC BY e CC BY-SA), as folhas de contato
  para revisão visual e o `gerar`, que escreve `figuras/figuras.json` e
  `figuras/FONTES.md`.
- `montar.js` — junta texto da banca + gabarito + entrada + matéria + figura
  (figuras.json + legendas.js) + imagem da banca e reescreve `banco.js`.
  Aborta em qualquer inconsistência (número inexistente, área errada,
  alternativas em imagem sem `alternativasImagem`, campo faltando, figura sem
  legenda ou legenda sem figura, imagem da banca sem arquivo, tabela que não
  reproduz o enunciado).
- `serializar.js` — a escrita de `banco.js` (chaves sem aspas, ordem fixa).
- `normalizar.js` / `normalizar.py` — a mesma normalização de texto nas duas
  linguagens (`testes.py` confere a paridade).
- `testes.py` — os testes das ferramentas: `python ferramentas/testes.py`.
- `conferir_readme.js` — a tabela acima contra `banco.js`.
- `pdf.py` — os PDFs do caderno pelo Chrome sem janela, um por área.
- `videos.py` + `questoes_json.js` + `videos/` — a escolha dos vídeos do
  YouTube (lista branca `canais.json`, `candidatos.json`, `escolhas.json`,
  `amostra-busca.json` para os testes) e o `gerar`, que escreve `videos.json`.
  Igual ao AMRIGS (verbos `canais`, `buscar`, `escolher`, `buscar-extra`,
  `trocar`, `comentadas`, `conferir`, `gerar`); a camada ainda não foi
  preenchida para o TEGO.
- `selecao.md` — as escolhas e o motivo de cada uma.

## O modelo de uma questão, a página, o caderno e o PDF

Iguais ao banco AMRIGS (`med/amrigs/README.md`: "O modelo de uma questão",
"Figuras", "Vídeos (QR codes)", "A página na tela", "Caderno", "PDF",
"Verificação" e "Como mexer sem quebrar" valem aqui palavra por palavra), com
estas diferenças: o `meta` (banca FEBRASGO, cinco áreas novas, quatro fontes,
`numeros.porArea` = por prova, `corte` = 60% em cada prova para a 2ª fase); a
abertura do comentário "Questão N (TEGO Ginecologia 2025)"; o crédito da
imagem da banca com FEBRASGO; a projeção da página e do caderno, que fala dos
60% em cada prova (não há Certificado de Bom Desempenho); as chaves do
localStorage `tego:*`; e o cabeçalho corrido "Caderno TEGO · FEBRASGO".

### Caderno: cada questão no alto da página

Pedido do usuário (2026-12-01): a questão nunca começa no meio da página, e o
branco que sobra antes dela é preenchido pelo quadriculado de escrever. No
impresso, `.questao { break-before: page }`; o divisor da área abre a página e
a primeira ficha vem embaixo dele (`.divisor + .questao { break-before: auto
}`). O `pdf.py` imprime cada apostila duas vezes: na 1ª lê em que página cada
ficha começa e mede o branco no pé da última página dela (o ponto mais baixo
pintado na área útil que não seja fundo branco); na 2ª passa as páginas
(`&paginas=`) e esses milímetros (`&sobra=`, menos 1,5 mm de folga) pela URL,
e o `caderno.js` soma a sobra à pauta "Minhas anotações" (`.notas .linhas {
min-height: calc(50mm + var(--sobra, 0mm)) }`). A conferência do PDF final
exige cada ficha no alto da sua página (cabeçalho até 25 mm do topo), nas
mesmas páginas da 1ª passada, e no máximo 6 mm em branco no pé da última
página de cada uma (a primeira ficha, embaixo do divisor da área, pode descer
15 mm a mais). Se a pauta, ao crescer, ainda deixa branco em alguma ficha (a
causa não foi apurada), o `pdf.py` imprime de novo — até
cinco passadas — dando a essa ficha o que faltou; a que empurrar a ficha
seguinte volta ao tamanho anterior. Os PDFs ficam no artefato mesmo quando a
conferência falha. Impresso pelo navegador, sem a medida, a ficha começa no
alto da página e a pauta fica com os 50 mm. Os blocos que não se partem
(figura, post-its, faixa dos QR codes) ainda podem deixar um resto de página
no meio de uma ficha. No mesmo dia, a etiqueta que o `pdf.py` procura passou a
ser a do cabeçalho da ficha ("TEGO Ginecologia 2025 · Questão 45"): a de antes
("Questão 45 · TEGO Ginecologia 2025") é a linha de fonte do fim do
comentário, e o índice das apostilas impressas até então apontava a página em
que o comentário de cada ficha terminava, não a em que ela começava.

## Verificação

`node verificar.js` (o harness: forma do banco, fidelidade ao texto da prova,
gabarito oficial, comentário, Simplificando, matéria, figuras, imagens da
banca, página e caderno num DOM falso), `node controles.js` (os controles
negativos: cada um planta um defeito e exige que o harness o pegue), `python
ferramentas/testes.py` (as ferramentas: extração dos dois leiautes, gabaritos,
imagens, montagem, vídeos) e `node ferramentas/conferir_readme.js` (a tabela
de números e a frase dos vídeos deste arquivo contra o banco). Tudo verde
antes de cada deploy.
