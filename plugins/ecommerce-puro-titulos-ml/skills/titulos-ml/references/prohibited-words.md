# Prohibited Words and Patterns in Titles — Mercado Livre
**Updated: May 2026**

## General Rule

Mercado Livre prohibits any term in the title that does not contribute to product identification. Violations cause moderation, listing cancellation, temporary suspension, or permanent account deactivation.

**Allowed separators**: only spaces and hyphens. No other special characters.

## Prohibited Term Categories

### 1. Promotional Language

| Prohibited | Reason |
|------------|--------|
| Promocao | Price info appears automatically |
| Oferta | Same |
| Liquidacao | Same |
| Super Preco | Same |
| Desconto | Same |
| Queima de estoque | Same |
| Imperdivel | Same |
| Melhor preco | Same |

### 2. Logistics and Shipping Terms

| Prohibited | Reason |
|------------|--------|
| Frete Gratis | Shipping info appears automatically |
| Entrega Rapida | Same |
| Entrega no mesmo dia | Same |
| Envio imediato | Same |
| Pronta entrega | Same |

### 3. Product Condition

| Prohibited | Reason |
|------------|--------|
| Novo | Use the dedicated condition field |
| Usado | Same |
| Recondicionado | Same |
| Seminovo | Same |
| Lacrado | Same |

### 4. Payment Information

| Prohibited | Reason |
|------------|--------|
| Em 12x | Installment info appears automatically |
| Parcelado | Same |
| Sem juros | Same |
| A vista | Same |
| Pix | Same |

### 5. Comparison and Counterfeit Terms

| Prohibited | Reason |
|------------|--------|
| Tipo [Brand] | Violates intellectual property |
| Similar a [Brand] | Same |
| Igual a [Brand] | Same |
| Inspiracao [Brand] | Same |
| Replica | Same |
| Imitacao | Same |
| Estilo [Brand] | Same |

**Allowed alternatives**: "para [Brand]", "compatível com [Brand]"

### 6. Misleading Terms

| Prohibited | Reason |
|------------|--------|
| Original (without verification) | Misleading if unverified |
| Paralelo | Grey-market imports may be flagged |
| Ultimo disponivel | Artificial urgency |
| Estoque limitado | Same |
| Exclusivo | Same (unless factually exclusive) |

### 7. Symbols and Punctuation

| Prohibited | Allowed |
|------------|---------|
| ! (exclamation) | Space |
| @ | Hyphen (-) |
| # | |
| $ | |
| % | |
| & | |
| * | |
| ( ) | |
| . (period) | |
| ; (semicolon) | |
| , (comma) | |

### 8. Contact Information

| Prohibited | Reason |
|------------|--------|
| Phone number | Off-platform negotiation |
| Email | Same |
| WhatsApp | Same |
| Instagram/Facebook | Same |
| Link/URL | Same |

### 9. The Term "Full"

| Context | Rule |
|---------|------|
| "Full" referring to the Mercado Livre Full program | Prohibited — it is a logistics program, not a product attribute |
| "Full" as a real product spec (e.g., "Full HD") | Allowed |

## Severity and Consequences

| Level | Violation | Consequence |
|-------|-----------|-------------|
| Light | Promotional, logistics terms | Auto-moderation — title rejected |
| Medium | Condition in title, symbols | Listing paused for review |
| Severe | Brand comparison, counterfeiting | Cancellation + temporary suspension |
| Critical | Repeated IP violation | Permanent account deactivation |

## Stopword Overlap

Tokens that are PT stopwords (`de`, `para`, `com`, etc.) or appear in the generic ML denylist (`novo`, `usado`, `premium`, etc.) are filtered upstream by the Internal Research Pipeline — see `keyword-extraction.md` Sections 2 and 3. The lists overlap with categories 1, 3, and 6 of this file intentionally — the extraction step runs before the prohibition check, so prohibited tokens are filtered out twice (once during ranking, once when verifying final variants). Do not deduplicate either file.
