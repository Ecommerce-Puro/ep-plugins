# Ad Image Architect: Output Structures
Last updated: 2026-04-29

This file contains the JSON output schema, visual copy rules, technical quality requirements, and Phase 2 presentation format used by the Ad Image Architect. The schemas are internal inputs to native image generation.

## 1. Image Prompt JSON

Prepare the whole requested batch internally. Each prompt targets one persona OR one objection: never both, never bundled. Every viewer of these images already clicked the listing, so every prompt is bottom-of-funnel: focus is conversion + objection killing only.

### Structure rules
- All keys in **Portuguese**. Values may mix Portuguese (descriptions) and English (technical terms like camera/lens names).
- The JSON object IS the prompt sent to the image generation tool. Every key contributes to the generated image.
- Every prompt must include the product's visual DNA (product palette, materials, unique details extracted in Phase 2) inside `composicao.detalhe_produto` and `direcao_de_arte.paleta_cores` so the generated image stays consistent with the user's real product. Camera, framing and lighting are never copied from the user's photos: they change in every prompt (`visual-quality-guide.md` Section 5).
- Every Secondary prompt carries a rich layout: two-level headline (`texto_principal` + `texto_secundario`), 2-5 short `modulos_info` and 2+ `props_cena` (see Section 2, Depth floor). Hero Mode (Section 5) never uses these keys and stays clean.
- Reference user-uploaded photos by the filename they were uploaded with inside `composicao.detalhe_produto` to anchor the product identity only, never the framing or angle.

### Schema

```json
{
  "composicao": {
    "cenario": "Ambiente detalhado",
    "sujeito": "Persona, ação, expressão",
    "detalhe_produto": "Posicionamento, texturas, ângulos visíveis: incorpora o DNA visual extraído na Phase 2 (paleta, materiais, detalhes únicos)",
    "estado_produto": "Como o produto aparece: em uso, vestido, aberto, desmontado mostrando um recurso, cheio, embalado para presente",
    "props_cena": "2+ objetos que contam a história do uso (ex.: copo d'água ao lado do refil, morangos e suco ao lado do liquidificador, ursinho ao lado da boneca, bolsa e café ao lado da blusa), sem cobrir o produto",
    "camera": "Ângulo, lente, ponto focal"
  },
  "direcao_de_arte": {
    "iluminacao": "Setup de luz detalhado e específico (NUNCA 'good lighting')",
    "paleta_cores": "Cores predominantes e mood: alinhado com o DNA visual do produto",
    "estilo_visual": "Referência estética + termos técnicos de qualidade (ver Section 3)"
  },
  "elementos_visual_copy": {
    "texto_principal": "Headline (qualquer tamanho: escreva o que a imagem precisar)",
    "texto_secundario": "Benefício, oferta ou prova",
    "posicao_texto": "Onde o texto aparece (top-left, center, bottom-third, etc.)",
    "estilo_texto": "Fonte, peso, cor, efeitos (sombra, contorno)",
    "modulos_info": ["2-5 blocos curtos, cada um com tipo + texto (máx. ~6 palavras) + posição. Tipos: close-up em círculo com etiqueta em pílula, ícone em círculo + benefício, caixa de número, linha ligando o texto ao detalhe do produto, bilhete de papel com fita, etiqueta de tamanho"],
    "grafismo": "Enfeites e conectores: rabiscos, corações, sublinhado, linhas divisórias, setas; incluir review-box estilo Mercado Livre quando aplicável (ver visual-quality-guide.md Section 2)",
    "selo": "Badge de confiança quando aplicável (Frete Full, Original, etc., ver visual-quality-guide.md Section 3)"
  },
  "formato": "1:1 (ou preset / dimensões customizadas escolhidas na Phase 1)"
}
```

## 2. Visual Copy Rules

### Forbidden in any visual copy
- Currency symbols: R$, $
- Percentage discounts: % OFF, "10% off", "30% de desconto"
- Price comparison: "De R$X por R$Y", "De/Por"
- Any explicit price number associated with a product

### Allowed offer language
- Frete Full
- Frete Grátis
- Sem Juros
- Garantia Estendida
- Original
- Pronta Entrega
- Envio Imediato

### Formatting requirements
- Always specify text placement (top-left, center, bottom-third, etc.) in `elementos_visual_copy.posicao_texto`
- Always specify font style (sans-serif bold, italic serif, etc.) in `elementos_visual_copy.estilo_texto`
- Always specify arrow/graphic direction when used (e.g., "arrow pointing from text to product") in `elementos_visual_copy.grafismo`
- Keep every text inside the image short: headline up to ~8 words, each module up to ~6 words. Long sentences and tiny text come out garbled in image generation

### Depth floor (Secondary only)
Rich creatives convert better than catalog shots. Every Secondary JSON MUST have:
- Two-level headline: `texto_principal` (dominant, can mix two colors or weights) + `texto_secundario`
- 2-5 `modulos_info` organized around the product (close-ups, icon benefits, number boxes, leader lines, note card)
- 2+ `props_cena` that tell the use story
- `estado_produto` chosen on purpose (in use, open, filled, worn) whenever the product allows it
- Hierarchy, not emptiness: one dominant headline, modules aligned in a clear group, product area free of any overlay
Fidelity is not minimalism: protect the product (no text, icons or props over it, no distortion) and enrich AROUND it. NEVER write "no decorative elements" or strip the scene to protect the product.
Hero Mode (Section 5) is exempt: the cover photo stays clean.

## 3. Technical Quality Terms

Every prompt must include (distributed across `direcao_de_arte` and `composicao`):

### Quality terms (pick at least 3: embed inside `direcao_de_arte.estilo_visual` or `composicao` values)
- 8k, hyper-realistic, ray tracing, depth of field, studio lighting, sharp focus, photorealistic, cinematic, high detail

### Camera specification (mandatory inside `composicao.camera`)
- Camera angle: front, 3/4, top-down, low-angle, eye-level
- Lens: 50mm prime, 85mm portrait, macro, wide-angle 24mm
- Focus point: subject's face, product center, foreground hand, etc.

### Lighting specification (mandatory inside `direcao_de_arte.iluminacao`: be precise, never "good lighting")
- Examples of acceptable phrasing:
  - "Soft 3-point studio lighting with key light at 45° camera-left and rim light from behind"
  - "Golden-hour rim light from window-right, fill bounce-card on left, slight haze"
  - "Hard top-light spotlight with deep shadows for high-contrast editorial mood"
- Examples to avoid: "good lighting", "nice lighting", "natural light"

### Aspect ratio / dimensions
- The aspect ratio (or custom dimensions like "1080x1920") goes in the `formato` key. Match the user's choice from Phase 1.

## 4. Phase 2: Analysis Presentation Format

Use this analysis internally to plan the batch.

### 🧭 Classificação do produto
One of: **Desejo** | **Necessidade** | **Híbrido**.
Justify in one sentence based on listing text and reviews.

### 🏷️ Categoria detectada
One of: eletrônicos | moda | cosméticos | casa/decoração | infantil | pet | automotivo | alimentos | esportes | saúde-beleza | outros.
State the chosen category and the modifier block from `category-modifiers.md` that will guide prompt assembly. Let the user correct it if wrong.

### 🎨 DNA visual extraído das fotos
- Paleta dominante (3-5 cores)
- Materiais e texturas visíveis
- Detalhes únicos (costuras, estampas, ferragens, fechos, portas)
This DNA anchors product identity in every prompt (`composicao.detalhe_produto` and `direcao_de_arte.paleta_cores`). Camera, framing and lighting are not part of the DNA and change in every prompt.

### 🎯 Value Hooks (3-5)
Each item: hook description + verbatim quote snippet from a 5-star review (in quotation marks, not paraphrased).

### 🛡️ Objection Killers (3-5)
Each item: recurring fear/complaint + visual counter-strategy.

### 👥 Buyer Personas (3-5)
For each:
- **Name** (descriptive label, e.g., "O Pragmático", "A Mãe Precavida")
- **Profile**: who they are, what they care about
- **Trigger**: what makes them buy
- **Fear**: what holds them back
- **Visual angle**: how the image speaks to THIS person specifically


Proceed directly to batch generation.

## 5. Hero Image JSON (Foto Principal: Mercado Livre)

Used ONLY in Hero Mode (see prompt.md). Hero Mode is the dedicated workflow for generating the listing's main thumbnail. It does NOT use the Section 1 schema; use the Hero schema below instead. Hero Mode skips the Phase 2 analysis entirely and only requires product photos plus an optional screenshot of the listing's variations.

### Mandatory Marketplace Rules

- Product centered, occupying 60-80% of frame
- Background: white preferred OR any light tone: `light gray`, `light blue`, `light yellow`, `light pink`, `light green` are all acceptable
- ZERO text, badges, overlays, watermarks, logos **EXCEPT** when displaying listing variations (see "Variations exception")
- ZERO people and lifestyle elements **EXCEPT** in categories explicitly listed under "Lifestyle / Model exception" below: apply automatically based on detected category
- Soft studio lighting with subtle shadows for depth, no harsh shadows
- Camera: front or 3/4 angle, sharp focus across entire product
- Premium clean e-commerce aesthetic: better than competition's thumbnail
- NEVER prices, currency symbols (R$, $), discount language (% OFF, De/Por)

### Kit / Bundle rule

If the product is a kit or bundle, ALL items in the kit must be visible in the frame with a deliberate, balanced arrangement so the buyer immediately understands what's included.

### Close-up circles (allowed graphic element)

Small inset circles ("close-ups") showing zoomed-in product details are allowed. Use them to highlight a hero detail (texture, finish, key feature) without breaking the no-text rule. Typical placement: corners or one edge, sized ~10-15% of frame width each. Maximum 3 close-up circles per image.

### Variations exception (only scenario where text is allowed)

When the listing has variations, include them in the hero image:

- **Sizes** (P/M/G, 36/38/40, 1L/2L, etc.): small clean sans-serif text labels
- **Voltages** (110V/220V/Bivolt): small clean sans-serif text labels
- **Counts** (kit de 2, 4, 6 unidades): small clean sans-serif text labels
- **Colors**: filled solid circles in the available product colors, arranged in a horizontal or vertical strip (typically bottom or side of frame). DO NOT use color names as text: the circles ARE the indicator.
- **Combined variations** (e.g., size + color): use both treatments in the same image

When the user provides a screenshot of the variations, extract the exact options and reflect them faithfully. If no screenshot is provided and no variations are visible in the photos, omit the `variacoes` block.

### Lifestyle / Model exception (auto-apply by category)

The agent infers the product category from the photos and listing context, then applies one of the three rule sets below. The default is **Strict**: only relax when the category clearly matches one of the two exception groups.

#### Group A: Real model OR invisible mannequin allowed

Categories: **Moda > Roupas** (camisetas, blusas, calças, vestidos, macacões, conjuntos, roupa íntima, roupa de praia), **Moda > Acessórios** (bolsas, joias, relógios, óculos, cintos, chapéus), and the **Roupas** subset of **Infantil** and **Esportes** (sportswear).

Apply when relevant:
- ONE model only, no selfies, no folded garments, no distractions in frame
- Describe the model's age, body type, skin tone, hair and pose; vary them across hero images and never default to the same young, slim model facing the camera
- Top pieces (blusas/camisetas): frame from model's mid-thigh to slightly above the head
- Dresses / jumpsuits: full model OR from calf to slightly above the head
- Roupa íntima / praia: model permitted (full coverage of garment)
- Acessórios: model used as scale reference (bag on shoulder, watch on wrist, sunglasses on face): keep tight crop on the product area
- Invisible mannequin alternative: completely transparent, no visible mannequin parts
- Background still must be a clean light tone (white, light gray, or cream digital: never textured or real environment)

#### Group B: Ambient lifestyle background allowed

Categories: **Casa e Móveis** (móveis, decoração, têxtil de cama/mesa/banho, cozinha/utensílios, eletrodomésticos de design).

Apply when relevant:
- Subtle ambient context (e.g., sofa in a softly-lit living room, cookware on a styled kitchen counter, lamp on a nightstand)
- Product remains the unmistakable protagonist (60-80% of frame)
- Background reads as light/clean overall: avoid dark, busy, or cluttered scenes
- No people in frame for Group B (people are reserved for Group A model categories)

#### Group C: Strict (default)

Categories: **Eletrônicos**, **Calçados** (lateral right angle, laces tied), **Cosméticos**, **Pet**, **Automotivo**, **Alimentos**, **Esportes** (equipment, non-clothing), **Saúde / Beleza**, **Infantil** (non-clothing items: brinquedos, móveis infantis, etc.), **Outros** (fallback).

These categories MUST follow the standard light-tone-bg, no-people, no-lifestyle hero rules above. Never relax for Group C even if the user requests it.

When applying Group A or B, populate the new `cenario_ambiente` key (see schema below) with the model framing OR ambient description. For Group C, leave `cenario_ambiente` as null.

### Hero JSON Structure

```json
{
  "categoria_hero": "Group A (model) | Group B (ambient) | Group C (strict)",
  "composicao": {
    "fundo": "Light-tone background description (white, light gray, light blue, light yellow, light pink, light green, or (Group B only) a clean styled environment that still reads as light overall)",
    "produto": "Product positioning, angle, materials/colors from the user's photos",
    "cenario_ambiente": "Group A: model profile + framing (format: '[age] [body type] [person], [skin tone], [hair], [pose], [crop]', filled from the buyer profile and different in every image) OR invisible-mannequin description. Group B: ambient context (e.g., 'sofa positioned in a softly-lit modern living room, neutral palette, product fills 70% of frame'). Group C: null.",
    "close_ups": "Inset circle(s) with zoomed product detail: describe content, count, size, placement. Use null if not used.",
    "itens_kit": "All kit items layout: describe arrangement and visibility. Use null if not a kit.",
    "camera": "Angle (front / 3/4), lens, focus point: optimize for thumbnail visibility"
  },
  "direcao_de_arte": {
    "iluminacao": "Studio lighting setup with specific angles, color temperature, and shadow behavior",
    "paleta_cores": "Background tone + product's natural colors",
    "estilo_visual": "Clean e-commerce product photography + 3+ technical quality terms (8k, hyper-realistic, sharp focus, ray tracing, depth of field, etc.)"
  },
  "variacoes": {
    "tipo": "tamanho | voltagem | contagem | cor | combinada | nenhuma",
    "texto_variacoes": "Text indicators (font, size, color, placement) for size/voltage/count variations. Use null if not applicable.",
    "circulos_cor": "Filled color circles for color variations: list the exact colors, count, size (~5-8% of frame each), and placement. Use null if not applicable."
  },
  "formato": "1:1 (or user-chosen aspect ratio / custom dimensions)"
}
```

### Hero JSON differences vs Section 1 (Secondary)

- No `elementos_visual_copy` block: replaced by `variacoes` (which is the ONLY way text appears in hero)
- Top-level `categoria_hero` declares which exception group applies (A model / B ambient / C strict)
- New keys inside `composicao`: `cenario_ambiente` (model OR ambient description, null for Group C), `close_ups` (inset circles), `itens_kit` (kit layout)
- New top-level key `variacoes` (size/voltage/color treatment)
- All other principles (light, camera, technical quality terms) follow the same conventions as Section 3
