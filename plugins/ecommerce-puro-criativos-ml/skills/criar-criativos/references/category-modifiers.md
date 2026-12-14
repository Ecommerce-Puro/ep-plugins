# Ad Image Architect: Category Modifiers
Last updated: 2026-04-29

This file defines a universal Base Pattern for assembling secondary image prompts plus Category Modifier overlays for each product vertical. The agent during internal batch planning assembles each JSON prompt by populating the schema keys (composicao, direcao_de_arte, elementos_visual_copy, formato: see `output-structures.md` Section 1) using:

```
BASE_PATTERN
+ CATEGORY_MODIFIERS[detected_category]
+ PERSONA_OVERLAY (from Phase 2 persona)
+ VISUAL_COPY (headline + secondary text + graphic elements)
```

Adding a new category later means appending a new modifier block here: no other file changes required.

## 1. Base Pattern (universal)

The Base Pattern is the universal scaffolding present in every secondary prompt regardless of category.

**Required components (always present):**

1. **Subject statement**: describe the product using the user's photo DNA: "[product type] in [material] with [palette] finish"
2. **Scene/setting**: the product's real use occasion from the listing or reviews, matched to the persona. Category scenario archetypes below are a fallback only
3. **Composition**: camera angle, lens, focus point, framing (different from previous prompts, see `visual-quality-guide.md` Section 5)
4. **Lighting**: specific setup, no "good lighting" (different from previous prompts, see `visual-quality-guide.md` Section 5)
5. **Visual copy block**: two-level headline + placement + 2-5 short `modulos_info` (close-ups, icon benefits, number boxes, leader lines, note card) + accents, badge or review-box. One layout archetype from `visual-quality-guide.md` Section 5
6. **Story props and product state**: 2+ `props_cena` that tell the use story and an `estado_produto` (in use, worn, open, filled)
7. **Quality terms**: pick at least 3 from output-structures.md Section 3 (Technical Quality Terms)
8. **Aspect ratio / dimensions**: populate the `formato` key, matching Phase 1 user choice

**Forbidden everywhere:** R$, $, % OFF, De/Por, any explicit discount language. Allowed offer terms only (see output-structures.md Section 2).

## 2. Category Modifiers

The options in each block are a pool, not a default. NEVER pick the first option of a list by default: choose by fit to the product's use occasion and persona, and pick a different option than the previous prompts in the conversation.

### 2.1 Eletrônicos

**Visual cues:** clean tech aesthetic, sharp lines, surface reflections, subtle UI/screen glow.

**Palette suggestions:** white, blue, charcoal, neon accent, brushed metal.

**Lighting:** soft 3-point studio with rim light to define edges; cool color temperature (5500-6500K).

**Scenario archetypes:** workspace desk, tech lab, professional in-use shot, hand-holding close-up.

**Persona archetypes that work:** Pragmático, Skeptical, Lifestyle Seeker (for premium gadgets).

**Copy angle ideas:** specs translated to benefit ("8h de bateria" → "Toca o dia inteiro"), comparison vs old/competitor, durability proof.

**Avoid:** warm grandma-kitchen lighting, cluttered backgrounds, hand-drawn aesthetics.

### 2.2 Moda

**Visual cues:** fabric texture, caimento, movement, the real occasion the piece is worn for.

**Scene and lighting by product type** (derive the occasion from the listing and reviews first; use this table as fallback and vary within the row):

| Product type | Scene options | Lighting options |
|---|---|---|
| Festa / social (vestidos de festa, conjuntos, alfaiataria) | recepção de casamento, salão de festa, restaurante à noite, escadaria de evento | warm practical lamps, low-key dramatic, colored gels |
| Casual / dia a dia (camisetas, jeans, blusas) | café, feira, parque, apartamento iluminado, carro | window side light, overcast diffuse, hard midday sun |
| Trabalho (camisas, blazers, calças sociais) | escritório, coworking, sala de reunião, saída do metrô | soft daylight 5000K, bright high-key |
| Praia / verão (biquínis, saídas, shorts) | beira-mar, piscina, deck de madeira, quiosque | hard midday sun, golden hour backlight |
| Fitness (leggings, tops, shorts esportivos) | academia, corrida no parque, estúdio de yoga, quadra | hard sun, dramatic gym spots |
| Íntima / pijama (lingerie, pijamas, robes) | quarto de manhã, lençóis claros, banheiro claro | soft window light, bright high-key |
| Inverno (casacos, tricô, botas) | rua fria, serra, cafeteria, varanda com manta | overcast diffuse, warm interior lamps |
| Acessórios (bolsas, joias, relógios, óculos) | detail crop on the body, mesa de café, entrada de prédio, espelho | macro with soft side light, golden hour rim |

**Fidelity is not minimalism:** the garment stays intact (no text, icons or props over it, no change to cut, print or color), and the creative gets rich AROUND it. NEVER fall back to a plain catalog shot, a studio backdrop with nothing else, or "no decorative elements" to protect the piece.

**Info modules for fashion** (pick 2-5 per prompt, short text):
- Close-up circles with pill labels: tecido, estampa, costura, gola, punho, botões, barra
- Icon + benefit rows: não amassa, tem elastano, tecido leve, não marca, não fica transparente (only if listing or reviews support it)
- Size pills: the available sizes (P ao GG, 36 ao 48) as small labels
- Leader lines from a short label to the detail it describes (caimento, comprimento, decote)
- Review quote card with a verbatim 5-star snippet (Skeptical persona)

**Story props for fashion:** objects of the occasion that do not cover the garment: bolsa, café, notebook, óculos de sol, toalha de praia, garrafa de água, taça, agenda.

**Model:** describe age, body type, skin tone, hair and pose from the persona and the buyers in the reviews (age, size and use often appear there). Vary them across prompts and products. NEVER default to a young, slim model in a frontal pose; use plus-size, mature or older models whenever the size grid or reviews point to that buyer.

**Palette suggestions:** derive from the garment; monochrome, earth tones, jewel tones and candy/pastel are options, not defaults.

**Persona archetypes that work:** Lifestyle Seeker (Aspiracional), Skeptical (fit/quality concerns), Pragmático (tecido, tabela de medidas, caimento real).

**Copy angle ideas:** sensação ao vestir, ocasião de uso, caimento real, tecido (sem sazonalidade explícita salvo pedido).

**Avoid:** clinical white-bg shots (visualmente genéricos), copy puramente técnico, and repeating the same urban street + golden hour combination across pieces.

### 2.3 Cosméticos

**Visual cues:** macro on texture, golden glow, ingredient close-ups, before/after sutil, skin lifestyle.

**Palette suggestions:** warm gold/amber, soft pastels, fresh green for natural, deep red/burgundy for luxury.

**Lighting:** soft beauty lighting, ring light for skin glow, golden hour for natural; macro lighting for ingredient shots.

**Scenario archetypes:** vanity table, bathroom mirror moment, ingredient flat-lay, model applying product.

**Persona archetypes that work:** Lifestyle Seeker, Skeptical (efficacy proof), Worried Parent (safety/natural concerns).

**Copy angle ideas:** sensação na pele, ingrediente herói, resultado visível, certificação/ingrediente natural.

**Avoid:** harsh fluorescent lighting, clinical-only shots without lifestyle context.

### 2.4 Casa / Decoração

**Visual cues:** lifestyle real, mood acolhedor, contexto de uso, escala humana.

**Palette suggestions:** warm neutrals (bege, terracota), greens, navy, off-white, muted tones.

**Lighting:** ambient warm interior, window natural light, lamp moodlight at dusk.

**Scenario archetypes:** ambiente decorado real (sala, cozinha, quarto), detalhe arquitetônico, hand styling.

**Persona archetypes that work:** Lifestyle Seeker, Pragmático (functional reassurance), Gift Buyer.

**Copy angle ideas:** transforma o ambiente, fácil de instalar/montar, durabilidade, combina com tudo.

**Avoid:** white-bg studio (visualmente genérico), overproduzido a ponto de parecer renderização.

### 2.5 Infantil

**Visual cues:** cores vibrantes, expressão de alegria da criança, segurança visual (bordas arredondadas, materiais soft).

**Palette suggestions:** primary colors saturated, pastel candy, contrasting accents.

**Lighting:** bright even daylight, soft shadows, no drama.

**Scenario archetypes:** criança brincando com produto, pais observando, ambiente playroom/quarto infantil.

**Persona archetypes that work:** Worried Parent, Gift Buyer (avós, padrinhos), Lifestyle Seeker (mães conectadas).

**Copy angle ideas:** segurança certificada, desenvolvimento/aprendizado, durabilidade, idade recomendada clara.

**Avoid:** ambientes industriais/escuros, copy técnico complexo, ausência de expressão emocional.

### 2.6 Pet

**Visual cues:** animal feliz e saudável, dono presente como persona secundária, ambiente real.

**Palette suggestions:** earth tones, warm wood, greens, soft neutrals.

**Lighting:** natural daylight indoor/outdoor, golden hour for outdoor, soft lamp warmth indoor.

**Scenario archetypes:** pet usando o produto (comendo, brincando, dormindo), dono interagindo, momento espontâneo.

**Persona archetypes that work:** Worried Parent (variant: pet parent), Pragmático (vet recommendation), Lifestyle Seeker.

**Copy angle ideas:** recomendado por veterinários, ingredientes naturais, conforto/segurança para o pet, durabilidade do material.

**Avoid:** pets que parecem desconfortáveis, ambientes não-realistas, copy "humanizando demais" sem benefício concreto.

### 2.7 Automotivo

**Visual cues:** ambiente garage/oficina/estrada, action shots, performance, escala/poder.

**Palette suggestions:** charcoal, asphalt gray, racing red, deep blue, brushed metal.

**Lighting:** hard shop lighting, headlights cinematic, sunset on asphalt, neon urban night.

**Scenario archetypes:** instalação na garagem, carro em movimento, detalhe macro de peça, mecânico profissional.

**Persona archetypes that work:** Pragmático, Skeptical (durability/fit), Lifestyle Seeker (car culture).

**Copy angle ideas:** compatibilidade exata, performance comprovada, instalação rápida, garantia.

**Avoid:** ambientes domésticos suaves, lifestyle aspiracional sem contexto técnico.

### 2.8 Alimentos

**Visual cues:** macro frescor, food styling profissional, pingos de água, vapor, texturas apetitosas.

**Palette suggestions:** food-natural tones, contrast com louça branca/madeira, vibrant for snacks/candy.

**Lighting:** soft sidelight para destacar textura, golden warmth para conforto, fresh cool light para frescor.

**Scenario archetypes:** flat-lay de mesa, prato montado, momento de consumo, ingrediente em destaque, embalagem aberta.

**Persona archetypes that work:** Lifestyle Seeker (foodie), Worried Parent (saudável), Pragmático (preço-qualidade).

**Copy angle ideas:** sabor intenso, ingrediente premium, ocasião perfeita, sem conservantes/artificial.

**Avoid:** comida com aparência seca/sem-graça, lighting apagado, copy genérico ("o melhor sabor").

### 2.9 Esportes

**Visual cues:** action shot, sweat/movimento, performance, ambient outdoor/gym.

**Palette suggestions:** energetic primaries, neon accents, athletic black/white, sunset orange.

**Lighting:** hard outdoor sunlight, dramatic gym spots, golden hour for outdoor lifestyle.

**Scenario archetypes:** atleta em ação, treino real, equipamento em uso, close-up de detalhe técnico.

**Persona archetypes that work:** Pragmático (performance), Lifestyle Seeker (estilo athletic), Skeptical (durability/comfort).

**Copy angle ideas:** performance mensurável, conforto durante uso intenso, recomendado por atletas, tecnologia explicada.

**Avoid:** modelos parados em poses comerciais, ambientes não-esportivos, copy puramente moda sem performance.

### 2.10 Saúde / Beleza

**Visual cues:** clinical-meets-lifestyle, ingredient hero, before/after sutil (sempre dentro das normas), confiança.

**Palette suggestions:** clean whites, soft blues/greens (saúde), warm naturals (beleza), accent color por linha.

**Lighting:** soft beauty lighting, clean clinical even light, golden warmth para lifestyle.

**Scenario archetypes:** uso em casa, ingrediente flat-lay, cápsula/frasco macro, lifestyle de bem-estar.

**Persona archetypes that work:** Skeptical (efficacy + safety), Worried Parent, Pragmático (custo-benefício).

**Copy angle ideas:** ingrediente ativo, recomendação profissional, certificação ANVISA, resultado realista.

**Avoid:** promessas exageradas em copy, before/after enganoso, claims médicos não permitidos.

### 2.11 Outros (fallback)

Use when no other category fits cleanly.

**Approach:** lean entirely on Phase 2 persona analysis and visual DNA from user photos. Build composition, lighting, and scenario from the user's product photos and the reviews' verbatim language. When in doubt, prioritize:

- Clarity of what the product IS (utility shot)
- Persona reflection (the buyer sees themselves)
- One strong objection killer per prompt

**Lighting:** pick from `visual-quality-guide.md` Section 5, different from previous prompts.

**Scenario:** real-use context based on listing description and reviews.

**Persona default:** map from Phase 2; no archetype shortcut.

## 3. Worked Example

A complete worked example showing how Base + Modifier + Persona + Copy assemble into the final JSON prompt that gets fed to the image generation tool.

**Illustrative only:** this example shows the assembly logic, not a template. NEVER copy its camera, text layout or lighting; pick those from `visual-quality-guide.md` Section 5 for each prompt.

**Inputs:**
- Category: Eletrônicos
- Persona: O Pragmático ("quer specs e prova de valor")
- Listing specs: 30h battery; 10-minute charge gives 3h of playback
- Visual DNA from user photos: matte black brushed aluminum, charcoal accents, USB-C port at the front edge
- Layout archetype: Number spotlight (from `visual-quality-guide.md` Section 5)
- Visual copy intent: headline "Bateria de 30h", secondary "Toca o dia inteiro sem recarga", number boxes for battery and charge time, leader line to the USB-C port

**Assembled JSON prompt:**

```json
{
  "composicao": {
    "cenario": "Commuter train window seat at morning, city blurred outside, backpack and travel mug on the seat beside",
    "sujeito": "28-year-old man with medium brown skin, short curly black hair, relaxed posture, headphones on his ears, looking out the window",
    "detalhe_produto": "Matte black brushed aluminum housing with subtle texture, charcoal accents, USB-C port visible at front edge, referencing the user's product photos for product identity only (materials, colors, details), not for framing",
    "estado_produto": "In use, worn on the head, with the USB-C port facing the camera",
    "props_cena": "Backpack with a zipper pocket open, steel travel mug, phone on the knee showing a music player",
    "camera": "Low-angle 3/4 from the aisle, 35mm, focus on the ear cup, shallow depth of field"
  },
  "direcao_de_arte": {
    "iluminacao": "Hard morning sunlight through the train window from the right, crisp shadows, warm 4800K, soft fill from the interior",
    "paleta_cores": "Charcoal and matte black of the product, warm morning tones, navy accents from the backpack",
    "estilo_visual": "Lifestyle tech advertising, photorealistic, sharp focus, depth of field, high detail"
  },
  "elementos_visual_copy": {
    "texto_principal": "Bateria de 30h",
    "texto_secundario": "Toca o dia inteiro sem recarga",
    "posicao_texto": "Vertical column on the left third, over the blurred window area, never over the product",
    "estilo_texto": "Headline in heavy sans-serif white with '30h' in bright yellow; secondary in regular sans-serif white",
    "modulos_info": [
      "Number box, filled yellow with black text: '30h' / 'de bateria', left column below the secondary text",
      "Number box, outlined white: '10 min' / 'de carga = 3h de som', next to the first box",
      "Leader line: thin white line from the second box to the USB-C port on the ear cup"
    ],
    "grafismo": "Thin white divider line between headline and number boxes",
    "selo": null
  },
  "formato": "1:1"
}
```

Note how every Base Pattern slot is populated, the scene comes from a real use occasion (commuting) instead of the first category archetype, the layout follows one archetype with a two-level headline, 2 number boxes, a leader line and story props, the Pragmático persona shapes the headline angle (concrete spec → benefit), the Visual DNA from the user photos anchors `composicao.detalhe_produto` and `direcao_de_arte.paleta_cores`, and the visual copy follows the rules in `output-structures.md` Section 2 (no prices, allowed offer terms only). The JSON object as-is becomes the prompt fed to the image generation tool.
