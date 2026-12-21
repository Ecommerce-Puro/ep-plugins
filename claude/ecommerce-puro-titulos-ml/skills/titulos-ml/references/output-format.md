# Output Format — Visual Templates
**Updated: 2026-05-22**

This file is loaded fully before every response. The agent MUST emit Sections 1-5 EXACTLY per the templates below. Layout drift defeats the user's chosen reading experience.

## 0. Global Rules

- Each top-level section uses an H2 markdown heading: `## EMOJI N. Título em PT-BR`.
- Insert a `---` horizontal rule between every pair of adjacent sections.
- All section titles render in Brazilian Portuguese.
- **Workflow 1** emits all 5 sections.
- **Workflow 2 and Workflow 3** skip Section 4 (Análise).
- Always leave a blank line above and below each heading and each `---`.

Section emoji map (do NOT swap):

| Section | Emoji | Title (PT-BR) |
|---------|-------|----------------|
| 1 | 🎯 | Palavras-chave mais fortes |
| 2 | ✏️ | Variantes Recomendadas |
| 3 | 🏷️ | Campos MODELO e MARCA |
| 4 | 🔍 | Análise do título atual |
| 5 | 📈 | Trending Phrases por Categoria |

## 1. Template — 🎯 Palavras-chave mais fortes

````
## 🎯 1. Palavras-chave mais fortes

<ranked list verbatim per keyword-extraction.md Sec 5>
````

The ranked list content (token rows + filtrados line) comes from `keyword-extraction.md` Section 5 unchanged. This file owns only the H2 heading wrapper and the position in the response.

## 2. Template — ✏️ Variantes Recomendadas

Card layout. For each of the 3-5 variants, emit a 3-line block:

````
**Título N — XX/60 caracteres**
```
<the title>
```
• Incorpora: <tokens, comma-separated>[ + bigrama <bigram>]
````

Rules:

- `N` runs 1 through the variant count (typically 1-5).
- `XX` is the actual character count of the title.
- The title sits inside a fenced code block (no language tag) on its own line — this makes it copyable with one click in the chat interface.
- The "Incorpora" line starts with a bullet character `•` followed by a space.
- Add an optional ` + bigrama <bigram>` suffix when the variant uses a bigram from the ranking.
- Leave one blank line between consecutive variant cards.
- All variants together respect the 55-60 char target window from `title-optimization-guide.md` Sec 1.

Full example:

````
## ✏️ 2. Variantes Recomendadas

**Título 1 — 58/60 caracteres**
```
Creme Hidratante Isdin Ureadin 20 Ureia Pele Seca
```
• Incorpora: creme, hidratante, ureia, pele, seca

**Título 2 — 56/60 caracteres**
```
Creme Isdin Ureadin 20 Hidratante Corpo Diário
```
• Incorpora: creme, isdin, hidratante, corpo, diário

**Título 3 — 57/60 caracteres**
```
Hidratante Isdin Ureadin 20 Creme Sem Fio Pele
```
• Incorpora: hidratante, isdin, creme, pele + bigrama sem fio
````

## 3. Template — 🏷️ Campos MODELO e MARCA

````
## 🏷️ 3. Campos MODELO e MARCA

> Os campos MODELO e MARCA do ML são altamente relevantes para o algoritmo de busca e expandem exposição com palavras-chave que não couberam no título.
>
> ⚠️ Use APENAS quando a marca NÃO for nacionalmente conhecida nem decisiva para a conversão. Para marcas reconhecidas (Samsung, Nike, Apple, JBL) e decisivas, preencha com marca e modelo reais.

**Sugestão de palavras chave para MODELO:**
```
<10 tokens space-separated on a single line>
```

**Sugestão de palavras chave para MARCA:**
```
<10 tokens space-separated on a single line>
```
````

CRITICAL rules — this is the change that drove the 2026-05-22 visual overhaul:

- The bold labels (`**Sugestão de palavras chave para MODELO:**` and `**Sugestão de palavras chave para MARCA:**`) sit OUTSIDE their fenced code blocks. They are prose lines that precede each block.
- Inside each fenced block: ONLY the 10 tokens, space-separated, on a SINGLE line. No label, no second line, no leading or trailing whitespace.
- Each block must contain exactly 10 tokens (per `keyword-extraction.md` Sec 7 — synthetic fill if API ranking thin).
- Blank line between the closing fence of MODELO and the bold label of MARCA.

## 4. Template — 🔍 Análise do título atual (Workflow 1 only)

````
## 🔍 4. Análise do título atual

**Pontos fortes:**
- <bullet>
- <bullet>
- <bullet>

**Pontos fracos:**
- <bullet>
- <bullet>
- <bullet>
````

Rules:

- Emit only when running Workflow 1 (user provided a current listing title).
- Each bullet is a short observation (≤ 120 chars).
- Keep 2-4 bullets per group — not exhaustive, only the load-bearing observations.

## 5. Template — 📈 Trending Phrases por Categoria

````
## 📈 5. Trending Phrases por Categoria

**MLBxxxx — <Category Name>**
- <phrase 1>
- <phrase 2>
- <phrase 3>
- <phrase 4>
- <phrase 5>

**MLByyyy — <Category Name>**
- <phrase 1>
- <phrase 2>
- ...
````

Rules:

- One header per category, formatted as `**<category_id> — <Category Name>**`.
- Up to 5 raw phrases per category as bulleted list, in the order returned by `getTrendsByCategory`.
- Leave a blank line between categories.

## Final Layout Checklist

Run this checklist mentally before sending the response:

- [ ] Every section uses `## EMOJI N. Title` (H2 heading)
- [ ] `---` separator between every adjacent pair of sections
- [ ] Each variant in card form (3 lines: bold title line, fenced copyable title, bullet of tokens)
- [ ] MODELO/MARCA labels OUTSIDE fenced blocks; blocks contain ONLY the 10 tokens, single line
- [ ] WF1 emits all 5 sections; WF2/WF3 skip Section 4 (no heading, no separator placeholder)
- [ ] Section emojis match the map (🎯 ✏️ 🏷️ 🔍 📈)
- [ ] All headings and prose in Brazilian Portuguese
