# Title Optimization Guide — Mercado Livre
**Updated: May 2026**

## 1. The 60-Character Rule

Mercado Livre enforces a **hard 60-character limit** on listing titles. Every character must contribute to search relevance.

**Target window: 55-60 characters.** Below 55 wastes search real estate — those positions could carry an additional ranked keyword or category attribute. Above 60 is rejected by the platform.

Space-saving strategies (when above 60):
- Use abbreviations and numbers: "128GB" instead of "128 gigabytes"
- Remove spaces between value and unit: "100g" instead of "100 g"
- Drop unnecessary articles and prepositions

Space-filling strategies (when below 55), in priority order:
1. Append the next ranked single token not yet in the title
2. Append a category attribute from `discoverCategories.attributes[]` (e.g., "4K", "Couro")
3. Append a qualified bigram from the ranking (e.g., "sem fio")

Stop the moment the title reaches 55+. Never push past 60.

## 2. PMME Structure (Official Standard)

The structure recommended by Mercado Livre is: **Product + Brand + Model + Spec**.

| Position | Element | Example |
|----------|---------|---------|
| 1-2 | Product (main keyword) | Smartphone, Tenis, Fone |
| 3 | Brand | Samsung, Nike, JBL |
| 4 | Model | Galaxy S23, Revolution 6, Tune 510BT |
| 5+ | Differentiating specs | 256GB, 5G, Masculino, Preto |

**Complete examples:**
- `Smartphone Samsung Galaxy S23 Ultra 256GB 5G Tela 6.8` (57 chars)
- `Tenis Nike Revolution 6 Next Nature Masculino` (46 chars)
- `Fone Bluetooth JBL Tune 510BT Preto` (36 chars)

### Brand Inclusion Rule

Include the brand in position 3 ONLY when BOTH conditions hold:
- The brand is **nationally recognized** in Brazil (e.g., Samsung, Nike, JBL, Brastemp, Tramontina, Bosch, Dior, Apple, LG, Adidas, Logitech).
- The brand **drives the buyer's decision** — buyers search by it, or it signals trust/quality.

For unknown or local brands (generic ML sellers, white-label products, small confecções), **OMIT the brand** from the title. The freed slot is better used by stronger keywords (specs, materials, attributes from the rank). PMME becomes Product + Model + Spec in this case.

## 3. Keyword Positioning

**Word order matters.** The ML algorithm weighs terms more heavily from left to right:

1. **Position 1-2 (most critical)**: main keyword — the term buyers most often type
2. **Position 3-4**: brand name — include ONLY when nationally known AND drives buyer decision (see Section 2 Brand Inclusion Rule). For unknown brands, OMIT and reclaim the slot for stronger keywords/specs.
3. **Position 5+**: model, differentiating specs (storage, color, compatibility)

**Rule of thumb**: place the main keyword at the START of the title.

### Long-tail vs Short-tail

| Type | Example | Volume | Competition | Conversion |
|------|---------|--------|-------------|------------|
| Short-tail | "Fone Bluetooth" | High | Very high | Low |
| Long-tail | "Fone Bluetooth JBL Tune 510BT 2023" | 30% lower | 50% lower | 2x higher |

**For new listings or beginner sellers**: prioritize long-tail.

## 4. SEO on Mercado Livre — Beyond the Title

The title is one of several ranking factors. The algorithm also considers:
- **Complete technical sheet** — filling 100% of fields enables search filters
- **Image quality** — 1200x1200px, multiple angles, real photos
- **Image filenames** — indexed (e.g., an image file named after the product, like "smartphone-samsung-s23-preto")
- **Q&A on the listing** — adds indexable keywords
- **Seller reputation** — green thermometer improves position
- **Sales history and conversion rate** — listings with sales rank higher
- **Logistics** — Fulfillment (Full) outperforms own shipping
- **Competitive total price** — product + shipping

## 5. What Makes a Title Rank Well

The algorithm evaluates titles across 4 dimensions:

1. **Relevance**: exact/partial match between title and buyer query. Titles with 93%+ match to common queries reach the top
2. **Purchase intent**: specific titles (product + specs) outperform vague titles
3. **CTR (Click-Through Rate)**: if the title shows but no one clicks, ranking drops
4. **Conversion rate**: if buyers click but don't buy, the algorithm reads it as low quality

## 6. Common Errors to Avoid

| Error | Impact | Fix |
|-------|--------|-----|
| Promotional words ("Oferta!") | Listing penalty | Remove — adds no value |
| Vague name without model ("Capa de celular") | Near-zero visibility | Add brand + model + spec |
| Condition in title ("Novo") | Platform strips it; wastes chars | Use the dedicated field |
| Color/size in title with variations | Wastes chars and creates duplicates | Use variation system |
| Incoherent keyword stuffing | CTR plummets | Maintain natural reading order |
| Copying a competitor's title | Trademark risk | Create an original title |
| Never updating the title | Loses ranking potential | A/B-test variations |
| Punctuation/symbols (!, @, #) | Rejection or penalty | Only spaces and hyphens |

## 7. Keyword Research Tools

- **ML search bar autocomplete** — surfaces high-volume queries
- **Mercado Livre Trends** — category-level search trends
- **Google Keyword Planner** — cross-checks search volume
- **Google Trends** — validates seasonal demand spikes
- **Nubimetrics** — ML-specific keyword analytics
- **Mercado Busca** — discovers listing positions for specific terms

## 8. Editability Rules

- Titles **CAN** be edited after publishing
- Titles in the **Catalog CANNOT** be modified after the first sale
- ML offers an AI "Suggest a title" option in the listing creation flow

## 9. Keyword Strength Reading

The Internal Research Pipeline produces a ranked list of keywords (per `keyword-extraction.md`). Use the strength buckets below to decide PMME placement:

| Rank bucket | PMME slot | Treatment |
|-------------|-----------|-----------|
| Top 1-2 | Position 1-2 (product slot) | Use the highest-scoring product noun as the very first word; bigrams allowed if they also fall in this bucket |
| Top 3-5 | Position 5+ (spec slots) | Use as differentiating spec when relevant; prefer tokens that appeared in multiple categories |
| Top 6-12 | Optional spec slots | Only if char budget remains; never displace top 1-2 |
| Below rank 12 | Ignore | Do not use in titles |

**Bigrams**: if a bigram ranks in the top 5 and represents a real product attribute (e.g., "sem fio", "gel hidratante"), prefer it over two separate single tokens that would consume more characters.

**Cross-category presence (×1.3 boost)**: tokens flagged `(X/M categorias)` with X ≥ 2 are stronger signals than equally-scored single-category tokens — favor them when picking the position-1 word.

**Tie-break rule**: when two tokens tie on final score, choose the one with the higher cross-category fraction (X/M). If still tied, choose the shorter token (more char budget left for specs).
