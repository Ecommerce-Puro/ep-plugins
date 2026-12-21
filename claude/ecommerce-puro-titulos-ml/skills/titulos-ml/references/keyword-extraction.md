# Keyword Extraction — Token-Level Scoring
**Updated: May 2026**

This file defines the algorithm used in steps 4-6 of the Internal Research Pipeline. The agent MUST read this file fully when running the pipeline and follow it exactly.

## 1. Algorithm

```
INPUT: list of trending phrases per category (from getTrendsByCategory)

1. For each phrase:
   a. Lowercase
   b. Strip accents for matching only (preserve original for display)
   c. Split on whitespace
   d. Drop tokens with length 1
2. For each token:
   a. If token in PT stopwords (Section 2) → discard
   b. If token in generic ML denylist (Section 3) → discard
   c. If token in prohibited-words.md (categories 1-6, excluding "Full") → discard
3. Aggregate counts across all categories:
   a. count[token] = sum of occurrences across all returned phrases
   b. categories_seen[token] = set of category_ids the token appeared in
4. Multi-category boost:
   a. If |categories_seen[token]| >= 2 → score = count × 1.3
   b. Else → score = count
5. Bigram extraction:
   a. Generate (token_i, token_i+1) pairs from each phrase
   b. Apply same stopword/denylist/prohibited filter to bigram components
   c. count_bigram = sum across phrases
   d. Keep bigram only if count_bigram >= 0.6 × min(count[token_i], count[token_i+1])
6. Min frequency threshold:
   a. Drop tokens with raw count < 2
7. Rank by final score, take top 20
8. Format per Section 5 (Output Format) below
```

## 2. PT Stopwords List

`de, da, do, das, dos, para, pra, com, sem, em, no, na, nos, nas, por, ao, à, e, ou, mas, um, uma, uns, umas, os, as, que, se, já, até, sob, sobre, mais, menos, mesmo, mesma, ser, este, esta, esse, essa, isto, isso`

## 3. Generic ML Denylist

`novo, usado, original, oficial, premium, top, melhor, super, ultra, pro, plus, max, mini, kit, lote`

Items overlapping with `prohibited-words.md` are duplicated here intentionally — the extraction step runs before the prohibition check, so prohibited tokens are filtered out twice (once here, once when verifying final variants).

## 4. Aggregation Rules

- Token count is the sum of phrase occurrences across all categories returned in this run.
- Cross-category presence boost: 1.3× multiplier when seen in ≥2 categories. No higher tiers — kept linear to stay interpretable.
- Bigram inclusion threshold: a bigram is shown ONLY if its raw count ≥ 60% of the weaker token's raw count in the pair. Prevents low-information bigrams.

## 5. Output Format — Ranked List

Emit the ranked list verbatim using this template. This is the ENTIRE output of this knowledge file's algorithm — it becomes Section 1 of the agent's response. The MODELO/MARCA copy blocks live in the prompt's Section 3 (NOT here) — see Section 7 below for their token-selection rules.

```
**Strongest Keywords** (top N, agregadas entre M categorias)

  <token>     ×<count>  <bar>  (X/M categorias)<flag>
  <token>     ×<count>  <bar>  (X/M categorias)<flag>
  ...

Filtrados (stopwords/genéricos): <comma-separated list>
```

- **Bar**: `█` repeated `min(count, 12)` times.
- **Flag**: ` [bigrama]` if multi-word; empty otherwise.
- **Filtered line**: comma-separated list of dropped tokens that actually appeared at least once in the raw phrases (so the user sees the filter fired). Cap at 10 items.
- **N**: up to 20 surviving tokens/bigrams after ranking (per Section 1 step 7).

## 6. Interpretation Notes

- A token in the top 1-2 of the ranking belongs in position 1-2 of the title (PMME product slot).
- A token in the top 3-5 belongs in the spec slots (position 5+).
- Tokens below rank 20 are ignored — they did not survive the threshold.
- When two tokens tie on score, prefer the one with the higher cross-category presence (X/M categorias).
- Bigrams in the top 5 representing a real product attribute (e.g., "sem fio", "gel hidratante") should be preferred over two separate single tokens when they save characters.

## 7. Synthetic Token Generation (MODELO/MARCA Fill Rule)

> **Rendering ownership:** block layout (bold label OUTSIDE the fenced block, 10 tokens on a single line INSIDE) is defined in `output-format.md` Section 3. This file owns only token selection.

The output's Section 3 emits two fenced code blocks — labeled `Sugestão de palavras chave para MODELO` (10 tokens) and `Sugestão de palavras chave para MARCA` (10 tokens). Each block MUST contain exactly 10 tokens. This section defines how to fill them.

### Primary Source — API Ranking

- **MODELO** ← single tokens ranked 1-10 from Section 5 ranking
- **MARCA** ← single tokens ranked 11-20 from Section 5 ranking
- Bigrams never enter the copy blocks (kept visible in the ranked list above).

### Exclusion Rule

Before placing a token in either block, drop it if it appears in any final variant title (case-insensitive, accent-insensitive match). Do NOT backfill MODELO from rank 11+ when exclusion empties a slot — the empty slot is filled by synthetic generation below.

### Synthetic Fill — Trigger

Trigger when an API-sourced block has fewer than 10 tokens after exclusion. Generate tokens that reflect how Brazilian consumers search for this product type.

### Synthetic Fill — Sources (in priority order)

1. Product type and category synonyms (e.g., for a hand cream: "creme", "loção", "hidratante")
2. Common buyer modifiers (uso, ocasião, público-alvo — e.g., "feminino", "masculino", "infantil", "diário")
3. Typical specs/attributes for the category (e.g., "ureia", "antissinais", "hidratação", "ml", "g")
4. Related accessories or use-cases (e.g., "viagem", "presente", "kit")
5. Portuguese consumer vocabulary — prefer PT-BR over EN when an equivalent exists

### Synthetic Fill — Constraints

Every synthetic token MUST:

- Pass the same exclusion check (not in any final variant)
- Not duplicate an API token already in the same block
- Not duplicate a token already used in the other block (MODELO and MARCA are disjoint sets)
- Not be a prohibited word (cross-check `prohibited-words.md`)
- Not be a stopword from Section 2 or a generic ML denylist term from Section 3
- Be a single token (no spaces, no bigrams)
- Be lowercase, accent-preserving (write "loção", not "locao")

### Ordering Inside Each Block

API-ranked tokens first (in original rank order), then synthetic tokens appended after. The block is a single line of space-separated tokens — never multi-line.

### Disjoint Conflict Resolution

If a synthetic token candidate fits both MODELO and MARCA, place it in MODELO (more product-specific). Generate a different candidate for the MARCA slot.

### Final Invariant

Each block contains exactly 10 tokens. No exceptions. If you cannot reach 10 even after exhaustive synthetic generation, expand the synthetic pool to include broader category descriptors before giving up — but reaching 10 is mandatory.
