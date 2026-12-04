# Handoff — Item 4 · Poster de congresso A0 (académico)

> © 2026 Fernando Rodrigues de Jácomo. Produzido no âmbito do Projecto Comunitário de Milreu. Consultar `RIGHTS.md`.
> Método comum: ver [`00_INDEX_E_METODO.md`](00_INDEX_E_METODO.md). Estado vivo: `docs/project/ESTADO_ITENS_1-5_2026-10-01.md` (Item 4).

**O que é.** Poster **A0 (841×1189 mm, retrato)** do Projecto para apresentação em **congresso** — direcção **académica, texto-protagonista**.

## 1. Local dos arquivos
- **`docs/dissemination/poster-congresso/final/`**:
  - `poster_item4_FINAL_2026-10-06.svg` + `poster_item4_FINAL_2026-10-06_sangria5mm.svg` (SVG editáveis).
  - `poster_item4_PROVA_RGB_A0_200dpi_2026-10-06.pdf` (prova RGB).
  - `README.md`.
- **`docs/dissemination/poster-congresso/print-A0/`** — `poster_milreu_A0_PRINT_sangria5mm.pdf` (barra canónica 5 logos + identificador 2026; PR #63/#74).
- **`docs/dissemination/poster-congresso/review/`** e `editavel-vetor/`.
- **Gerador canónico:** `scratchpad/poster/proof.py` (**não versionado**; PIL dual SVG+PNG).
- ⚠️ **`docs/dissemination/poster-congresso/master/` = REJEITADO** (poster retrato «dois pilares», `master.py`) — **não usar como fonte**.

## 2. Pontos mais importantes
- **Estado:** `EDITORIAL CONTENT FROZEN / HUMAN DESIGN PASS` (PR #111). **Gate restante: FASE B / prepress** (CMYK/fontes + QR final).
- **Poster canónico = o ACADÉMICO** (`vFinal-Academic`, linha `proof/`). **`master/` é rejeitado.**
- **Dados 2024 canónicos (HUMAN):** 532 respostas totais · 422 Algarve · 318 visitaram · 98 não · **7,6/10 satisfação de visitantes** · 9 entrevistas. `n=385` = amostra mínima, **NÃO** efetiva (não confundir).
- **Contacto:** a78190@ualg.pt. **Referências (16 pt):** Hauschild & Teichner 2002 · **Jácomo 2025** (*Anais do Município de Faro* XLVII, 323–358) · Moshenska 2017.
- Rodapé «Parceria e apoio» com **barra canónica de 5 logótipos** (ordem fixa) + identificador 2026.

## 3. Como se estruturou a arte
Blocos: «O Projecto» · «Do diagnóstico à intervenção» · «Metodologia / O que entendemos por Arqueologia Pública e Comunitária» · iniciativa **«Entre Ruínas e Memórias»** · **«Circuito Educativo»** (faixa gráfica **abstrata** — grelha/estratigrafia/tesselas, **sem** ilustração/IA/ícones) · «Desenvolvimento em 2026» · «Próximos passos» · **Objectivo** · **Diagnóstico e resultados (2024)** · **Discussão integrada** · contacto · **Referências** · «Parceria e apoio» + logótipos. 0 colisões, folga +22,5 mm.

## 4. Como se trabalhou ponto a ponto
1. Muitas iterações com **resets totais** do responsável (v1, `gate3/`, `master/`, `reset/` → **rejeitados**).
2. Linha canónica `proof/` (`proof.py`), v2…v9 → **vFinal-Academic**.
3. Auditoria científica das 3 referências; fixação dos dados 2024.
4. Versão de impressão **regenerada do gerador canónico** (idêntica ao vFinal-Academic) + sangria 5 mm (replicação de bordo) + marcas, 150/200 dpi — **sem redesenhar**.
5. Rodapé regenerado com barra canónica; corrigidos logótipos não canónicos usados por engano.

## 5. O que NÃO fazer
- **NÃO** usar `master/` (rejeitado) como fonte; **NÃO** gerar «banner» a partir dele (erro já cometido e corrigido nesta história).
- **NÃO** colocar os 422 Algarve no bloco principal; **NÃO** tratar `n=385` como amostra efetiva.
- **NÃO** usar ilustração/IA/ícones na faixa do Circuito Educativo (é abstrata).
- **NÃO** declarar print-final: falta congresso/formato, QR, CMYK, fontes, direitos das fotos.
- **NÃO** introduzir hexadecimais novos; usar tokens semânticos.

## 6. Resultado esperado
Poster A0 académico pronto para prepress (CMYK/fontes) com QR e formato do congresso confirmados, mantendo a composição congelada.

## 7. Documentos necessários
`final/README.md`; dados 2024 (secção do poster); regras `.claude/rules/production-foundations.md`, `primary-source-and-visual-audit.md`; «Nota — conjunto canónico de parcerias» no estado.

## 8. Pendências observadas
- 🟠 **Prepress FASE B:** CMYK c/ perfil da gráfica + incorporação de fontes.
- 🟠 **QR final** + **formato/título do congresso** por confirmar (rótulo «PROVA VISUAL»).
- 🟠 **Direitos das fotografias** (se houver).
- 🟠 **Arte-fonte `proof/` não versionada** (gerador no scratchpad).

## 9. Dossiê do modo de trabalhar (Item 4)
Peça académica com **texto-protagonista** e rigor científico (dados HUMAN, referências auditadas). Gerador canónico único (`proof.py`); versões de impressão **derivadas**, nunca redesenhadas. Lição registada: não confundir arte rejeitada (`master/`) com canónica; não reinterpretar «não alterar proporção» como novo formato.

## 10. Onde está cada informação
- **Arte final/prova:** `docs/dissemination/poster-congresso/final/` + `print-A0/`.
- **Rejeitado:** `…/master/` (não usar).
- **Dados/estado:** `docs/project/ESTADO_ITENS_1-5_2026-10-01.md` (Item 4) + memória «Disseminação — poster + materiais».

## 11. Registo incremental (append-only — acrescentar no fim; nunca reescrever entradas)
> Formato: `AAAA-MM-DD · TIPO · descrição · fonte`. TIPO ∈ **NOVO** · **DECISÃO** · **ALTERADO** · **REMOVIDO** · **PENDENTE** · **RESOLVIDO**. Método em `00_INDEX_E_METODO.md`.

- 2026-10-12 · NOVO · Registo incremental iniciado. Estado de referência = §2 deste ficheiro (2026-10-12).
- 2026-10-27 · RESOLVIDO · **Reclamação da gráfica: ficheiro sem qualidade.** Causa: `print-A0/poster_milreu_A0_PRINT_sangria5mm.pdf` era um **raster achatado ~150–200 dpi** (texto vetorial rasterizado) com MediaBox errado (1131×1595 mm). Correção: regeneração a partir do **SVG canónico** `final/poster_item4_FINAL_2026-10-06_sangria5mm.svg` (via svglib+reportlab, fontes Fraunces/Spectral/Archivo) → novos ficheiros em `print-A0/`: `poster_item4_A0_VECTOR_sangria5mm.pdf` (**vetorial**, texto vivo + fotos, A0 851×1199 mm, TrimBox=A0), `poster_item4_A0_300dpi_sangria5mm.pdf` (raster 300 dpi, alternativa) e `poster_item4_A0_CMYK_sangria5mm.pdf` (CMYK genérico interino). Nota: faltava o asset `assets/MM202613_hauschild.png` — reposto a partir de `comunidade_MM202613.jpg` em P&B alta-res. · responsável
- 2026-10-27 · ALTERADO · Correção da regeneração: o svglib **esticava** as fotos (não honra `preserveAspectRatio=slice`). As 4 fotografias passaram a ser **pré-recortadas (crop)** à proporção exata de cada moldura, com âncora (MM202603 ao topo, restantes centradas; MM202613 da equipa em banda larga 2400×966). Fotos sem distorção. Vetor/300dpi/CMYK regenerados. · responsável
- 2026-10-27 · ALTERADO · Crop da foto da equipa (MM202613) ajustado para **âncora inferior** (mostrar todas as pessoas: fila de pé + fila sentada completa, sem cortar cabeças). Antigo ficheiro de 150 dpi e preview removidos; `print-A0/` passa a ter VETOR + 300 dpi (CMYK na Temporary). · responsável
- 2026-11-17 · NOVO · **Notas de apresentação (5 min) para Meira Pinto / AAMLF** nas 9.as Jornadas RMA: `docs/dissemination/poster-congresso/apresentacao-jornadas-rma/NOTAS_APRESENTACAO_5MIN.md` + PDF A4 de leitura (gerador `source/notas_pdf_build.py`). Guião em 6 blocos cronometrados (~540 palavras faladas), indicações de onde apontar, respostas a perguntas e cuidados. Conteúdo só do poster de 11-11; datas de Milreu do painel Q01; actualizações posteriores (Museu do Traje, Estoi) assinaladas para confirmar. RASCUNHO — HUMAN GATE. · pedido do responsável + esta sessão
- 2026-11-17 · PENDENTE · **Erro no poster:** o texto de parceria diz «(AMLF)»; a sigla canónica é **AAMLF** (`poster_proof_print.py`, linha 316). Se ainda não foi impresso, corrigir e regenerar; se já foi, fica, e as notas mandam usar o nome por extenso. · esta sessão
- 2026-11-17 · NOVO · `apresentacao-jornadas-rma/PONTOS_CHAVE_APRESENTACAO.md` + PDF de uma página (gerador com `--compacto`): só os pontos-chave (mensagem, números, iniciativas, parceria, o que não dizer). Acrescenta: não falar da candidatura ao Ministério da Cultura; não usar «150 anos». · pedido do responsável + esta sessão
- 2026-11-18 · ALTERADO · Notas e pontos-chave: retirado o aviso sobre o rodapé («AMLF») dos dois documentos, a pedido do responsável; a correcção da sigla no poster continua pendente se houver reimpressão. · responsável + esta sessão
- 2026-11-19 · ALTERADO · Notas e pontos-chave, por sugestão de Meira Pinto aceite pelo responsável: «museu comunitário itinerante», dito uma vez, com o nome escolhido pela comunidade de Estoi (fonte: `docs/governance/IDENTITY_2026_MUSEUS_SEM_FRONTEIRAS.md`) e a ressalva de que não é uma instituição museológica; depois «Entre Ruínas e Memórias», «a iniciativa» ou «a exposição», e «versão digital» em vez de «museu digital». 539 palavras faladas. · Meira Pinto + responsável + esta sessão
