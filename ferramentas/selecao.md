# Seleção das questões — banco TEGO

Regra geral (spec de 2026-11-11, `docs/superpowers/specs/`): cinco apostilas de
50 questões — Obstetrícia, Ginecologia, Oncologia, Reprodução, Mastologia —,
só questões reais do TEGO, das edições públicas (2022: caderno oficial; 2025:
a prova reproduzida no Guia da Aprovação TEGO 2026 do Estratégia MED).
Prioridade: tudo de 2025 que cabe na apostila, depois 2022 completa até 50 por
cobertura de tema. Ids `<area>NN` na ordem das fontes (`meta.fontes`:
Ginecologia 2025, Obstetrícia 2025, Ginecologia 2022, Obstetrícia 2022) e,
dentro da fonte, pelo número da questão.

## Alternativas em imagem (fora até a sessão 7; no banco desde o lote 3, sessão 8)

- Ginecologia 2022 nº 54 (POP-Q em quadros) e nº 55 (desenhos de cirurgias).
- Ginecologia 2025 nº 45 (quatro ultrassonografias como alternativas).
- Ginecologia 2023 nº 1, 11, 18, 27, 57 e 59 (ver a seção da sessão 6).

## A área de cada questão (mapa em `cadernos/<fonte>-areas.json`)

Classificação à mão das 240 questões, pelos enunciados, em 2026-11-11.
Totais por área: Obstetrícia 115 · Ginecologia 54 · Reprodução 40 · Oncologia
15 · Mastologia 13 (= 237 + 3 fora).

| Fonte | Obstetrícia | Ginecologia | Oncologia | Reprodução | Mastologia |
|---|---|---|---|---|---|
| Ginecologia 2025 | — | 29 | 5 | 19 | 6 |
| Obstetrícia 2025 | 56 | — | 1 (nº 11, câncer de colo na gestação) | 1 (nº 41, DIU na cesárea) | 2 (nº 8, mastite puerperal; nº 21, nódulo na gestante) |
| Ginecologia 2022 | — | 25 | 9 | 19 | 5 |
| Obstetrícia 2022 | 59 | — | — | 1 (nº 58, laqueadura na cesárea) | — |

Só Obstetrícia chega a 50 com duas edições. As outras quatro apostilas saem
com o que há e crescem quando entrar a terceira fonte (decisão do usuário:
Guia 2024 do Estratégia, cadernos da área do candidato, ou outra).

## Obstetrícia (sessão 1, 2026-11-11 — 50 questões, todas do TEGO Obstetrícia 2025)

A prova de Obstetrícia de 2025 tem 56 questões obstétricas (as outras quatro
são de Mastologia — 8 e 21 —, Oncologia — 11 — e Reprodução — 41). Pela regra
"edição mais nova primeiro", as 50 vêm todas de 2025; ficaram de fora (até o lote 2, sessão 7) seis que
repetiam um tema já coberto por outra questão da mesma prova:

- 3 (fórceps de Simpson que falha — o parto instrumental está nas 9 e 55);
- 7 (perda ponderal fisiológica de 1 kg com 12 semanas);
- 14 (alterações metabólicas da hiperêmese — a conduta está na 13);
- 19 (gestante pós-bariátrica com dor epigástrica — a bariátrica está na 13);
- 29 (ascaridíase na gestação);
- 56 (eclâmpsia iminente no puerpério — o sulfato de magnésio está nas 43 e 59).

`obst01`–`obst50` = Obstetrícia 2025 nº 1, 2, 4, 5, 6, 9, 10, 12, 13, 15, 16, 17, 18, 20,
22, 23, 24, 25, 26, 27, 28, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44,
45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 59, 60 (ordem do caderno).

As 59 questões obstétricas de **Obstetrícia 2022** ficam disponíveis para uma
segunda apostila de Obstetrícia ou para trocas que o cliente peça.

## Ginecologia (sessão 2, 2026-11-11 — 50 questões: 29 de 2025 e 21 de 2022)

Entram todas as 29 ginecológicas (mapa de áreas) da prova de Ginecologia de
2025 — nº 1, 2, 5, 7, 10, 11, 12, 13, 14, 19, 21, 22, 29, 31, 32, 33, 34, 37, 39,
42, 43, 44, 46, 48, 49, 54, 57, 58, 60 (`gine01`–`gine29`) — e 21 das 25 de 2022:
nº 2, 8, 14, 17, 19, 22, 23, 24, 25, 27, 28, 29, 30, 31, 44, 50, 51, 52, 53, 59, 60
(`gine30`–`gine50`). Ficaram de fora, de 2022, quatro cujo tema 2025 já cobre:

- 18 (SUA pela FIGO com imagem — a 43 e a 48 de 2025 fazem o mesmo);
- 21 (vaginose citolítica — a 46, a 54 e a 58 de 2025 cobrem as vulvovaginites);
- 56 (incontinência de esforço — a 5 de 2025 e a 29 de 2022 cobrem a uroginecologia);
- 58 (profilaxia pós-estupro — igual à 60 de 2025).

## Reprodução (sessão 3, 2026-11-11 — 40 questões: 19 + 19 + 1 + 1)

Entram todas as 40 questões que o mapa de áreas marca como Reprodução — a
área não chega a 50 com as duas edições, e a apostila sai com o que existe,
sem repetir tema. Da prova de Ginecologia de 2025, nº 3, 4, 15, 16, 17, 20, 25,
26, 27, 30, 35, 36, 38, 41, 50, 52, 53, 55, 56 (`repro01`–`repro19`); da de
Ginecologia de 2022, nº 1, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 20, 26, 32, 33, 34,
38, 39, 57 (`repro21`–`repro39`); da de Obstetrícia de 2025, nº 41, o DIU na
cesárea (`repro20`); da de Obstetrícia de 2022, nº 58, a laqueadura sem
consentimento (`repro40`). Três temas aparecem duas vezes e ficaram os dois,
porque a resposta muda com o caso: contracepção de emergência (2025 nº 38 e 2022
nº 1 e 12), hidrossalpinge (2022 nº 26 e 38) e SOP (2025 nº 16, 2022 nº 4, 7 e
20, cada uma com uma pergunta diferente — induzir, diabetes, pele, hirsutismo
refratário).

## Oncologia (sessão 4, 2026-11-12 — 15 questões: 5 + 1 + 9)

Entram todas as 15 questões que o mapa de áreas marca como Oncologia — é tudo o
que as duas edições têm, e a apostila sai com 15. Da prova de Ginecologia de
2025, nº 9, 18, 23, 40, 59 (`onco01`–`onco05`); da de Obstetrícia de 2025, nº 11,
o câncer do colo com oito semanas de gestação (`onco06`); da de Ginecologia de
2022, nº 15, 16, 42, 43, 45, 46, 47, 48, 49 (`onco07`–`onco15`). O colo do útero
domina (nove das 15: lesões precursoras, colposcopia, vacina, carcinoma invasor
e a sua hemorragia), e o resto é endométrio (hiperplasia atípica, tamoxifeno,
adjuvância), ovário (massa anexial, disgerminoma), vagina (NIVA) e BRCA1. A
mama é Mastologia. Nenhuma repete tema de outra.


## Mastologia (sessão 5, 2026-11-27 — 13 questões: 6 + 2 + 5)

Todas as questões de mama das quatro provas, na ordem de `meta.fontes`: Ginecologia 2025 nº 6, 8, 24, 28, 47, 51 (`masto01`–`masto06`), Obstetrícia 2025 nº 8 e 21 (`masto07`–`masto08`), Ginecologia 2022 nº 35, 36, 37, 40, 41 (`masto09`–`masto13`); a Obstetrícia 2022 não tem questão de mama. Temas: risco hereditário (CDH1, família BRCA1 com prótese), quimioprevenção pelo modelo de Gail, carcinoma invasor inicial (conservadora, sentinela, radioterapia), carcinoma ductal in situ, câncer na gestação, tumor filoide, fluxo papilar e papiloma intraductal (duas questões, uma de 2025 e uma de 2022, com condutas diferentes: biópsia e diagnóstico), cisto simples sintomático, abscesso puerperal, abscesso subareolar recidivante da tabagista e complicações da cirurgia mamária. Nenhuma repete tema de outra; oito trazem a imagem da banca (mamografias, ultrassons e fotos clínicas, em `figuras/banca/`). Nenhuma anulada e nenhuma fora.


## Terceira edição — TEGO 2023 (sessão 6, 2026-11-27 — 114 questões: Ginecologia 54 + Obstetrícia 60)

A prova do TEGO 2023 veio inteira do Guia da Aprovação TEGO 2024 do Estratégia MED (`tego2024-guia-estrategia.pdf`, pp. 5–48; gabarito pp. 49–50), extraída como `tego2023g` e `tego2023o` (ver `cadernos/FONTES.md`). Entrou **tudo o que é aproveitável**, sem seleção por tema, porque o alvo de 250 questões pedia a edição inteira; as duas fontes ficam no fim de `meta.fontes` para não renumerar os ids anteriores.

- **Obstetrícia (`obst51`–`obst110`, 60)**: Ginecologia 2023 nº 36 (aborto legal na adolescente) e a Obstetrícia 2023 nº 1–2 e 4–60 (a nº 3, abscesso mamário puerperal, foi para Mastologia). A Obstetrícia imprime em volumes (1–50 e 51–110; desde o lote 2, também 111–175).
- **Ginecologia (`gine51`–`gine75`, 25)**: Ginecologia 2023 nº 6, 7, 9, 12, 13, 14, 19, 21, 22, 24, 37, 38, 40, 43, 44, 45, 46, 47, 48, 51, 53, 54, 55, 56, 58 — sangramento, infecções, uroginecologia, cirurgia e dor pélvica.
- **Reprodução (`repro41`–`repro58`, 18)**: Ginecologia 2023 nº 8, 15, 20, 23, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 39, 41, 49, 52 — contracepção (critérios da OMS), SOP, hirsutismo, amenorreia, insuficiência ovariana, climatério, reprodução assistida, pessoa trans; a nº 41 (insensibilidade androgênica) está aqui, como a 2025 nº 56.
- **Oncologia (`onco16`–`onco19`, 4)**: Ginecologia 2023 nº 17, 42, 50, 60.
- **Mastologia (`masto14`–`masto20`, 7)**: Ginecologia 2023 nº 2, 3, 4, 5, 10, 16 e Obstetrícia 2023 nº 3.
- **Fora (6)**: Ginecologia 2023 nº 1, 11, 18, 27, 57 e 59, com alternativas em imagem (entraram no lote 3, sessão 8).

Critério de área, o mesmo das sessões anteriores: contracepção, SOP, hirsutismo, climatério, amenorreia e pessoa trans em Reprodução; SUA, miomas, infecções, uroginecologia e cirurgia em Ginecologia; vacina do HPV e investigação do sangramento pós-menopausa em Oncologia; aborto legal em Obstetrícia. Quarenta e quatro questões trazem a imagem da banca (`figuras/banca/tego2023*`).


## Lote 2 — a reserva (sessão 7, 2026-11-30 — 69 questões: Obstetrícia 65 + Ginecologia 4)

Decisão do usuário: antes de buscar outras provas, entra tudo o que as três edições ainda tinham de aproveitável — as questões que as seleções das sessões 1 e 2 deixaram de fora por repetir tema e a Obstetrícia 2022 inteira, que nunca tinha entrado.

- **Obstetrícia (`obst111`–`obst175`, 65)**: Obstetrícia 2025 nº 3, 7, 14, 19, 29 e 56 (`obst111`–`obst116`) e Obstetrícia 2022 nº 1–57, 59 e 60 (`obst117`–`obst175`; a nº 58 já estava em Reprodução). Imprime como volume 3 (`caderno-obst-3.pdf`).
- **Ginecologia (`gine76`–`gine79`, 4)**: Ginecologia 2022 nº 18 (pólipo endometrial, PALM-COEIN), 21 (candidíase × vaginose citolítica), 56 (sling de uretra média) e 58 (profilaxia das IST após violência sexual).

Cada entrada leva `lote: 2`; o `montar.js` ordena por (lote, fonte, número), e as 282 questões anteriores mantêm os ids. Dezoito trazem a imagem da banca (Obstetrícia 2022 nº 10, 16, 19, 20, 22, 23, 24, 34, 35, 39, 43, 44, 51, 55, 56, 57 e 59, e Ginecologia 2022 nº 18). Com isso, as três edições estavam inteiras no banco: 351 questões, fora as nove com alternativas em imagem.

## Lote 3 — as alternativas em imagem (sessão 8, 2026-12-01 — 9 questões: Ginecologia 8 + Reprodução 1)

Decisão do usuário ("do both", depois de conferir que todas as imagens da prova estão nas apostilas): entram as nove questões cujas alternativas são imagens, e as duas tabelas achatadas da Obstetrícia 2023 viram tabelas.

- **Ginecologia (`gine80`–`gine87`, 8)**: Ginecologia 2025 nº 45 (endometrioma em vidro fosco, `gine80`), Ginecologia 2022 nº 54 (POP-Q da cúpula estádio III, `gine81`) e 55 (pessário na incontinência de esforço antes da gestação, `gine82`), Ginecologia 2023 nº 1 (mioma FIGO 6, `gine83`), 11 (FIGO 1 na histeroscopia, `gine84`), 18 (mioma parido, torção pela vagina, `gine85`), 57 (publicidade médica, Resolução CFM 1.974/2011, `gine86`) e 59 (portais da laparoscopia, `gine87`).
- **Reprodução (`repro59`, 1)**: Ginecologia 2023 nº 27 (SIU de levonorgestrel na anemia falciforme com fluxo volumoso).
- **Tabelas**: Obstetrícia 2023 nº 30 (`obst80`, metanálise da covid-19 na gestação) e nº 47 (`obst97`, titulações de VDRL por idade gestacional).

Cada entrada leva `lote: 3` e `alternativasImagem` (os arquivos de `figuras/banca/`, de A a D; no guia de 2023 a grade é A C / B D). As 351 anteriores mantêm os ids. Agora as três edições estão inteiras: 360 de 360.
