# Estado dos itens · Divulgação e produção · Projecto Comunitário de Milreu

> © 2026 Fernando Rodrigues de Jácomo. Produzido no âmbito do Projecto Comunitário de Milreu. Consultar `RIGHTS.md`.
> **DOCUMENTO VIVO (canónico de referência) — consultar e atualizar a cada evolução.** Última atualização: **2026-10-07** (fecho da ronda de editoração complementar: Itens 4·7·9·10·11·12).
> **Âmbito:** documentação de estado (o que é · o que foi feito · como · histórico · estado da última versão). Cobre os itens **1–12**.
> **Método:** baseado em ficheiros do repositório, datas, documentos de decisão e verificações diretas. Estados reportados **tal como registados** — não se infere aprovação onde nenhum ficheiro a declara. Pontos por confirmar estão marcados.
>
> **🟢 ESTADO GLOBAL (2026-10-07): `EDITORIAL/DESIGN COMPLETO ATÉ AOS GATES FÍSICOS/PREPRESS`.** Patch transversal MSF 2026 (2–9) **mergeado** (#74–#83). **Ronda complementar 2026-10-06/07 mergeada:** Item 4 editorial congelado (#111) · Item 7 reconstruído em SVG vetorial + AAMLF (#106/#110/#113) · Item 9 direitos por imagem + pacote PRESS_EDITORIAL_USE (#105/#107/#108/#109) · Item 10 Folha de Sala FINAL ART READY (#114/#115) · Item 11 Manual do Expositor HUMAN CONTENT/DESIGN PASS (#116) · Item 12 revertido ao legado + decisão tipográfica final (#111/#112). **Nenhum item novo está `DONE`:** os estados fecham em **HUMAN DESIGN/CONTENT PASS** e aguardam *gates de produção* — **prepress CMYK/ICC da gráfica**, **teste físico do QR**, **validação física VEVOR/embalagem/armazenamento** (Item 11) e **correção PSD** (Item 12). Ver §«Pendências transversais». Regra viva em `docs/governance/IDENTITY_2026_MUSEUS_SEM_FRONTEIRAS.md`.

## Resumo — estado dos itens 1–12 (2026-10-07)

| # | Item | O que é | Estado atual |
|---|---|---|---|
| 1 | Painéis da exposição | 12 painéis «Entre Ruínas e Memórias» (totem) | **PRODUCTION LOCKED / IN PRINT · EDIÇÃO 2026 FECHADA** — 12 painéis · **841×1800** (`841×2000` **SUPERSEDED/NÃO USAR**) · **ficheiros já enviados à gráfica**; **nenhuma** alteração editorial/gráfica/técnica nesta edição. **T2 `DEFERRED TO FUTURE EDITION`**. Prepress **deixa de ser gate ativo** desta edição. Próxima fase: **RECEPÇÃO / QA FÍSICO** |
| 2 | Website | Portal `projectomilreu.pt` (estático) | **LIVE**, `noindex`; barra canónica de 5 logótipos; Media/Press + Identidade; bloco 2026. **2026-10-05:** **Enforce HTTPS ativado** (http→301→https, sem mixed content); página **`#/direitos`** publicada (PR #102); **formulário «Quero expor» OPERACIONAL** (fetch direto à Edge Function, site mantém-se estático/`demo`, e-mail real validado). **Pendente:** decisão de **indexação pública** (remover `noindex` + decisões SEO) e **tradução real EN/ES/FR** |
| 3 | Orçamento 3D | Consulta de mercado (impressora + filamentos) | **VERSÃO FINAL — consulta de mercado** (2026-10-07: selo «DRAFT» substituído por «CONSULTA DE MERCADO · VERSÃO FINAL» por decisão do responsável; dados/preços inalterados). Identificação administrativa **«PROJECTO COMUNITÁRIO DE MILREU / MUSEUS SEM FRONTEIRAS»** (PR #75, GOV-MSF-2026 v3). **Não é adjudicação** — decisão de compra continua por registar; direcção recomendada documentada (Adventurer 5M + enclosure; Kobra S1 Combo alternativa). CMYK gráfica pendente |
| 4 | Poster de congresso | Poster A0 académico | **2026-10-06: EDITORIAL CONTENT FROZEN / HUMAN DESIGN PASS** (PR #111) — prova v9 com **Objectivo** + **Diagnóstico e resultados (2024: 532 respostas; 7,6/10 visitantes)** + **Discussão integrada** + **contacto** (a78190@ualg.pt) + **Referências 16 pt** (Hauschild&Teichner 2002 · Jácomo 2025 · Moshenska 2017); 0 colisões, folga +22,5 mm. SVG final + prova RGB A0 em `docs/dissemination/poster-congresso/final/`; `print-A0` com barra canónica 5 logos + identificador 2026 (PR #74). **Gate restante:** FASE B / prepress (CMYK/fontes + QR final) |
| 5 | Flyer + Marcador | Materiais do Museu | `print/` (Flyer A6 + Marcador 59×214) + **CMYK PDF/X** com **identificador 2026** (Archivo caps) no bloco institucional; flyer verso 4 níveis com respiro; marcador verso compacto (PR #78). **Gate:** CMYK gráfica |
| 6 | Convite ao Inquérito | Peça de conversão (A6/A4/A3/digitais) | **FINAL ART** (PR #77/#82) — identificador 2026 no **bloco institucional top-anchored** (QR independente, quiet zone limpa); 5 formatos + CMYK; digitais 1080×1350 (bloco completo) e 1080×1920 (safe-area). **Gates:** CMYK gráfica + **teste físico do QR** |
| 7 | Dossiê «convite ao convite» | Booklet A5 4 páginas (distribuição PDF) | **FINAL ART — AAMLF DISPLAY SYSTEM + SVG VETORIAL** (2026-10-06/07) — **P3** reescrita (sistema de expositores AAMLF: 7 estruturas metálicas/14 faces, diagramas 2+2+3 e ziguezague, montagem autónoma em desenvolvimento/esquema conceptual) + **P4** com bloco **PARCERIA E ACOMPANHAMENTO** (AAMLF/Meira Pinto/morada) + linha MSF (PR #106); previews sincronizados com os PDFs (PR #110). **2026-10-07:** gerador reconstruído com backend **SVG vetorial editável** (texto vivo, 4×07_P1–P4; PNG byte-idêntico) + PDFs DIGITAL/PRINT/LIVRETO_A4 regenerados (PR #113). **NIF fora do repo**; fotos só referência (→ Item 11). **Aguarda prepress** (CMYK/fontes) |
| 8 | Cartaz local | Master/template editável A3+A4 por local | **TEMPLATE READY / STAND BY** (PR #80/**#97**) — master versionado com **slot 2026** + **template SVG A3/A4** (campos locais em vetor-texto vivo). **Não** se geram cartazes de evento sem local/data; prepress quando houver evento |
| 9 | Kit Digital + Press Kit | Pacote para anfitriões/imprensa/parceiros | **PRESS EDITORIAL PACKAGE READY / GENERIC & HOST REDISTRIBUTION GATED** (2026-10-06, PRs #105/#107/#108/#109) — matriz de direitos por imagem aplicada (#105) + auditoria de impacto AAMLF (#107) + reconciliação **MM202601→YES** e taxonomia (#108). `press_editorial_use=YES`: **MM202601** (Festa da Pinha/Torre do Tombo, c/ termos da fonte), MM202603, MM202608, MM202613; **YES c/ restrição**: MM202602; **NO**: MM202604/MM202627/MM202631. `host_partner`=PENDENTE e `generic`=NO (todas). Pacote **`04_IMAGENS/PRESS_EDITORIAL_USE/`** (5 JPEG + créditos + texto obrigatório) (#109). Previews regenerados (sem taxonomia superseded); kit + taxonomia de entidades (sem duplicar AAMLF) atualizados; **NIF fora do kit**. **ZIP público genérico + republicação por anfitrião bloqueados** |
| 10 | Folha de Sala / Guia breve | A4 frente/verso (PT-PT), complemento aos 12 painéis | **2026-10-07: HUMAN DESIGN PASS / FINAL ART READY / PRODUCTION GATE PENDING** (MERGED PR #114 + fix #115; **revisão 07b: fotografias + 2-up**). **2026-10-07b (decisão do responsável):** a decisão «sem fotografia» foi **substituída** — a Folha passa a incluir **2 fotografias do acervo** (frente MM202608 Ruínas/homem+bicicleta; verso MM202602 jovens anos 1950; ambas `project_official_publication=YES`, sem IA, com legenda+crédito «Aldeia de Estoi — Luís Barriga»; texto apertado; zero overlap reverificado). Criada **versão de impressão simplificada 2-up** (A4 paisagem: Folha 1=2×frente, Folha 2=2×verso; mesma arte replicada; cortar ao meio → 2 folhas A5; duplex margem CURTA). A4 F/V, DS integral (Fraunces/Spectral/Archivo). Frente: cabeçalho (MUSEU·PROJECTO + MSF 2026) · título · intro · COMO PERCORRER · **índice Q1–Q12** (fonte de verdade = sequência de referência, decisão HUMAN; painéis finais do Item 1 não versionados) · rodapé. Verso: Projecto · Como foi construído · CONTINUE+QR canónico · MSF · AAMLF (parceiro) · direitos · rodapé/logos. Finais em `docs/dissemination/folha-sala/`: DIGITAL (RGB+4 links), PRINT (RGB+sangria 3mm+marcas; **CMYK não simulado**), SVG editável, previews, QA_REPORT, MANIFEST. **Gate restante: FASE B (ICC real da gráfica). NÃO marcar DONE.** Margens 18mm; menor corpo 6pt (micro-label rodapé) |
| 11 | Manual do Expositor | Documento operacional da exposição itinerante | **2026-10-07: HUMAN CONTENT/DESIGN PASS / PHYSICAL VALIDATION GATE OPEN (FINAL ART BLOCKED BY PHYSICAL VALIDATION)** (MERGED PR #116) — prova v3 APROVADA (conteúdo/arquitectura/DS/legibilidade/operação); não é FINAL ART. Manual (21 pág. A4, DS, operacional, imprimível/B-W-safe) em `docs/dissemination/manual-expositor/`: capa·índice clicável·12 secções (antes/receber/check-in/armazenamento/montagem VEVOR/percurso/AAMLF fallback/durante/danos/check-out/embalagem/métricas+avaliação)·anexos A–G imprimíveis. Kit: 12 painéis Q1–Q12 + **6 suportes VEVOR SW-03** (VEVOR×AAMLF separados). PDF prova (bookmarks+links+QR), source reprodutível, REFERENCIAS_TECNICAS, PROPOSTA_INQUERITO (PENDING HUMAN APPROVAL), PENDING_PHYSICAL_VALIDATION. **Sem specs inventadas** (carga/espessura/2-painéis-por-suporte = gate físico; envelope/armazenamento PENDING). **Não FINAL/DONE.** Gate: teste físico painéis+suportes → aprovação → regenerar |
| 12 | Poster de Congresso 2 | Adaptação editorial 2026 de poster académico aprovado | **FINAL (opção C) DELIVERED** (PR **#97**) — corpo aprovado **PRESERVADO** + rodapé 2026 em vetor + barra canónica; SVG editável. Divergência grafia corpo («Projeto») vs rodapé («Projecto**») **aceite** (preservação do design). **2026-10-06/07: CONTENT PASS / FINAL ART PENDING SINGLE PSD TEXT CORRECTION** (PR #111 trouxe a revisão; **PR #112 reverteu ao legado** após decisão final) — **peça legada aprovada**: preservar tipografia original (Bebas Neue títulos · Acumin Pro corpo · Source Sans 3 autoria · Archivo rodapé 2026 — coexistência intencional). Normalização para DS **SUPERSEDED**. Única alteração: `(n=385)`→`(532 respostas)` **no PSD em Acumin** (mesmo peso/corpo/leading/tracking/caixa). Provas Archivo = PROOF ONLY/SUPERSEDED. Arte revertida ao legado (== main) até chegar o PNG corrigido do PSD. Ver `poster-congresso2/ITEM12_TYPOGRAPHY_NORMALIZATION_2026-10-06.md`. **Gate:** correcção no PSD em Acumin → QA → depois FASE B |

## Nota — directiva de recomposição do bloco institucional (2026-10-02)

Directiva do responsável para **Itens 5, 6 e 7**: o bloco de apoio/parcerias deve ser **recomposto** (não «encaixado no fundo»), **secundário** a título/CTA/QR/site/mensagem, com **estrutura fixa** = *assinatura do projecto* + *subtítulo «Apoio institucional e parcerias»* + *fila/grelha de logótipos*; aumentar espaçamentos sem apertar leading/margens/texto principal. **Marcador:** imagem mantém-se dominante; bloco institucional em **versão condensada com logótipos** (2 filas — 4 logótipos + composição Milreu policromático), não texto. **Item 7:** bloco só na **última página** (fecho editorial). Aplicado em 2026-10-02 (flyer verso, marcador verso, convite A6/A4/A3 + story, dossiê P4).

## Nota — conjunto canónico de parcerias (2026-10-02)

Conjunto **canónico** e ordem (fixado por referência do responsável), aplicado a Itens 4, 5, 6 e 7:

1. **Projecto Comunitário de Milreu** (`logo-projeto-comunitario-milreu.png`)
2. **CCDR Algarve — versão RGB** (`logo-ccdr-algarve.png`; fonte: cultalg.gov.pt / «CCDR Algarve - RGB»)
3. **Associação dos Amigos do Museu do Lyceu de Faro** (`logo-associacao-amigos-museu-lyceu-faro.png`)
4. **Milreu policromático** (`Milreu_policromatico.png`) — composição **indivisível**: República Portuguesa (Cultura, Juventude e Desporto) + Património Cultural, I.P. + Milreu («sempre juntos»)
5. **Universidade do Algarve — completo** (`logo-ualg-completo.png`)

- **Cabeçalho:** «APOIO INSTITUCIONAL E PARCERIAS · INSTITUTIONAL SUPPORT AND PARTNERSHIPS» (bilingue; no marcador 59 mm fica só o texto dos nomes, por legibilidade).
- **Composição:** **alinhada à esquerda**; **espaçamento = 0,6 × altura** (mesma proporção do gap interno do trio do Milreu policromático).
- **Ficheiros canónicos** em `public/media/exhibition/updated/logos/`. Removidos/obsoletos (não reutilizar): `logo-ualg.png` (símbolo só), `logo-museu-lyceu.png`, `logo-republica-portuguesa-cultura.png`, `logo-patrimonio-cultural-DGPC.png`.
- **Direitos:** uso institucional dos logótipos **por confirmar** (`PROVENIENCIA.txt` = «a confirmar»); **não** publicar/distribuir externamente sem confirmação do responsável.

## Patch transversal MSF 2026 — «Museus sem Fronteiras · Iniciativas 2026» (2026-10-03) · CONCLUÍDO

**O que é.** Pacote de governação/copy **GOV-MSF-2026** (`PATCH_2026_MUSEUS_SEM_FRONTEIRAS_v2`, PROJECT GATE PASS). Torna inequívoco o enquadramento das iniciativas de 2026 **sem renomear** o projecto, e aplica-o transversalmente aos Itens 2–9 (Item 1 intocado).

**Arquitetura canónica (fonte única: `docs/governance/IDENTITY_2026_MUSEUS_SEM_FRONTEIRAS.md`).**
- **Projecto Comunitário de Milreu** — marca **principal e permanente** (não é sinónimo de «Museus sem Fronteiras»).
- **PROJECTO COMUNITÁRIO DE MILREU / MUSEUS SEM FRONTEIRAS** — designação **administrativa/programática** do ciclo financiado 2026 (candidatura CCDR); forma completa nos documentos de verba.
- **MUSEUS SEM FRONTEIRAS · INICIATIVAS 2026** — **identificador público secundário** (editorial). **Não** é logótipo, marca, parceiro nem novo nome; compõe-se só com tipografia (**Archivo maiúsculas**) e cores do Design System; fica **fora** da fila de parceiros.
- **Duas iniciativas 2026:** museu itinerante **«Entre Ruínas e Memórias»** + **Circuito Educativo**.
- **Museu do Lyceu** = enquadramento associativo **factual** da candidatura (não autor/proprietário).

**Como foi aplicado, por item (deltas 2026-10-03).**
- **Item 2 — Website:** páginas públicas **Media/Press** (`#/imprensa`) e **Identidade visual** (`#/identidade`) integradas (PR #71/#73), consumindo o Item 9 aprovado + Design System v0.2; **bloco de enquadramento 2026** em `/sobre` e Media/Press (PR #73). Rights gate: só textos + logótipo PNG; SVG/PDF/CMYK/fontes/fotografias protegidos. Postflight (screenshots desktop+mobile) entregue.
- **Item 3 — Orçamento:** identificação administrativa completa (eyebrow + subtítulo das 2 iniciativas) regenerada do pipeline; **GOV-MSF-2026 v3** alargou o âmbito a `docs/procurement/` (PR #75). Dados/preços inalterados.
- **Item 4 — Poster:** regenerado do pipeline com **barra canónica de 5 logótipos** + **identificador 2026** no rodapé institucional, com mais respiro antes de «Parceria e apoio» (PR #74).
- **Item 5 — Flyer + Marcador:** identificador 2026 (Archivo caps) no bloco institucional; flyer verso com **4 níveis e respiro** (QR em coluna própria); marcador verso compacto. PRINT + CMYK PDF/X regenerados (PR #78).
- **Item 6 — Convite:** identificador 2026 no **bloco institucional top-anchored** — **QR = bloco funcional independente (quiet zone limpa)**, separador e bloco institucional **inteiramente abaixo** do QR; identificador secundário à assinatura. 5 formatos + CMYK; **1080×1350** com bloco institucional completo e **1080×1920** com safe-area inferior (PR #77/#82).
- **Item 7 — Dossiê:** enquadramento 2026 **só na P4** (sem reabrir arquitetura); **logos em safe-area real** (não encostam ao corte), coerente em DIGITAL/PRINT/LIVRETO_A4 (PR #79/#83).
- **Item 8 — Cartaz local:** master/template versionado com **slot 2026** (`docs/dissemination/cartaz-local/`); permanece **TEMPLATE READY / STAND BY** — sem cartaz de evento (PR #80).
- **Item 9 — Kit:** bloco «Enquadramento 2026» em README/Quick Start/nota/Fact Sheet + `02_TEXTOS/ENQUADRAMENTO_2026.txt`; manifest/inventory/QA/regras de marca atualizados (PR #76/#81). **RIGHTS GATE das fotografias mantido** — nenhuma ganhou direitos.

**Correções da revisão final humana.** Tipografia do identificador passou a **Archivo maiúsculas** (não itálico), secundária; arquitetura CTA/QR do convite corrigida (QR independente, bloco institucional abaixo); digitais do convite (1080×1350 bloco completo + 1080×1920 safe-area); P4 do dossiê com logos em safe-area. **HUMAN SPACING GATE PASS** (A6/A4/A3) + revisão final.

**PRs (todos MERGED em `main`, HEAD `580e338`):** #71 (Media/Press+Identidade), #74 (poster), #75 (orçamento v3), #76 (Item 9 previews), #77 (convite), #78 (flyer+marcador), #79 (dossiê), #80 (template cartaz), #81 (Item 9 completar), #82 (convite digitais), #83 (dossiê P4). Fecho verificado: working tree limpo · `validate` exit 0 · 641/641 · outputs 6/7 byte-idênticos aos sources · sem versões finais divergentes.

**Gates de produção mantidos (o patch concluído ≠ tudo DONE):** Item 6 = **CMYK gráfica + teste físico do QR**; Item 7 = **FINAL ART DELIVERED**, aguarda produção; Item 8 = **TEMPLATE READY / STAND BY**; Item 9 = **RIGHTS GATE PENDING** (fotografias + SVG/PDF logo + CMYK + fontes + ZIP público). Prepress CMYK/incorporação de fontes = pendência transversal.

## Ronda complementar de editoração — 2026-10-06 / 2026-10-07 · CONCLUÍDA (até aos gates)

**O que é.** Ronda de **revisão científica/editorial e novos entregáveis de sala** sobre a base MSF 2026 já mergeada. Não reabre identidade nem reabre o Item 1. Todos os PRs abaixo estão **MERGED em `main`**.

**Deltas por item.**
- **Item 4 — Poster (PR #111):** **EDITORIAL CONTENT FROZEN / HUMAN DESIGN PASS.** Auditoria científica das 3 referências; **dados 2024 canónicos** (HUMAN): 532 respostas totais · 422 Algarve · 318 visitaram · 98 não · **7,6/10 satisfação de visitantes** · 9 entrevistas (`n=385` = amostra mínima, **não** efetiva). Adicionados **Objectivo**, **Diagnóstico e resultados (2024)** sem os 422 no bloco principal, **Discussão integrada**, **contacto** e **Referências 16 pt** (Jácomo **2025**, *Anais do Município de Faro* XLVII, 323–358). SVG final + prova RGB A0 em `final/`.
- **Item 7 — Dossiê (PRs #106 → #110 → #113):** P3/P4 para o **sistema de expositores AAMLF** (#106); previews sincronizados com os PDFs (#110); gerador **reconstruído com SVG vetorial editável** de texto vivo, PNG byte-idêntico, + PDFs DIGITAL/PRINT/LIVRETO_A4 regenerados (#113).
- **Item 9 — Kit/Press (PRs #105/#107/#108/#109):** matriz de direitos **por imagem** (#105), auditoria de impacto AAMLF (#107), **MM202601→YES** + taxonomia de entidades (#108) e pacote **`PRESS_EDITORIAL_USE`** com texto obrigatório de crédito (#109). `generic`=NO e `host_partner`=PENDENTE em todas → ZIP público/republicação continuam bloqueados.
- **Item 10 — Folha de Sala (PRs #114 + #115):** **novo entregável.** A4 F/V, PT-PT, **sem fotografia**, índice Q1–Q12, DS integral; DIGITAL (RGB + hyperlinks) + PRINT (sangria 3 mm + marcas, CMYK não simulado) + SVG editável. **HUMAN DESIGN PASS / FINAL ART READY.** Fix: hyperlink de direitos → `#/direitos` (#115).
- **Item 11 — Manual do Expositor (PR #116):** **novo entregável.** Manual operacional de 21 pág. A4 (receção→montagem VEVOR→percurso→AAMLF *fallback*→danos→check-out→devolução), anexos A–G imprimíveis, fluxo documental por `a78190@ualg.pt`. **HUMAN CONTENT/DESIGN PASS — FINAL ART BLOCKED BY PHYSICAL VALIDATION.**
- **Item 12 — Poster 2 (PRs #111 → #112):** a revisão entrou em #111 (corpo Archivo-mix) mas a **decisão final** preservou a **peça legada** → #112 reverteu a arte ao legado. Única alteração pendente: `(n=385)`→`(532 respostas)` **no PSD em Acumin** (externo).

**Gates que permanecem (realmente de produção/físicos).** Prepress **CMYK/ICC da gráfica** + incorporação de fontes (Itens 4·7·10·12) · **teste físico do QR** · **validação física** VEVOR/embalagem/armazenamento + **URL/QR do inquérito** (Item 11) · **correção PSD** em Acumin (Item 12) · direitos `host_partner`/`generic` e **ZIP público** (Item 9). **Nenhum destes itens está `DONE`.**

## Nota de fonte-de-verdade (ler primeiro)
- O **Item 1 (exposição)** está versionado em Git desde o início. O **PR #63** (`28bae5e`, 2026-10-01) versionou as **versões de impressão** de disseminação (poster `print-A0/`, materiais `print/`) + o **README/vFinal do orçamento**. O **PR #64** (`aa0e018`, 2026-10-01) versionou a **arte-final do Item 6** (`convite-inquerito/final/`). A **arte-fonte** de disseminação (poster `proof/`, materiais `v6.x`, previews do convite `v1–v6`) e os **geradores em `scratchpad/`** **continuam não versionados** — para essas, o estado assenta em README + datas de ficheiro.
- Site **verificado ao vivo** em 2026-10-01: `https://projectomilreu.pt` responde HTTP 200 (GitHub Pages). Documentos de deployment que digam «não publicado» estão **desatualizados**.

---

## Item 1 — Painéis da exposição «Entre Ruínas e Memórias»

**O que é.** Conjunto de **12 painéis** físicos (formato totem) da exposição itinerante do Museu de Memórias de Milreu. Bilingue (pt-PT/EN), grafia pré-AO90 «Projecto».

**O que foi feito.** 12 painéis Q01–Q12 — **PRODUCTION LOCKED / IN PRINT · EDIÇÃO 2026 FECHADA** (2026-10-05): ficheiros de impressão **CMYK já enviados à gráfica** (**Gráfica Ossonoba**, 2026-09-29); **nenhuma** alteração editorial/gráfica/técnica nesta edição (não regenerar PDFs, não alterar ICC/fontes, não corrigir T2, não acrescentar MSF, não alterar QR, não substituir imagens, não reabrir Q1–Q12). Formato canónico **841×1800** (2000 SUPERSEDED/NÃO USAR). **Prepress deixa de ser gate ativo** desta edição. Próxima fase: **RECEPÇÃO / QA FÍSICO** (ver `docs/exhibition/ITEM01_PRODUCTION_RECEIPT_2026.md`). Decisões de composição aprovadas para Q3 e Q4; reenquadramento de Q8 (transparência de IA) e Q12 (vozes reais da comunidade). Trio institucional de logótipos. MM202617: produção física autorizada **com divulgação explícita de IA**; **QR final proibido**.

**Actualização 2026-10-12 (decisão humana).** A gráfica imprimiu só **Q01–Q06**. O **Q12** foi reaberto (único) e tem **arte-final aprovada**: banda «Agradecimentos» (defeituosa) → **ficha técnica** com os créditos canónicos 2026 + «Apoiado pela CCDR Algarve, I.P.»; gerador e README em `docs/exhibition/q12-reabertura/`; ficheiro final em `_private/` (fora do Git). Ficheiros enviados à gráfica = Drive «3- Panels» (841×1800 + 20 mm sangria, CMYK). Falta: substituir Q12 no Drive + avisar gráfica. Ver «Registo incremental por item».

**Como foi feito.** Builds em `scratchpad/rebuild_all.py` + builds por painel (`build_q1_v5.py`, `build_q4_v3.py`, `build_q8_v3.py`, `build_q12_v2.py`); SVGs em `docs/exhibition/svg/`; CMYK genérico (não o ICC específico da gráfica); raster ~91 PPI.

**Histórico.** Baseline migrou de **841×2000 → 841×1800** (pedido da gráfica). Produção em `docs/exhibition/PRINT_841x1800_bleed20/` (12 PDFs CMYK + ZIP + contact sheet). Decisões em `docs/exhibition/decisions/` (Q3 `c7a2a58`, Q4 `49a2c49`, direitos/Q8 2026-09-15).

**Estado da última versão.** `PRINT_841x1800_bleed20/` — **não há declaração formal de arte-final**. Contradição por reconciliar: `docs/exhibition/STATUS.md` (15-set) diz **«arte-final = 0/12»** e baseline **2000**; `docs/project/WORK_QUEUE_2026-09.md` (30-set) diz **«produção pronta / gráfica aprovou»** e baseline **1800**. Pendente: item editorial **T2 («edifício de cultos»)** em Q2/Q5/Q10; perfil CMYK ICC da gráfica. *(Único item tracked em Git.)*

---

## Item 2 — Website `projectomilreu.pt`

**O que é.** Portal público do projecto — SPA estática (vanilla JS, routing por hash), servida por **GitHub Pages**.

**O que foi feito.** Correção de **i18n do Museu** (strings de interface em 4 idiomas + aviso explícito de fallback quando falta tradução de conteúdo — sem inventar traduções); formulário público **«Quero expor»** (Edge Function só-email → `a78190@ualg.pt` + `fernando.jacomo@yahoo.com`). Ativação **EN/ES/FR**, nova home, navegação simplificada, agenda de exposições (exemplo de demonstração declarado).

**Como foi feito.** `src/` (`main.js`, `views/`, `lib/i18n.js`, `lib/router.js`); Edge Functions em `supabase/functions/`; build `scripts/build.mjs`; publicação pelo workflow manual `.github/workflows/07d-pages.yml` (confirmação `PUBLISH_TECHNICAL_MVP`).

**Histórico.** PR **#58** (fix do workflow + CNAME), **#59** (idiomas + nova home + fix carrossel), **#60** (agenda de exposições), **#62** (i18n Museu + «Quero expor»). Todos mergeados em `main`.

**Estado da última versão.** **LIVE** em `https://projectomilreu.pt` (verificado HTTP 200), com `noindex` — **lançamento editorial continua com gate humano** (`publicLaunch.approved` por decidir). Pendente: configurar secrets do Supabase + `supabase functions deploy exhibition-proposal-intake` para o email do formulário; **tradução real** dos conteúdos EN/ES/FR (trabalho humano futuro). Nota: falha pré-existente de CI `09C.1` em `main`, por investigar.

---

## Item 3 — Orçamento de impressora 3D (Circuito Educativo)

**O que é.** Documento de **consulta de mercado** (não adjudicação) para aquisição de uma impressora 3D FDM + consumíveis para o Circuito Educativo.

**O que foi feito.** Versão **vFinal (2026-10-01)**, A4, 8 páginas: três cotações por modelo (com data e método), comparação técnica das configurações, filamentos (4 cores), cenários de custo total, **avaliação/pontuação** das 3 opções e balanço qualitativo. Recomendação (sem adjudicação): **Adventurer 5M + enclosure = candidata principal**; **Kobra S1 Combo = alternativa técnica**; 5M Pro = fechada de fábrica; A1 Combo = excluída (não cumpre enclosure).

**Como foi feito.** Renderer `scratchpad/orc_vfinal/build.py` (A4, Design System v0.2, PIL→PDF). Fundamentado no `CHECKPOINT_FACTUAL_2026-10-01.md`; preços **medidos** em retalhistas UE (Amazon.es, Flashforge EU, PcComponentes, 3DJake); contradição da loja Anycubic resolvida **no checkout** (produto não entra no carrinho → indisponível). Rótulos de rigor: MEDIDO / DOCUMENTADO / INFERIDO.

**Histórico.** v2 (6 páginas) → **v3** (8 páginas, 30-set) → **vFinal** (8 páginas, 1-out). O STOP GATE do checkpoint foi **levantado por decisão do responsável** em conversa.

**Estado da última versão.** `Orcamento_Impressora_3D_vFinal_2026-10-01.pdf` — **DRAFT · consulta de mercado, sem adjudicação** (commitado + registado no README, PR #63). Por confirmar: portes/totais entregues exatos, **NIF institucional** (AAMLF/Museu do Lyceu de Faro), e a **decisão de aquisição** (humana). Limite de execução indicado: 10 de Outubro de 2026.

---

## Item 4 — Poster de congresso

**O que é.** Poster **A0** (841×1189 mm, retrato) do Projecto Comunitário de Milreu para apresentação em congresso — direcção **académica, texto-protagonista**.

**O que foi feito.** Poster canónico «fechado» = o **académico** (`vFinal-Academic`): blocos «O Projecto», «Do diagnóstico à intervenção», «Metodologia / O que entendemos por Arqueologia Pública e Comunitária», iniciativa **«Entre Ruínas e Memórias»**, **«Circuito Educativo»** (faixa gráfica **abstrata** — grelha/estratigrafia/tesselas, sem ilustração/IA/ícones), «Desenvolvimento em 2026», «Próximos passos», «Parceria e apoio» + logótipos. Gerada a **versão de impressão A0 + sangria 5 mm** + marcas de corte.

**Como foi feito.** Gerador canónico `scratchpad/poster/proof.py` (PIL dual: SVG editável + PNG). A versão de impressão foi **regenerada do gerador canónico** (idêntica ao `vFinal-Academic`) e envelopada com sangria (replicação de bordo) + marcas, 150 dpi, **sem redesenhar** a composição.

**Histórico.** Muitas iterações com **resets totais** do responsável. **Rejeitadas (não reutilizar como fonte):** v1, `gate3/`, **`master/`** (poster retrato «dois pilares», `master.py`), `reset/`. Linha **canónica** = `proof/` (`proof.py`), v2…v9 → `vFinal-Academic`. ⚠️ **Lição desta sessão:** foi gerado por engano um «banner 80×160» a partir do `master/` **rejeitado** (+ má interpretação de «não alterar proporção»); o responsável corrigiu, o banner foi **apagado** e a versão de impressão passou a sair do poster canónico.

**Estado da última versão.** `docs/dissemination/poster-congresso/print-A0/poster_milreu_A0_PRINT_sangria5mm.pdf` (commitado, PR #63). **Atualização 2026-10-02:** rodapé «Parceria e apoio» regenerado com a **barra canónica de parcerias** (5 unidades, ordem fixa, cabeçalho bilingue, **alinhada à esquerda**, gap 0,6×altura) — ver «Nota — conjunto canónico de parcerias»; corrigidos logótipos **não canónicos** usados por engano em montagem anterior. **Não é print-final aprovado:** o **gate de impressão continua aberto** — formato/título do congresso, QR, **CMYK**, incorporação/licença de fontes, direitos das fotografias. A arte mantém o rótulo de rodapé **«PROVA VISUAL — QR e formato do congresso por confirmar»**. A arte-fonte (`proof/`) **não está versionada**.

---

## Item 5 — Flyer + Marcador

**O que é.** Materiais de divulgação do Museu «Entre Ruínas e Memórias»: **flyer** e **marcador de livro**, frente/verso.

**O que foi feito.** Arte **v6.4** (arquitectura congelada). Versões de **impressão** nos formatos pedidos: **Flyer A6** (105×148) e **Marcador 59×214**, frente/verso, com sangria 3 mm + marcas de corte.

**Como foi feito.** Gerador `scratchpad/item5_build/build.py` (PIL, 300 dpi, SVG editável + PNG). As versões de impressão derivam da arte v6.4 por **escala uniforme** (sem distorção): A5→A6 é escala √2; marcador 55×200→59×214 ≈ ×1,07. Sangria por replicação de bordo + marcas. **QR real** para `https://projectomilreu.pt` (site verificado ao vivo).

**Histórico.** v1…v6 (iterações de conceito/arquitectura, vários rejeitados) → **v6.1…v6.4** (ajustes cirúrgicos sobre arquitectura congelada). Técnicas: remoção de borda branca de scan por fração-branca; `img_topfade` (gradiente de topo); sky-trim por `rowfrac`.

**Estado da última versão.** `docs/dissemination/materiais-museu/print/` (4 PDFs + PNG frente/verso, PR #63 + **atualização 2026-10-02**). **Parcerias adicionadas (decisão humana):** **Flyer verso** = **barra canónica** (5 unidades, cabeçalho bilingue, alinhada à esquerda, gap 0,6×altura, com margem de segurança ao corte); **Marcador verso** = **linha de texto** dos nomes das entidades (logótipos ficariam ilegíveis a 59 mm) sob «APOIO INSTITUCIONAL E PARCERIAS». Estados herdados da v6.4 (histórico). **Atualização 2026-10-03 (patch MSF 2026, PR #78 — supersede o estado anterior):** **Flyer e Marcador = FINAL** pós-HUMAN SPACING PASS — identificador «MUSEUS SEM FRONTEIRAS · INICIATIVAS 2026» (Archivo maiúsculas, secundário) no bloco institucional; flyer verso com 4 níveis e respiro (QR em coluna própria, quiet zone limpa); marcador verso compacto. 4 PRINT (PNG+PDF) + 4 CMYK PDF/X regenerados do pipeline. Deixa de aplicar-se «flyer ainda NÃO final». Pendente: **CMYK c/ perfil da gráfica** + incorporação de fontes; **direitos dos logótipos (a confirmar)**. A arte-fonte (`v6.x`) e os geradores continuam **fora do Git** (fase de source pack abaixo trata disto).

---

## Item 6 — Convite ao Inquérito Milreu 2026

**O que é.** Peça(s) de **conversão** para convidar à participação no **Inquérito Milreu 2026** (exposições, comércio, balcões, espaços culturais e online). URL canónica: `https://pt.surveymonkey.com/r/3CFG2MQ`. Marca: **Projecto Comunitário de Milreu** (NÃO «Entre Ruínas e Memórias»). Distinto do Item 5.

**O que foi feito.** **Arte-final entregue e MERGED em `main`** (PR #64, `aa0e018`): 5 formatos **single-face** — **A6, A4, A3, 1080×1350, 1080×1920**. Copy do brief **verbatim** (nada inventado — sem prazo/duração/anonimato/números). **QR real**. Fotografia MM202608. Design System v0.2. **QA técnico PASS**.

**Como foi feito.** Previews: `scratchpad/item6_build/build.py`; arte-final: `scratchpad/item6_build/arte_final.py` (dual **PIL + SVG editável** @300 dpi; QR real via `qrcode`; A6/A4/A3 com sangria 3 mm + marcas; digital em px). Brief em `ITEM06_CONVITE_INQUERITO_v1`. Verificação de segurança do pacote: 0 marcadores estranhos, identidade Milreu confirmada.

**Histórico.** Previews v1 → iterações de layout → **RESET do A6** (rejeitado «ar de cartaz/académico») → A6 **single-sided** (verso eliminado) → **propagação da linguagem** a A4/A3/digital → **ajustes finos** → **arte-final** (v6). Cada passo com decisão humana.

**Estado da última versão: DONE · PRODUCTION GATE PENDING** (decisão humana 2026-10-01). `docs/dissemination/convite-inquerito/final/` (PR #64, commit `3fdc007`).
- design **aprovado** · arte-final **entregue** · SVG editável **PASS** · PDFs **PASS técnico** · QR digital **PASS** (841/841) · Git/PR **concluído**.
- **Pendência de produção (HUMAN GATE):** (a) **teste físico do QR** numa impressão real; (b) **prepress final** — conversão/validação **vetorial e CMYK a partir do SVG mestre** quando a gráfica exigir.
- **Ressalva (decisão humana):** os **PDFs raster 300 dpi** servem como press-ready mas **não são «print-ready definitivo» sem ressalva**; para gráfica, **prioridade ao SVG mestre + prepress**, sobretudo se houver exigência de **CMYK, fontes incorporadas ou PDF/X**.
- Entregáveis: `svg/` (5 SVG editáveis, grupos separados, texto vivo, QR vetorial) · `print/` (PDFs A6/A4/A3, sangria 3mm + marcas, 300 dpi raster) · `digital/` (PNG+JPG 1080×1350 e 1080×1920) · `_PRANCHA_FINAL.png` · `QA_REPORT.md`. **Tudo single-face.**
- **Atualização 2026-10-02 — parcerias (decisão humana):** adicionada a **barra canónica de parcerias** no fundo da **frente** (convite é de face única) em **A6/A4/A3** (cabeçalho bilingue, alinhada à esquerda, gap 0,6×altura, margem de segurança ao corte) e no **story 1080×1920**. **Atualização 2026-10-03 (patch MSF 2026, PR #77/#82 — supersede o estado anterior):** identificador 2026 no **bloco institucional top-anchored** (QR = bloco funcional independente com quiet zone limpa; separador e bloco inteiramente abaixo do QR); **o 1080×1350 passa a ter bloco institucional COMPLETO** (Projecto → identificador → Apoio → logos) e o **1080×1920 tem safe-area inferior**. Já **não** se aplica «post quadrado sem barra». 5 formatos + CMYK PDF/X **re-commitados em `main`**. **QA técnico PASS.** Pendente: CMYK gráfica + **teste físico do QR**. Direitos dos logótipos a confirmar.

*Linguagem (aprovada, v6):* **tudo single-face**; eyebrow «INQUÉRITO MILREU 2026» (vermelho, pequeno, 1 linha) · headline «Milreu também se constrói…» (**maior texto**, 2 linhas) · descrição · **frase de contexto só em A4/A3/digital** · **QR grande** (ação; cresce no A4/A3) + **PARTICIPE** + **URL subordinada** · assinatura discreta; imagem full-bleed (homem+bicicleta). A6 é **single-sided** (verso eliminado por decisão humana). Iterações v1–v6 arquivadas em `convite-inquerito/v*/`.

---

## Item 7 — Dossiê «convite ao convite»

**O que é.** **Booklet A5, 4 páginas** — dossiê institucional para convidar espaços (museus, bibliotecas, escolas, universidades, autarquias, associações) a **acolher a exposição itinerante** «Entre Ruínas e Memórias». Distribuição inicial em **PDF**. Grafia pré-AO90 «Projecto».

**O que foi feito.** **FASE 1 — previews** das 4 páginas (PNG): **P1** capa · **P2** Projecto/Museu/Exposição · **P3** a exposição no espaço (diagramas de implantação vetoriais: linear/ziguezague/núcleos, 12 painéis 841:1800) · **P4** convite + contactos + QR (`projectomilreu.pt`) + **barra canónica de parcerias**. Fotografias reais autorizadas; **sem IA**; dados canónicos travados.

**Como foi feito.** Gerador `scratchpad/item7_build/build.py` (PIL, 150 dpi, 2 famílias Fraunces+Spectral). **Atualização 2026-10-02:** P4 passou a usar a **barra canónica** (5 unidades, cabeçalho bilingue, alinhada à esquerda, gap 0,6×altura) em vez da fila não canónica anterior.

**Estado da última versão. HUMAN DESIGN PASS / FINAL ART DELIVERED.** **Atualização 2026-10-03 (patch MSF 2026, PR #79/#83):** enquadramento 2026 inserido **só na P4** (sem reabrir a arquitectura); **logos em safe-area real** (não encostam ao corte), coerente em **DIGITAL/PRINT/LIVRETO_A4** (verificado); gerador versionado em `final/editaveis/dossie_generator.py`. **Atualização 2026-10-06 (PR #106/#110):** P3/P4 reescritas para o **sistema de expositores AAMLF** (7 estruturas / 14 faces; diagramas 2+2+3 e ziguezague; montagem autónoma = esquema conceptual em desenvolvimento) + bloco **PARCERIA E ACOMPANHAMENTO** (AAMLF/Meira Pinto/morada); previews sincronizados com os PDFs. **Atualização 2026-10-07 (PR #113):** o gerador passou a emitir **SVG vetorial editável** (texto vivo, 4×`07_P1–P4`) além do PNG — **PNG byte-idêntico** ao preview committado (correr com `ITEM7_DPI=300`); PDFs DIGITAL/PRINT/LIVRETO_A4 regenerados (conteúdo idêntico). Aguarda **gates de produção** (CMYK/fontes prepress; teste físico QR). Direcção aprovada e **congelada** (arquitectura, imagens, hierarquia, copy, diagramas, parceiros). Arte-final em `docs/dissemination/dossie-convite/final/`:
- `…_DIGITAL.pdf` — RGB, 4×A5 (148×210), sem sangria/marcas, **6 hyperlinks** (site, 2 e-mails `mailto:`, telefone `tel:`, site sob QR) + QR funcional;
- `…_PRINT.pdf` — **CMYK · PDF/X-3:2002**, 4×A5 + 3 mm sangria + marcas + TrimBox/BleedBox + OutputIntent (perfil «Generic CMYK» padrão — **confirmar com a gráfica**); texto raster a 300 dpi (gerador raster-nativo, sem SVG);
- `…_LIVRETO_A4.pdf` — imposição 1 folha A4 landscape (duplex, dobra ao meio), versão **adicional**;
- `editaveis/` (fonte `dossie_generator.py` com texto vivo/diagramas vetoriais; imagens; QR svg+png), `_PRANCHA_FINAL.png`, `QA_REPORT.md`.

Narrativa de imagens: Lugar (MM202608) → Comunidade (MM202602 + MM202604 recortada + MM202613) → Exposição (diagramas) → Convite (MM202601); sem repetições. **Portas de legibilidade PASS** (A5 100%, logos P4, alinhamentos, PPI ≥275, QR matriz, hyperlinks). **DONE só após revisão humana.** **HUMAN PRODUCTION GATE:** prova física do QR; prova do livreto dobrado; cor/prepress final da gráfica; **forma de exibição dos créditos das fotografias** (`creditRequired`) a decidir. Tabela de contexto das imagens em `v1/RELATORIO_FASE1.md`. Geradores/finalização em `scratchpad/item7_build` + `item7_finalize.py` (não versionados).

---

## Item 8 — Cartaz local «Entre Ruínas e Memórias»

**O que é.** **Master de cartaz editável por local** para a exposição itinerante — **A3 vertical** (principal) + **A4 vertical** (derivado). Sistema estável: trocar local/datas/horário/morada/logótipo do anfitrião/imagem **não destrói a composição**. Identidade fixa (Entre Ruínas e Memórias · exposição itinerante do Projecto Comunitário de Milreu · projectomilreu.pt). Campos locais = **texto vivo**.

**O que foi feito. HUMAN DESIGN PASS — arte-final a CONCLUIR (Fase 2).** *(Decisão 2026-10-03: não fechar como final ainda; a arte-final preliminar abaixo foi produzida mas **não é committada**; concluir Fase 2 / QA técnico / exports e apresentar para HUMAN GATE antes do commit final.)* Arquitectura em 4 zonas (imagem+identidade · informação local com forte hierarquia · CTA+QR · assinaturas com **parceiros estruturais separados do acolhimento local**). Robustez validada (nome curto/longo, horário 2 linhas, morada extensa; A4 deriva do A3). IMAGE CONTEXT FIRST: default **MM202601** (Festa da Pinha, autorizado, crédito obrigatório exibido), **substituível**. Guarda de **export final** (bloqueia placeholders/dados fictícios). Entregáveis em `docs/dissemination/cartaz-local/final/`: A3/A4 **print-ready** (RGB, 3 mm sangria + marcas + Trim/BleedBox), PNG previews, `editaveis/` (gerador com texto vivo + `FIELDS_template.json` + README + QR svg/png + imagem principal + nota de logos), `QA_REPORT.md`.

**Como foi feito.** Gerador `scratchpad/item8_build/build.py` (PIL, Design System; auto-fit de nome/datas; escala `sf` para rodapé legível no A4) + `item8_finalize.py` (print-ready + previews + QR + editáveis). Pacote de brief `ITEM08_CARTAZ_LOCAL_v1` verificado (PROJECT GATE PASS; 11/11 checksums). **Sem CMYK/PDF-X** por decisão do brief (perfil da gráfica só quando especificado). FASE 1 (previews em `cartaz-local/v1/`) → refinamento humano → arte-final.

**Estado da última versão. TEMPLATE READY / STAND BY — master versionado (PR #80).** *(Histórico/superseded: a descrição anterior «arte-final preliminar não committada» já não se aplica.)* O **master/template** está versionado em `docs/dissemination/cartaz-local/` (gerador `master/cartaz_local_generator.py` com **slot «MUSEUS SEM FRONTEIRAS · INICIATIVAS 2026»** + guarda `final=True`; previews de template A3/A4 com dados fictícios declarados; README + QA). **Não** se geram cartazes de evento sem local/data concretos. Gates de produção (quando houver evento): legibilidade A4 100 %; QR validado em impressão; sem placeholders em export específico; crédito/direitos da foto; perfil/prepress da gráfica.

---

## Item 9 — Kit Digital + Press Kit «Entre Ruínas e Memórias»

**O que é.** **Pacote organizado** (não um documento) para **espaços anfitriões, imprensa e parceiros** divulgarem a exposição itinerante sem reinventar identidade, copy, créditos, logótipos ou fotografias. Estrutura de 10 pastas (README/Quick Start · textos 50/100/250 · press · imagens+direitos · logos · social · web · cartaz(ref. Item 8) · QR · manifest).

**O que foi feito. HUMAN CONTENT/DESIGN PASS / RIGHTS GATE PENDING (2026-10-03).** FASE 1: estrutura + README/Quick Start + drafts (copy canónica, coerente c/ Itens 5/7) + **nota de imprensa editável** (campos `[ ]`) + **Fact Sheet 1 p.** + **social institucional/local** (local derivado do Item 8, c/ slot do anfitrião) + **web hero** + proposta web/social + `LEGENDAS_E_CREDITOS.csv` + `USO_E_DIREITOS.md` + `REGRAS_DE_USO.md` (logos) + QR + manifest/inventory/QA. PROJECT GATE PASS (sem checksums no pacote — registado). Sem claims inventados.

**RIGHTS GATE (refinado).** Redistribuição **não é estado único** → **4 estados** por imagem: `project_official_publication` (**YES**, confirmado 2026-07-23), `press_editorial_use`, `host_partner_republication`, `generic_third_party_redistribution` (**PENDING**, condições da fonte aplicáveis — ex.: Torre do Tombo). **Nenhuma foto** entra em pastas distribuíveis (WEB/PRESS/social) sem `YES` no estado respectivo; previews marcados `HUMAN GATE · NOT FOR DISTRIBUTION`.

**Estado da última versão.** `docs/dissemination/kit-digital-press/v1/`. **Patch Identidade/Marca (2026-10-03):** área `05_LOGOS/PROJECTO/` com logótipo oficial (PNG transparente; SVG/PDF **pendentes**), `REGRAS_DE_USO_DA_MARCA.md` e link ao Design System marcado `PUBLIC_DS_PAGE_PENDING_ITEM2` (versão pública fica para o Item 2). **Pode avançar** preparação técnica (textos/templates/manifests/editáveis/estrutura do ZIP), mas **não fechar o pacote público com fotos pendentes**. HUMAN GATE: confirmar redistribuição por imagem/fonte; aprovar textos/estrutura; prova visual. **Atualização 2026-10-03 (patch MSF 2026, PR #76/#81 — supersede «integração posterior»):** **integração pública no site CONCLUÍDA** (Item 2 — `#/imprensa` + `#/identidade`), resolvendo `PUBLIC_DS_PAGE_PENDING_ITEM2`; bloco «Enquadramento 2026» em README/Quick Start/nota/Fact Sheet + `ENQUADRAMENTO_2026.txt`; manifest/inventory/QA/regras de marca atualizados; **nenhuma foto ganhou direitos** (project=YES; press/host/generic=PENDING). **Rights gates ainda pendentes:** `press_editorial_use`, `host_partner_republication`, `generic_third_party_redistribution` por imagem/fonte → **ZIP público com fotos continua bloqueado**. Geradores: fase de source pack abaixo.

---

## Item 2 (escopo adicional) — Media/Press + Identidade visual no portal

**O que é.** Duas páginas públicas e interligadas no portal (`#/imprensa` e `#/identidade`), consumindo conteúdo **aprovado do Item 9** (textos, logótipo, matriz de direitos) e o **Design System canónico** (tokens v0.2). O Item 9 **não é reaberto**; os seus rights gates permanecem a fonte de verdade.

**O que foi feito (2026-10-03). FASE A→D concluídas; aguarda HUMAN GATE antes de merge.** Páginas orientadas a dados (`public/data/media-assets.json` + `brand-assets.json`), não hardcoded. Media/Press: hero (kit ZIP + «Ver identidade») · Sobre (50/250) · Documentos (downloads de texto + Fact Sheet/Dossiê **gated** por conterem foto) · Fotografias e Anfitriões em **estado vazio elegante** (`press_editorial_use`/`host_partner_republication` PENDING) · Logótipos (link) · Contactos. Identidade: Logótipo (PNG; SVG/PDF «em preparação») · Regras · Cores HEX/RGB (**CMYK não publicado**, não canónico) · Tipografia (Fraunces/Spectral/Archivo, **sem ficheiros de fonte**) · Exemplos ✔/✘ · Downloads. Acessos no **footer** e na **página do projecto**; cross-links em ambos os sentidos. Fora da nav principal.

**Direitos.** `downloadEnabled = true` **apenas** quando o uso da página é `yes` → 3 downloads de texto + logótipo PNG. Nenhum activo `pending`/`no` gera botão. Previews `NOT FOR DISTRIBUTION` **não** são copiados para `public/`. Resolve o `PUBLIC_DS_PAGE_PENDING_ITEM2` do Item 9.

**QA (FASE D).** Mobile 375×812 sem overflow nas duas páginas; a11y (headings semânticos, alt real, estados não só por cor, rótulos explícitos); SEO (title/description próprios; rotas classificadas no inventário 09f); **641/641 testes** + `npm run validate` **exit 0**. Correcção incidental: `channel-records.json` 11 `printSource` `.jpg`→`.png` (bug pré-existente do PR #68). Relatórios: `docs/website/ITEM02_MEDIA_PRESS_DS_AUDIT_FASEA.md` + `…_QA_FASED.md`.

**Estado da última versão. ✅ MERGED (PR #71/#73).** *(Histórico/superseded: a nota anterior «HUMAN GATE antes de merge» refere-se à fase pré-merge.)* Media/Press (`#/imprensa`) e Identidade (`#/identidade`) **estão em `main` e live** após deploy; bloco de enquadramento 2026 em `/sobre` + Media/Press (PR #73). Pendentes externos ao código (não bloqueiam): SVG/PDF vectorial do logótipo; CMYK canónico; direitos de fotografias para imprensa/anfitrião; uso institucional dos logos de parceiros; Enforce HTTPS; tradução real EN/ES/FR.

---

## Pendências transversais (decisão humana)

1. **Prepress (transversal)** — conversão **CMYK** com perfil ICC **da gráfica** e **incorporação de fontes** para todos os PDFs de impressão (hoje saem em RGB ou CMYK genérico). Aplica-se a Itens 3, 4, 5, 6, 7 **e 12**. *(Inalterado nesta reconciliação.)*
2. **Teste físico do QR** — Item 6 (convite) e demais peças com QR: validar leitura em impressão real antes de produção.
3. **Item 9 — RIGHTS das fotografias (parcialmente resolvido 2026-10-05)** — fotos históricas selecionadas (Festa da Pinha/Torre do Tombo, homem de bicicleta, imagens das descobertas): `project_official_publication=YES` e `press_editorial_use=YES` **com crédito**; fotografia das meninas = uso do Projecto autorizado, **não** reutilização genérica; `generic_third_party_redistribution` = **NO** salvo licença expressa da fonte; `host_partner_republication` ainda restrito/condicional. Ver `docs/dissemination/RIGHTS_DECISIONS_2026-10-05.md`. **ZIP público** condicionado às condições por asset.
4. **Identidade da marca (pendentes)** — **SVG/PDF vectorial** do logótipo (`PENDING`); **CMYK** canónico; **ficheiros de fonte** (OFL, licença/produção por decisão humana) — não distribuídos.
5. **Direitos dos logótipos de parceria (RESOLVIDO 2026-10-05)** — **AUTORIZADOS** para uso institucional pelo Projecto e nos seus materiais; **NÃO** autoriza redistribuição autónoma dos ficheiros por terceiros. `PROVENIENCIA.txt` atualizado. Mantêm-se crédito/termos próprios por entidade.
6. **Website** — marcar **«Enforce HTTPS»**; **tradução real** EN/ES/FR do conteúdo (hoje fallback visível); lançamento público (editorial) continua com gate humano.
7. **Item 3 — Orçamento** — documento na **VERSÃO FINAL** (consulta de mercado); falta apenas a **adjudicação/compra** (decisão humana), que não está registada. CMYK gráfica, se for impresso.
8. **Item 1 — PRODUCTION LOCKED / IN PRINT (2026-10-05)** — canónico **841×1800**; **841×2000 → SUPERSEDED/NÃO USAR**; **edição 2026 FECHADA**, **ficheiros já enviados à gráfica** (nenhuma alteração editorial/gráfica/técnica); **prepress deixa de ser gate ativo** desta edição; **T2 `DEFERRED TO FUTURE EDITION`**. Próxima fase = **RECEPÇÃO / QA FÍSICO** (modelo em `docs/exhibition/ITEM01_PRODUCTION_RECEIPT_2026.md`). Ver `docs/exhibition/decisions/MILREU_FORMAT_RECONCILIATION_2026-10-05.md`.
9. **E-mail do formulário «Quero expor»** — requer secrets + deploy da Edge Function no Supabase.
10. **Reprodutibilidade (RECONCILIADO 2026-10-05)** — a dependência de `scratchpad` para os Itens **2–9** foi **superada pelos PRs #85 (source pack de editoração) e #91 (A2)**; o **Item 12** (PR #97) também reproduz do repo (corpo `poster_body.png` + logos versionados). Dependências reais que **restam**: (a) referência **morta** a `../item5_build/` no passo opcional `collect_editaveis` do `dossie_finalize.py` (imagens já versionadas em `editaveis/imagens/` — cosmético, não bloqueia); (b) **ficheiros de fonte** (Fraunces/Spectral/Archivo) e perfil ICC permanecem do operador, não versionados (ver `FONTS_MANIFEST.md`/`BUILD_ENVIRONMENT.md`).
11. **Direitos/licenças (decisões 2026-10-05)** — ver `docs/dissemination/RIGHTS_DECISIONS_2026-10-05.md`. Pendências que daí resultam: (a) **licença CC canónica** do conteúdo original do Projecto a **formalizar** (gate de Ciência Aberta, **não** alterado aqui) e a **indicar online**; (b) **política pública de contacto** para pedidos de crédito/correção/remoção a **implementar no site** (Item 2).

> **Resolvidas no patch MSF 2026 (2026-10-03):** re-commit da disseminação atualizada (poster/flyer/marcador/convite/dossiê); Dossiê Fase 2 (FINAL ART DELIVERED); Item 2 Media/Press + Identidade integrados; Item 8 master/template versionado; enquadramento 2026 em todos os itens 2–9.

## Ficheiros-chave (mapa rápido)
- Exposição: `docs/exhibition/PRINT_841x1800_bleed20/`, `docs/exhibition/STATUS.md`, `docs/exhibition/decisions/`
- Site: raiz do repo (`src/`, `supabase/functions/`), `.github/workflows/07d-pages.yml`
- Orçamento: `docs/procurement/orcamento-impressora-3d/` (README, `…vFinal…pdf`, `CHECKPOINT_FACTUAL_2026-10-01.md`)
- Poster: `docs/dissemination/poster-congresso/print-A0/` (impressão) · `…/proof/` (arte-fonte, não versionada) · `…/master/` **(rejeitado)**
- Materiais: `docs/dissemination/materiais-museu/print/` (impressão) · `…/v6.4/` (arte-fonte, não versionada)
- Convite inquérito (Item 6): `docs/dissemination/convite-inquerito/final/` (`svg/` + `print/` + `digital/` + `QA_REPORT.md`; arte-final MERGED · barra canónica atualizada 2026-10-02 na árvore de trabalho) · iterações em `…/v1–v6/` · geradores `scratchpad/item6_build/`
- Dossiê (Item 7): `docs/dissemination/dossie-convite/final/` (PDFs DIGITAL/PRINT/LIVRETO_A4 + `editaveis/dossie_generator.py` com SVG vetorial + `07_P1–P4.svg`) · `v1/previews/` (P1–P4, PNG)
- Folha de Sala (Item 10): `docs/dissemination/folha-sala/` (DIGITAL + PRINT + SVG editável + previews + `QA_REPORT` + `MANIFEST`; gerador `source/generators/folha_sala_build.py` + `folha_sala_finalize.py`)
- Manual do Expositor (Item 11): `docs/dissemination/manual-expositor/` (PDF de prova + `source/generators/manual_build.py` + `manual_finalize.py` + `REFERENCIAS_TECNICAS.md` + `ITEM11_PROPOSTA_INQUERITO_ANFITRIAO.md` + `PENDING_PHYSICAL_VALIDATION.md` + `QA_REPORT_v2/v3`)
- Poster 2 (Item 12): `docs/dissemination/poster-congresso2/` (corpo legado `poster_body.png` + `poster_congresso2_C.svg` + `ITEM12_TYPOGRAPHY_NORMALIZATION_2026-10-06.md`)
- **Logótipos canónicos de parceria:** `public/media/exhibition/updated/logos/` (ver «Nota — conjunto canónico de parcerias»)

---

# Registo incremental por item (append-only)

> **REGRA DE MAPEAMENTO INCREMENTAL (decisão do responsável, 2026-10-12).** Cada novidade, decisão, acréscimo ou remoção num item é registada **no próprio momento**, como entrada nova, em **dois sítios**: (1) §11 «Registo incremental» do `handoff/HANDOFF_ITEM_XX_*.md` desse item; (2) secção «Registo incremental por item» no fim de `ESTADO_ITENS_1-5_2026-10-01.md`. **Append-only:** não reescrever nem apagar entradas antigas; uma correcção é uma entrada nova (`ALTERADO`/`REMOVIDO`). Formato `AAAA-MM-DD · TIPO · descrição · fonte`, TIPO ∈ NOVO · DECISÃO · ALTERADO · REMOVIDO · PENDENTE · RESOLVIDO. O estado-resumo (§2 / tabelas) é actualizado em paralelo.

## Item 1 — Painéis
- 2026-10-12 · NOVO · 1.ª apresentação pública dos painéis a 10-10-2026 (Museu do Traje, São Brás de Alportel; ~50 participantes de museus do Algarve); painéis recebidos e em uso (fotos `evento1010-*`). · responsável + fotos
- 2026-10-12 · PENDENTE · Registo formal de RECEPÇÃO/QA físico; n.º de painéis expostos a 10-10.
- 2026-10-12 · NOVO · Estado real de impressão: a Gráfica Ossonoba **imprimiu só Q01–Q06**; **Q07–Q12 ainda por imprimir** ⇒ há tempo para substituir o Q12. (Corrige «IN PRINT 12/12»; a entrada de uso a 10-10 refere-se aos painéis já impressos.) · responsável
- 2026-10-12 · NOVO · Ficheiros finais enviados à gráfica localizados no Drive «3- Panels» (`https://drive.google.com/drive/folders/1zY9Rgqe0HtYT_6_AcB8Yv2x9cJ7Gj8_4`): 12 PDFs `NN - MILREU_QNN_841x1800_bleed20_CMYK.pdf`. Q12 sha256 `046db67d…e48779c`; cópia local em `docs/exhibition/q12-reabertura/_private/original/` (gitignored). · Drive + verificação local
- 2026-10-12 · NOVO · **Especificação da gráfica (medida nos PDFs):** página 881×1840 mm = 841×1800 corte + **20 mm sangria**; TrimBox/BleedBox definidos; 1 raster **CMYK JPEG 3160×6600 px (~91 ppi)**, `Decode [1 0…]`, sem OutputIntent/ICC. · `q12_ficha_tecnica_build.py`
- 2026-10-12 · NOVO · **Defeito no Q12 enviado:** a banda «AGRADECIMENTOS · WITH THANKS» repete duas vezes a tradução EN da citação de Leandro C Dias (a linha «PT» está em inglês); não contém agradecimentos. · inspecção do PDF do Drive
- 2026-10-12 · DECISÃO · Reabertura do **Q12** (só o Q12): acrescentar ficha técnica no fim — «Curadoria: Grupo de voluntários do Projecto Comunitário de Milreu» + «Investigação, design e produção: Fernando Rodrigues de Jácomo» + AAMLF/Meira Pinto **sem ficar abaixo** do responsável. · responsável
- 2026-10-12 · DECISÃO · Acrescentar **menção real à CCDR** no último painel. · responsável
- 2026-10-12 · NOVO · **Prova Q12 v2** (PROVA, marca de água, HUMAN GATE): banda «Agradecimentos» (defeituosa) substituída por **FICHA TÉCNICA · CREDITS** em 3 colunas de peso igual — (1) COORDENAÇÃO INSTITUCIONAL / Institutional coordination · **Meira Pinto** · Associação dos Amigos do Museu do Lyceu de Faro; (2) CURADORIA / Curated by · **Grupo de voluntários** · do Projecto Comunitário de Milreu; (3) INVESTIGAÇÃO, DESIGN E PRODUÇÃO / Research, design and production · **Fernando Rodrigues de Jácomo** — + linha **«Apoiado pela CCDR Algarve, I.P. · Supported by CCDR Algarve, I.P.»** (fórmula do art. 16.º). Trabalho em CMYK sobre o raster original; hash-gate PASS; **0 px alterados fora da banda**; caixas/resolução/Decode preservados; render independente (PyMuPDF) com cores idênticas ao original. Gerador `docs/exhibition/q12-reabertura/source/generators/q12_ficha_tecnica_build.py`; provas em `docs/exhibition/q12-reabertura/_private/proof/` (contêm fotos de terceiros → gitignored). · esta sessão
- 2026-10-12 · PENDENTE · Aprovação humana da prova v2 → gerar versão `--final` (sem marca de água) → substituir o Q12 no Drive/avisar gráfica (acção do responsável). Confirmar: papel «Coordenação institucional» e forma «Meira Pinto» (cargo/nome completo não impressos); remoção do título «Agradecimentos» (o conteúdo era defeituoso; os nomes autorizados já aparecem em «Vozes da comunidade»).

- 2026-10-12 · RESOLVIDO · 6 painéis expostos a 10-10, nas estruturas da AAMLF. · responsável
- 2026-10-12 · NOVO · Art. 16.º: logótipo CCDR na barra dos painéis; menção textual a entrar na ficha técnica do Q12.
- 2026-10-12 · DECISÃO · Prova v2 aprovada na estrutura («Gosto»), com uma alteração: **o nome do responsável vem primeiro**. · responsável
- 2026-10-12 · ALTERADO · **Prova Q12 v3**: ordem das colunas → (1) Investigação, design e produção · Fernando Rodrigues de Jácomo; (2) Coordenação institucional · Meira Pinto · AAMLF; (3) Curadoria · Grupo de voluntários do Projecto Comunitário de Milreu. Mantém 3 colunas de peso igual (Meira Pinto ao lado, nunca abaixo) e a linha CCDR. Hash-gate PASS; 0 px fora da banda. v2 substituída. · `q12_ficha_tecnica_build.py`
- 2026-10-12 · PENDENTE · Confirmar v3 → gerar `--final` → substituir Q12 no Drive/avisar Gráfica Ossonoba (responsável). Mantêm-se em aberto: título «Agradecimentos» removido; cargo de Meira Pinto; menção CCDR em Q01–Q06 já impressos.
- 2026-10-12 · NOVO · Material dos painéis confirmado pelo responsável (via Item 7): **PVC expandido, impressão em vinil laminado**. Espessura continua por confirmar (registo de produção `ITEM01_PRODUCTION_RECEIPT_2026.md` mantém o campo em aberto). · responsável · handoff 7 §11
- 2026-10-12 · DECISÃO · **Prova Q12 v3 APROVADA** («aprovado — gerar versão final»). Aprovação inclui, tal como na prova: remoção do título «Agradecimentos» (substituído pela ficha técnica) e «Meira Pinto» sem cargo. · responsável
- 2026-10-12 · NOVO · **Q12 FINAL gerado** (sem marca de água): `docs/exhibition/q12-reabertura/_private/final/12 - MILREU_Q12_841x1800_bleed20_CMYK.pdf` (mesmo nome do original do Drive) · sha256 `48601014b9297d09b7ade1c00c3ca2cbe8c696bd99edbac3fd379f81c4722c12` (sidecar `.sha256`). Verificado: 881×1840 mm (841×1800 + 20 mm sangria), TrimBox/BleedBox iguais ao original, raster CMYK JPEG 3160×6600, `Decode [1 0…]`, 0 px alterados fora da banda, render independente OK. Original preservado em `_private/original/`. Ficheiros em `_private/` (gitignored; contém fotos de terceiros). · `q12_ficha_tecnica_build.py --final`
- 2026-10-12 · PENDENTE · **Acção do responsável:** substituir o Q12 no Drive «3- Panels» e avisar a Gráfica Ossonoba antes de imprimir Q07–Q12. Por decidir: menção textual CCDR em Q01–Q06 já impressos (hoje só logótipo). Arquivo da arte-final no Git = pendência geral do Item 1.
- 2026-10-12 · DECISÃO · **Créditos canónicos das iniciativas 2026** (ordem fixa, pesos iguais): (1) Investigação, design e produção — Fernando Rodrigues de Jácomo; (2) Coordenação institucional — Meira Pinto (AAMLF, sem cargo); (3) Curadoria — Grupo de voluntários do Projecto Comunitário de Milreu; + «Apoiado pela CCDR Algarve, I.P.» quando houver ficha técnica. Registado em `docs/governance/IDENTITY_2026_MUSEUS_SEM_FRONTEIRAS.md` §7. · responsável
- 2026-10-12 · NOVO · Commit/PR do Item 1 (Q12: gerador + README; créditos canónicos; handoff/índice). Arte-final e original ficam em `_private/` (fotos de terceiros, fora do Git). · esta sessão
- 2026-10-12 · NOVO · **Duas falhas no Q01 já impresso** (não reimprimível): (1) **mapa com erro**; (2) **falta o logótipo da Junta de Freguesia de Estoi**. Correcção por **adesivos**. · responsável
- 2026-10-12 · NOVO · Mapa corrigido recebido: `Mapa de Milreu e Ria Formosa.png` (1137×1383 px, RGB; sha256 `b3742ddc…`), **sem** «Serra do Caldeirão» e «Barrocal algarvio»; mantém MILREU, Estoi, Faro, São Brás de Alportel, Santa Bárbara de Nexe, Loulé, Olhão, Ria Formosa, Oceano Atlântico, EN2, ≈9 km, norte, escala (verificado). Autoria/proveniência do mapa por registar. · ~/Downloads
- 2026-10-12 · NOVO · **Medidas do mapa no Q01** (PDF do Drive): moldura 382,2×445,2 mm; canto sup-esq a 404,3 mm da esquerda e 1109,4 mm do topo do corte; filete ~1,1 mm CMYK (74,75,97,2)/255. Painéis convertidos com sRGB→«Generic CMYK Profile» (papel = C2 M4 Y7 K0). · `q1_mapa_adesivo_build.py`
- 2026-10-12 · NOVO · **Adesivo do mapa (arte para impressão, por aprovar):** corte **386,2×449,2 mm** (folga 2 mm/lado sobre a moldura antiga) + sangria 3 mm = 392,2×455,2 mm; filete do painel na orla; mapa escalado sem distorção (corte de 57 px no relevo superior e 10 px abaixo da escala); 150 ppi de saída, **~74 ppi efectivos da fonte** (limite). PDF CMYK + TIFF CMYK + PNG em `docs/exhibition/adesivos-correctivos/print/`; montagem em `_private/proof/`. · esta sessão
- 2026-10-12 · NOVO · **Brasão de Estoi:** `brasao.gif` (419×446, com transparência) e `Logo_Estoi.jpeg` (fundo branco). Fila de logótipos do Q01 medida (Q12 tem a mesma fila). **Recomendado: posição A**, entre o logótipo Milreu (fim do trio indivisível) e a UAlg, a 30 mm de altura (≈28×30 mm): esq. a 646,9 mm do corte esq., topo a 1657,0 mm do corte topo (≈15,9 mm livres de cada lado; topo/base alinhados com o logótipo da UAlg). Alternativa B (entre CCDR e AAMLF) também mostrada. · `_private/proof/Q01_brasao_Estoi_OPCOES_A_B.png`
- 2026-10-12 · PENDENTE · Aprovação da posição do brasão + produção do adesivo do brasão; autorização de uso do brasão pela Junta (registar em PROVENIENCIA); integrar o brasão directamente no **Q12** (ainda não impresso) em vez de adesivo; confirmar se outros painéis têm fila de logótipos; autoria do mapa e eventual ficheiro de maior resolução; material do adesivo (vinil mate) com a gráfica.
- 2026-10-12 · NOVO · Confirmado: adesivo do mapa = corte **386,2×449,2 mm** (PDF TrimBox 386,23×449,24; página com sangria 392,23×455,24 mm). · verificação PyMuPDF
- 2026-10-12 · DECISÃO (proposta, aceite em princípio pelo responsável) · Em vez do brasão sozinho, **substituir a faixa de logótipos inteira** por adesivo de largura total (841 mm): bordo superior sobre o fio (1619,3 mm do topo do corte), bordo inferior a ~1703,5 mm (logótipos acabam a 1690,1; «Impressão dos painéis» começa a 1717,2) ⇒ ≈ **841×84 mm** + 3 mm de sangria em cima e em baixo. Q12 (por imprimir) recebe a mesma faixa no ficheiro. · esta sessão
- 2026-10-12 · NOVO · **Skill canónica** `.claude/skills/build-logo-band/SKILL.md` (v0.1.0): conjunto/ordem, trio indivisível, estrutura do bloco, modos A (distribuída) / B (compacta 0,6×H), alturas ópticas medidas no Q01, CMYK, faixa de substituição, art. 16.º, QA. Junta de Freguesia de Estoi = **posição 4 PROPOSTA, por confirmar** + autorização por registar. · esta sessão
- 2026-10-12 · PENDENTE · Confirmar posição da Junta na ordem canónica + autorização de uso (→ `PROVENIENCIA.txt` e asset `logo-junta-freguesia-estoi.png`) antes de gerar a faixa nova.
- 2026-10-12 · DECISÃO · Junta de Freguesia de Estoi na **posição 4** (Projecto · CCDR · AAMLF · **Junta** · trio Milreu · UAlg) — aprovada. **Intervalos iguais entre todos os logótipos** (o trio destoava dos restantes). A faixa é um **adesivo à parte, colado por cima** da faixa impressa. · responsável
- 2026-10-12 · NOVO · **Adesivo da faixa de logótipos (prova):** corte **841,0×87,5 mm** (+3 mm sangria = 847,0×93,5 mm, 300 ppi CMYK); bordo superior a 1617,6 mm do topo do painel (2 mm acima do fio, que é reimpresso); lados = bordos do painel; cobre fio + cabeçalho + fila; termina a meio entre fila e «Impressão dos painéis». Intervalo único **25,6 mm** = intervalo interno médio do trio; fila de margem a margem (55 mm), escala ×1,139 das alturas aprovadas. Serve **Q01 e Q12** (faixa nas mesmas cotas, verificado). Gerador `faixa_logos_adesivo_build.py`; ficheiros em `docs/exhibition/adesivos-correctivos/print/`; montagens em `_private/proof/`. · esta sessão
- 2026-10-12 · PENDENTE · ⚠️ **Trio Milreu policromático** só existe a 613×90 px → **~55 ppi** no adesivo (no painel impresso já estava a ~63 ppi). Pedir ficheiro oficial vectorial/alta resolução (República Portuguesa + Património Cultural + Milreu). Autorização de uso do brasão da Junta por registar em `PROVENIENCIA.txt`.
- 2026-10-12 · NOVO · Mapa: confirmado que o adesivo **386,2×449,2 mm** é o tamanho certo para colar por cima da moldura impressa de 382,2×445,2 mm (2 mm de cobertura em cada lado). · esta sessão
- 2026-10-12 · DECISÃO · **Faixa de logos APROVADA** (adesivo 841×87,5 mm, Q01 e Q12). · responsável
- 2026-10-12 · DECISÃO · **«Faixa de Logos» canónica para todo o projecto**: `docs/governance/FAIXA_DE_LOGOS_CANONICA.md` (CANONICAL — HUMAN APPROVED) + regra `.claude/rules/logo-band-canonical.md` + skill `build-logo-band` v0.2.0. Ordem: Projecto · CCDR · AAMLF · **Junta de Freguesia de Estoi** · trio Milreu · UAlg; intervalo único = intervalo interno do trio. Materiais existentes actualizam-se na próxima revisão de cada item. · responsável
- 2026-10-12 · NOVO · Asset canónico `public/media/exhibition/updated/logos/logo-junta-freguesia-estoi.png` (de `brasao.gif`, píxeis idênticos; sha256 `28edeb3a…`); `PROVENIENCIA.txt` actualizado (posição 4; trio passa a 5, UAlg a 6). Gerador da faixa passa a usar o asset canónico (saída byte-idêntica à aprovada). · esta sessão
- 2026-10-12 · PENDENTE · Documento de autorização da Junta; trio Milreu em alta resolução; autoria do mapa (ficheiros de impressão do mapa fora do Git até lá).

> Outros itens: entradas mantidas localmente até revisão própria (conteúdo de segurança/privado não publicado).


---

## Manutenção da faixa de logótipos + entregáveis para gráfica — 2026-10-12

**Faixa canónica (6 logótipos, Junta de Freguesia de Estoi na posição 4)** aplicada/verificada nos materiais; espaçamento canónico 0,6 × altura.

- **Item 14 — Banner institucional (v0.6b):** rodapé reconstruído como **faixa canónica única** (sem destaque isolado da CCDR; logo do Projecto na faixa, redundância aceite), **espaçamento 0,6 × altura**, imagem central com zoom (sem margens brancas). Alterações **persistidas** no gerador; finais em `proof/` + `print/`. **APROVADO.**
- **Item 15 — Adesivo do logótipo (NOVO):** redondo Ø50 mm, sangria 3 mm, logótipo preservado. **APROVADO.** Ver `docs/dissemination/adesivo-logo/` e `handoff/HANDOFF_ITEM_15_adesivo.md`.
- **Entregáveis para gráfica** reunidos no cofre externo `Milreudocs/Temporary` (RGB c/ sangria + CMYK «Generic» de referência + SVG auto-contidos; a **gráfica faz a conversão CMYK**). Itens 1,2,4,5,6,7,8,9,10,11,12,14,15.
- **Pendente:** Item 4 (poster) com a faixa Estoi existe **apenas no cofre** — falta aplicá-la no repo pela janela do Item 4 (o `origin/main` do poster ainda não tem a Junta). SVG auto-contido de poster/flyer/marcador depende de exportar os assets recortados.

## Item 8 — Cartaz local (registo incremental)
- 2026-10-13 · ALTERADO · **Cartaz Estoi — nova data:** abertura e inauguração **sexta-feira 30-10-2026, 21h00** (exposição 30-10 → 06-11); pasta `eventos/2026-10-30_estoi/`. · responsável
- 2026-10-13 · ALTERADO · Cartaz Estoi com **Faixa de Logos canónica** (Junta na posição 4, intervalo único, menção art. 16.º) e anfitrião = `logo-junta-freguesia-estoi.png`; `Logo_Estoi.jpeg` retirado. PDFs A3/A4 regenerados; aguarda HUMAN GATE. · esta sessão
- 2026-10-13 · NOVO · Cartaz Estoi: **ficheiro final** PDF/X-3 CMYK genérico (A3/A4), **versão online** 1080×1350 + 1080×1920 e **versão animada** MP4 (14 s, 4:5 e 9:16). FINAL ART; pendente teste físico do QR e ICC da gráfica. · responsável

## Item 2 — Website (registo incremental)
- 2026-10-13 · NOVO · Agenda pública: primeira paragem real (Junta de Freguesia de Estoi, 30-10 → 06-11-2026; inauguração 30-10 21h00). · responsável
- 2026-10-13 · NOVO · **Produção:** agenda pública com a paragem de Estoi publicada em https://projectomilreu.pt/#/exposicoes — deploy `07d-pages` run 38400451323 (success, build 2026-10-13T12:52Z); verificado ao vivo (período 30-10 → 06-11-2026, morada, horário, inauguração 30-10 às 21:00 hora de Lisboa). Home e página da iniciativa só têm ligação «Acompanhar a agenda» (sem destaque próprio). Cache do Pages: max-age 600 s. · esta sessão
- 2026-10-13 · ALTERADO · Cartaz Estoi — **vídeo animado v2**: sem QR; 4 fotografias do acervo (MM202601/08/03/13) com crédito por cena, texto animado e cartão final «projectomilreu.pt» + Faixa de Logos. · responsável
- 2026-10-13 · PENDENTE · Vídeo animado v2 (e restantes peças do cartaz Estoi) **enviados para validação externa — STAND BY** até retorno. · responsável
- 2026-10-14 · DECISÃO · **3 tipos canónicos de divulgação por paragem**: cartaz geral (impressão, único com QR) · animação (sem QR) · post de rede social (informativo, sem QR; 1080×1350/1080×1080/1080×1920). Dados por paragem só em `eventos/<id>/evento.json`; geradores em `docs/dissemination/cartaz-local/canonico/` (`build_evento.py`). Estoi migrado; versão «online» retirada. · responsável
- 2026-11-02 · ALTERADO · Paragem de **Estoi prorrogada até 27-11-2026** (decisão do responsável): cartaz geral A3/A4 (+CMYK), animação e posts regenerados a partir do `evento.json`; destaque passa de «Inauguração» (já decorrida) a «Exposição prorrogada · até sexta-feira, 27 de Novembro». Agenda do site (`exhibitions-public.json`) actualizada no mesmo PR, aguarda deploy. · responsável
- 2026-11-06 · ALTERADO · Paragem de **Estoi prorrogada até 03-12-2026** (nova decisão do responsável; antes até 27-11): cartaz geral A3/A4 (+CMYK), animação e posts regenerados a partir do `evento.json`; destaque «Exposição prorrogada · até quinta-feira, 3 de Dezembro». Agenda do site (`exhibitions-public.json`) actualizada no mesmo PR, aguarda deploy. · responsável
- 2026-11-14 · NOVO · Item 18 / V CAAP: apresentação da comunicação 7.13 (Braga, 20-11-2026) em `docs/dissemination/template-apresentacao/derivacoes/comunicacao-caap-2026/` (PPTX + PDF v0.1, DRAFT, HUMAN GATE). Ver handoff do Item 18. · responsável + esta sessão
- 2026-11-14 · NOTA · Item 13 (Relatório CCDR): apontamento do Meira (secção 9) — a frase sobre a Rede de Museus como promotora do 2.º Encontro existia na v1.4 e já foi retirada na v1.5 (27-10); o pedido «alterar data para 2 de dezembro» não foi aplicado por não se saber a que data se refere (Jornadas RMA continuam a 20-11 nas fontes públicas; exposição de Estoi 30-10 a 6-11). Aguarda decisão do responsável. · esta sessão
- 2026-11-16 · NOVO · Item 1 (painéis): a MM202609 no Q05 não é de Milreu (fotografia de praia). Proposta de adesivo correctivo com a MM202608 no lugar; aguarda escolha do responsável e o PDF do Q05 para medir. O registo público MM202609 também precisa de revisão. Ver handoff do Item 1. · responsável + esta sessão
- 2026-11-16 · NOVO · Item 1: MM202608 decidida para o Q05; gerador do adesivo pronto e ensaiado no Q12; falta o PDF do Q05. Item 2: proposta de revisão do registo MM202609 (praia, não Milreu) em `docs/museum/revisions/`, por aplicar até se esclarecerem duas divergências. · responsável + esta sessão
- 2026-11-17 · NOVO · Item 4: notas de apresentação de 5 minutos para Meira Pinto (AAMLF) nas 9.as Jornadas RMA, em `docs/dissemination/poster-congresso/apresentacao-jornadas-rma/`. Detectado erro «AMLF» no rodapé do poster. Ver handoff do Item 4. · responsável + esta sessão
- 2026-11-17 · NOVO · Item 4: documento curto de pontos-chave para o Meira (`PONTOS_CHAVE_APRESENTACAO.md` + PDF de uma página). · responsável + esta sessão
- 2026-11-19 · ALTERADO · Item 4: notas e pontos-chave sem o aviso do rodapé e com «museu comunitário itinerante» (sugestão de Meira Pinto). · responsável + esta sessão
- 2026-11-19 · ALTERADO · Item 18: comunicação V CAAP v0.5 com novo slide 9 «Desafios» (dependência do investigador, papel institucional, autonomia da comunidade); no Git só o PDF, o PPTX tem valores nas notas. · responsável + esta sessão
