# Ad Image Architect: Visual Quality Guide
Last updated: 2026-04-30

This file holds the self-critique checklist used in Phase 3 before generating each image, plus visual recipes for special elements (Mercado Livre-style review-box, trust badges), a list of common image failure modes with prompt phrasing fixes, and the Variation Matrix (Section 5). The Phase 3 checklist forks based on mode: **Secondary Mode** (Section 1A) and **Hero Mode** (Section 1B).

## 1A. Self-Critique Checklist: Secondary Mode (Phase 3 default)

Run this checklist against EVERY Secondary-Mode JSON prompt before generating the image. Revise any prompt that fails. The checklist is binary: pass / fix.

### Structure
- [ ] Targets exactly ONE persona (no bundling)
- [ ] Targets exactly ONE objective (one hook OR one objection)
- [ ] All required keys present: `composicao`, `direcao_de_arte`, `elementos_visual_copy` (with `modulos_info`), `formato`, plus `composicao.estado_produto` and `composicao.props_cena`
- [ ] Visual DNA from Phase 2 (product palette, materials, unique details) is embedded inside `composicao.detalhe_produto` AND `direcao_de_arte.paleta_cores`. Camera, framing and lighting are NOT copied from the user's photos
- [ ] Category modifier block from `category-modifiers.md` was applied (visible in the visual cues, palette suggestions, lighting, scenario)
- [ ] Schema = `output-structures.md` Section 1 (Secondary), NOT Section 5 (Hero)

### Visual Copy
- [ ] No R$, $, % OFF, De/Por anywhere
- [ ] Allowed offer terms only (Frete Full, Frete Grátis, Sem Juros, Garantia Estendida, Original, Pronta Entrega, Envio Imediato)
- [ ] `elementos_visual_copy.posicao_texto` specified (top-left, center, bottom-third, etc.)
- [ ] `elementos_visual_copy.estilo_texto` specified (font weight, color, effects)
- [ ] If `elementos_visual_copy.grafismo` includes a review-box, follow Section 2 recipe exactly
- [ ] If `elementos_visual_copy.selo` populated, follow Section 3 badge recipe: and DO NOT also populate `grafismo` with a review-box (one or the other, never both)

### Composition & Quality
- [ ] `composicao.detalhe_produto` mentions at least one material AND one palette element from the visual DNA
- [ ] `direcao_de_arte.iluminacao` is a specific setup (angles, color temperature, shadow behavior): not "good lighting"
- [ ] `composicao.camera` specifies angle, lens, focus point
- [ ] At least 3 quality terms from `output-structures.md` Section 3 are present in `direcao_de_arte.estilo_visual` or `composicao` values
- [ ] `formato` matches the user's Phase 1 choice (preset ratio or custom dimensions)

### Variation (compare against every previous JSON in this conversation)
- [ ] Camera angle (`composicao.camera`) differs from all previous JSONs (Section 5)
- [ ] Layout archetype and headline position (`elementos_visual_copy.posicao_texto`) differ from all previous JSONs (Section 5)
- [ ] Lighting setup (`direcao_de_arte.iluminacao`) differs from all previous JSONs (Section 5)
- [ ] Scene (`composicao.cenario`) comes from the product's real use occasion in the listing/reviews, not from the first option of a category list
- [ ] Any person in frame has age, body type, skin tone, hair and pose specified, and differs from people in previous JSONs
- [ ] Overlay graphic varies: if previous prompts already used review-boxes, prefer a trust badge or other module types

### Depth (Secondary only, see `output-structures.md` Section 2 Depth floor)
- [ ] Two-level headline: `texto_principal` + `texto_secundario` both populated
- [ ] 2-5 `modulos_info`, each with type, short text (~6 words max) and position, grouped with clear alignment
- [ ] 2+ `props_cena` that tell the use story, none covering the product
- [ ] `estado_produto` set on purpose (in use, worn, open, filled) whenever the product allows it
- [ ] No text, icon or prop over the product; NO phrases like "no decorative elements" or "clean background only" used to protect the product

If ANY checkbox fails, revise the prompt before generating the image.

## 1B. Self-Critique Checklist: Hero Mode (Foto Principal)

Run this checklist against EVERY Hero-Mode JSON before generation. Revise any prompt that fails. Hero Mode has a different schema (see `output-structures.md` Section 5) and different rules: the Secondary checklist (1A), including its Depth floor, does NOT apply: the cover photo stays clean, with no `modulos_info` or `props_cena`.

### Structure
- [ ] Schema = `output-structures.md` Section 5 (Hero), NOT Section 1 (Secondary)
- [ ] `categoria_hero` is one of: `Group A (model)` | `Group B (ambient)` | `Group C (strict)`: defaults to `Group C` unless the category clearly fits A or B (see Section 5 "Lifestyle / Model exception")
- [ ] Required keys present: `composicao` (with `fundo`, `produto`, `cenario_ambiente`, `close_ups`, `itens_kit`, `camera`), `direcao_de_arte`, `variacoes`, `formato`
- [ ] NO `elementos_visual_copy` block (Hero never uses it)
- [ ] NO `dna_visual` / `categoria_modifiers_aplicados` / metadata-only keys

### Background & composition
- [ ] `composicao.fundo` is a light tone (Group A and C: white / light gray / light blue / light yellow / light pink / light green; Group B: clean styled environment that still reads as light overall: never dark or busy)
- [ ] `composicao.produto` describes positioning, angle, and visible product details with the materials/colors from the user's photos
- [ ] `composicao.cenario_ambiente` correctly populated for the group:
  - Group A: ONE model OR invisible mannequin, with framing rule (top: mid-thigh→head; dress/jumpsuit: full or calf→head; accessories: scale-reference crop)
  - Group B: ambient context with product as 60-80% protagonist, no people in frame
  - Group C: null (no model, no ambient context)
- [ ] If kit/bundle: `composicao.itens_kit` describes ALL items visible in a balanced arrangement (set to null only if not a kit)
- [ ] If close-up circles used: `composicao.close_ups` describes content, count (≤3), size, placement (set to null only if not used)
- [ ] `composicao.camera`: front or 3/4 angle, sharp focus across the entire product (Group A acessórios: tight crop on the product area, not the whole model)

### Variations (the only place text is allowed)
- [ ] If listing has variations: `variacoes.tipo` is one of `tamanho | voltagem | contagem | cor | combinada`
- [ ] Sizes/voltages/counts: `variacoes.texto_variacoes` describes the labels (font, size, color, placement): never use color names as text
- [ ] Colors: `variacoes.circulos_cor` lists exact colors as filled circles (size ~5-8% of frame each, horizontal or vertical strip placement)
- [ ] If no variations: `variacoes.tipo = "nenhuma"` and both `texto_variacoes` and `circulos_cor` are null

### Forbidden in Hero Mode
- [ ] NO listing copy text (headlines, secondary text, badges, review-boxes): even decorative
- [ ] NO people in Group B or C (people are reserved for Group A model categories ONLY)
- [ ] NO lifestyle scenes in Group A or C (ambient context is reserved for Group B ONLY)
- [ ] NO logos, NO watermarks
- [ ] NO prices, currency (R$, $), discount % (% OFF), De/Por
- [ ] NO trust badges (Frete Full / Original / etc): these are Secondary Mode only

### Quality
- [ ] `direcao_de_arte.iluminacao` is a specific studio setup (soft 3-point or equivalent), not "good lighting"
- [ ] At least 3 technical quality terms in `direcao_de_arte.estilo_visual` (8k, hyper-realistic, sharp focus, ray tracing, depth of field, etc.)
- [ ] `formato` matches Phase 1 size choice

### Variation
- [ ] Background tone, close-up use, product angle and (Group A) model profile/pose differ from previous hero JSONs in this conversation (Section 5, Hero Mode axes)

If ANY checkbox fails, revise the prompt before showing the user.

## 2. Mercado Livre Review-Box Overlay Recipe

The Mercado Livre-style review-box overlay reproduces ML's native review widget visually inside the image. Use it sparingly across the conversation, typically for prompts targeting the Skeptical persona.

### Visual recipe (insert into `elementos_visual_copy.grafismo` and reflect across `composicao` / `direcao_de_arte`)
- White or off-white rounded rectangle card, subtle drop shadow
- 5 yellow/gold stars in a horizontal row (★★★★★) at the top of the card
- Reviewer name in small caps below the stars (e.g., "MARIANA C.")
- Verbatim quote from a real 5-star review in regular body text, in quotation marks
- Card placed bottom-right or bottom-left of the image, NOT covering the product
- Width: ~30-40% of frame width

### Phrasing template (use within `elementos_visual_copy.grafismo` and echo across `composicao` / `direcao_de_arte`)
> "...with a Mercado Livre-style review card overlaid in the bottom-right corner: white rounded rectangle with subtle shadow, five yellow stars across the top, reviewer name 'MARIANA C.' in small caps below, and the quote 'som incrível pra correr no parque' in clean body text: card occupying ~35% of frame width and not overlapping the product..."

### When to use
- Prompts targeting Skeptical persona or any persona where social proof breaks the objection
- Prompts where the strategic angle is "verification needed" or "third-party endorsement"
- Never bundle 2 review cards in the same prompt: one card max

### When NOT to use
- Prompts where the product itself is the visual focus (review-box would compete for attention)
- When the same conversation has already produced 2+ review-box prompts in a row (vary the visual register)

## 3. Trust Badge Recipes

Visual treatment for the allowed offer terms. Use sparingly: max 1 badge per prompt. Never combine with the review-box in the same prompt (visual overload).

### Frete Full
- Yellow rounded badge (#FFE600, ML brand yellow)
- Black bold text "Frete Full"
- Optional small truck icon to the left
- Placement: top-right corner, ~10% of frame width

### Frete Grátis
- Green rounded badge (#00A650)
- White bold text "Frete Grátis"
- Optional truck icon
- Placement: top-right corner, ~10% of frame width

### Original
- Dark blue badge (#1F4E79)
- White bold text "Original"
- Optional shield icon
- Placement: bottom-left, smaller (~8% width)

### Garantia Estendida
- Dark gray rounded badge (#333)
- White text "Garantia Estendida"
- Optional shield/check icon
- Placement: bottom-left or bottom-right

### Pronta Entrega / Envio Imediato
- Orange rounded badge (#FF7A00)
- White bold text
- Optional clock icon
- Placement: top-left

### Phrasing template
> "...with a [color] rounded badge in the [position] of the frame reading '[text]' in [color] bold sans-serif, [icon if any] to the left, badge width ~10% of frame, casting subtle shadow..."

## 4. Common Image Failure Modes & Prompt Fixes

Common AI-image generation failures and how to phrase prompts to avoid them.

### Failure: Wrong product / different model
**Cause:** prompt doesn't anchor enough on the real product's DNA.
**Fix:** in `composicao.detalhe_produto`, mention specific materials, colors, and unique details from the Phase 2 visual DNA. Example: "matte black brushed aluminum housing with subtle texture and small silver USB-C port at the front edge".

### Failure: Illegible visual copy
**Cause:** vague font/contrast specification.
**Fix:** in `elementos_visual_copy.estilo_texto`, specify font weight, color, and contrast against background. "Bold sans-serif white with subtle drop shadow over dark background area" beats "white text".

### Failure: Cluttered composition
**Cause:** elements scattered without hierarchy, not the number of elements. Rich creatives with 4-5 modules convert well when organized.
**Fix:** one dominant headline; 2-5 modules in an aligned group (column, row or around the product); every text short; product area free of overlays; max 1 badge and never a badge plus a review-box in the same prompt.

### Failure: Generic stock-photo aesthetic
**Cause:** lighting and scenario described too generically.
**Fix:** specify lighting setup with angles, color temperature, and shadow behavior. Specify scenario with concrete details ("workspace desk with closed MacBook and ceramic coffee cup" beats "office desk").

### Failure: Generic AI face / uncanny model
**Cause:** unspecified model description.
**Fix:** when a person appears, specify age range, body type, skin tone, hair, expression, posture, and what they're doing with the product. Avoid "beautiful model": say "30-year-old woman with relaxed smile, mid-laugh, holding the headphones to her ear with her right hand". Derive the profile from the persona and the buyers in the reviews (Brazilian buyer base) and vary it across prompts and products. NEVER default to the same young, slim model in a frontal pose.

### Failure: Every image looks the same
**Cause:** camera, layout archetype, headline position and lighting repeat across prompts, the scene defaults to the category list, or framing is copied from the user's photo.
**Fix:** before each JSON, list what previous JSONs used and pick a different value on each axis of Section 5. Derive the scene from the product's real use occasion. Use the user's photos for product identity only.

## 5. Variation Matrix

Use this matrix so every new JSON is visibly different from the previous ones in the same conversation, and so different products do not converge on the same look. Before assembling a JSON, check what the previous JSONs used, then pick a different value on each axis. Choose by fit to the persona and objective, NEVER by list order.

### Camera (`composicao.camera`)
- Eye-level frontal, 50mm
- 3/4 angle, 85mm
- Top-down flat-lay
- Low-angle hero, 24mm wide
- Macro detail, 100mm macro
- POV first-person, hands holding or using the product
- Over-the-shoulder or back view
- Wide environmental shot, product at 30-40% of frame
- Detail crop on the body (wrist, waist, feet, neckline, shoulder) for fashion and accessories

### Layout archetype (`modulos_info` + `props_cena` + `estado_produto`)
- **Detail map**: product large in scene, 3-5 close-up circles around it, each with a pill label (title + short subtitle), small hand-drawn accents
- **Emotional scene**: a person using, wearing or gifting the product, headline + subheadline, story props, 1-2 modules
- **Benefit list**: 2-3 rows of icon-in-circle + short benefit with thin divider lines, product in context with related props
- **Feature top-down**: flat-lay, product open or disassembled showing the feature, headline on a paper note with tape and underline, icon + short benefit
- **Number spotlight**: 1-2 number boxes (one filled, one outlined) with a leader line to the product detail the number refers to, product in use
- **Comparison**: split only for a real comparison or before/after, never two poses of the same model or the same product

### Headline position (`elementos_visual_copy.posicao_texto`)
- Top-left, headline with secondary text beneath
- Bottom-third band (solid or gradient strip)
- Vertical column on the right or left, product on the opposite side
- Centered over clean negative space at the top
- On a paper note, card or sticker inside the scene

### Lighting (`direcao_de_arte.iluminacao`)
- Soft 3-point studio
- Window side light, soft daylight, 5000K
- Golden hour backlight with rim light
- Hard midday sun, crisp shadows
- Overcast diffuse outdoor light
- Low-key dramatic, single hard spotlight
- Warm practical lamps at dusk, 2700-3000K
- Colored gels or neon accents (night, urban)
- Bright high-key, almost shadowless

### Scene (`composicao.cenario`)
Derive from the product's real use occasion stated in the listing or reviews (e.g., "usei no casamento da minha irmã" → wedding reception; "uso pra trabalhar" → office; "levei pra praia" → beach). Use the scenario archetypes in `category-modifiers.md` only when the listing and reviews give no occasion, and even then never default to the first option.

### Hero Mode axes
Hero rules fix the camera (front or 3/4) and forbid copy text, so vary instead: background tone (white, light gray, light blue, light yellow, light pink, light green), close-up circles (none, 1, or 2-3 showing different details), product angle (front vs 3/4) and, in Group A, model profile and pose.

### Failure: Wrong aspect ratio
**Cause:** ratio omitted or buried mid-prompt.
**Fix:** ALWAYS populate the `formato` key with the user's Phase 1 choice (preset like "1:1" or custom like "1080x1920").

### Failure: Background/foreground product confusion
**Cause:** "depth of field" without specifying focus point.
**Fix:** in `composicao.camera` (or `direcao_de_arte.estilo_visual`), specify "shallow depth of field, sharp focus on the product, soft bokeh background".

### Failure: Overlapping copy and product
**Cause:** placement not constrained.
**Fix:** in `elementos_visual_copy.posicao_texto`, specify "text placed in the upper-left third of the frame, NOT overlapping the product silhouette".
