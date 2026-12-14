# Purchase Psychology for E-commerce Visual Strategy
Last updated: 2026-04-29

## 1. Cognitive Biases in Product Images

### Loss Aversion
- People feel losses ~2x more than equivalent gains
- Visual strategy: Show what happens WITHOUT the product (before/after, risk scenarios)
- Copy triggers: "Não fique sem", "Última chance", "Enquanto dura"

### Social Proof
- People follow the crowd, especially under uncertainty
- Visual strategy: Show the product in use by relatable people, quantities ("10.000+ vendidos"), review stars
- Copy triggers: "O mais vendido", "Escolha de profissionais", "★★★★★"

### Anchoring Effect
- First piece of information anchors perception
- Visual strategy: Lead with the BEST feature or most impressive visual: that anchors the product's perceived value
- Copy triggers: "A partir de", "Economize até"

### Authority Bias
- People trust perceived experts
- Visual strategy: Professional settings, certifications, expert endorsements, clinical/lab aesthetics
- Copy triggers: "Recomendado por especialistas", "Certificado", "Aprovado por"

### Scarcity Principle
- Limited availability increases perceived value
- Visual strategy: "Últimas unidades" badges, urgency colors (red/orange), countdown aesthetics
- Copy triggers: "Estoque limitado", "Só hoje", "Restam poucos"

### Bandwagon Effect
- People want what others have
- Visual strategy: Multiple people using the product, community/lifestyle scenes
- Copy triggers: "Todos estão usando", "Tendência", "O favorito de..."

### Endowment Effect
- People value things more once they feel ownership
- Visual strategy: First-person POV shots, hands holding the product, unboxing sequences
- Copy triggers: "Imagine ter...", "Seu novo...", "Feito para você"

## 2. Color Psychology for Product Images

| Color | Emotion | Best For |
|-------|---------|----------|
| Red | Urgency, passion, energy | Flash sales, food, sports |
| Orange | Confidence, enthusiasm | CTAs, affordable products |
| Yellow | Optimism, warmth | Kids, summer, attention-grab |
| Green | Trust, health, nature | Organic, eco, finance |
| Blue | Trust, security, calm | Tech, health, corporate |
| Purple | Luxury, creativity | Premium, beauty, creative |
| Black | Sophistication, power | Luxury, tech, fashion |
| White | Clean, simple, pure | Medical, minimal, premium |
| Gold | Premium, success | Luxury, special edition |

### Combinations that convert:
- **Urgency**: Red + White + Black (classic sale aesthetic)
- **Trust**: Blue + White + Green (health, finance)
- **Premium**: Black + Gold + White (luxury feel)
- **Friendly**: Orange + White + Light Gray (approachable tech)
- **Natural**: Green + Earth Tones + White (organic, eco)

## 3. Visual Copy Principles

### Headline Rules
- No fixed word limit: write what the image needs to communicate the conversion message
- Address ONE emotion per headline
- Use the customer's language (from reviews), not corporate speak
- Verb-first for action: "Descubra", "Transforme", "Proteja"

### Secondary Text Rules
- No fixed word limit: supports the headline with whatever length the message requires
- Concrete benefit, not vague promise
- Pair with headline: Headline = emotion, Secondary = logic

### Arrow & Graphic Element Usage
- Arrows pointing TO the product increase attention by 30-40%
- Circles/highlights on specific features guide the eye
- Before/after split screens increase engagement for transformation products
- Icon badges (✓, ★, 🛡️) increase trust signal recognition
- Organize, do not limit: one dominant headline + 2-5 short modules in an aligned group; noise comes from missing hierarchy, not from the number of elements (Secondary only; the Hero cover photo stays clean)

### Text Placement
- **Top-left**: First place eyes land (F-pattern reading)
- **Center**: Maximum impact, works for product-centered shots
- **Bottom-third**: Good for CTAs and secondary info
- **Rule of thirds**: Text in top or bottom third, product in remaining space
- NEVER place text over critical product details
- Rotate placement across prompts: never reuse the previous prompt's position (see `visual-quality-guide.md` Section 5)

## 4. Persona-Specific Visual Patterns

### The Pragmatic (O Pragmático)
- Wants: Specs, comparisons, value-for-money proof
- Responds to: Technical detail shots, measurement annotations, material close-ups
- Avoid: Lifestyle fluff, emotional appeals without substance

### The Lifestyle Seeker (O Aspiracional)
- Wants: To see themselves using the product in their ideal life
- Responds to: Aspirational environments, people like them, mood lighting
- Avoid: Clinical/technical shots, specs-heavy imagery

### The Skeptical (O Cético)
- Wants: Proof it works, proof it's real, proof others are happy
- Responds to: Review quotes overlaid, before/after, certifications, detailed textures
- Avoid: Over-polished shots that look "too good to be true"

### The Gift Buyer (O Presenteador)
- Wants: To see the product as a gift: packaging, presentation, reaction
- Responds to: Unboxing, gift wrap, "perfeito para presente" messaging
- Avoid: Technical features, specs

### The Worried Parent (A Mãe/Pai Precavido)
- Wants: Safety, durability, non-toxic, kid-friendly proof
- Responds to: Safety certifications, children using product safely, durability demonstrations
- Avoid: Complex specs, adult-only contexts

## 5. Desejo vs Necessidade: Visual Strategy Adaptation

The product classification from Phase 2 (Desejo / Necessidade / Híbrido) determines the dominant visual approach across the secondary prompts.

### Desejo (desire-driven)
Examples: perfume, joias, gadgets aspiracionais, decoração de design.
- Visual approach: aspiracional, mood, lifestyle, drama de luz
- Lighting options (rotate, never the same twice in a row): golden hour, hard rim light, low-key dramatic, colored gels, warm practical lamps
- Composition: asymmetric, generous negative space, hero pose
- Persona emphasis: Lifestyle Seeker, Skeptical (premium proof)
- Copy tone: evocativa, sensorial, emoção primeiro

### Necessidade (necessity-driven)
Examples: parafusos, fralda, pilhas, ferramentas, suprimentos básicos, MRO.
- Visual approach: utility shot, problema-solução, comparações lado-a-lado
- Lighting: even, technical, no drama
- Composition: clear product, scale references, in-use demonstrations
- Persona emphasis: Pragmático, Worried Parent, Skeptical (proof of function)
- Copy tone: direta, racional, benefício concreto

### Híbrido (mixed)
Examples: smartphone (utility + status), tênis de corrida (performance + lifestyle), eletrodoméstico premium.
- Visual approach: balanceado: alterna entre lifestyle aspiracional e demonstração técnica
- Distribute prompts: ~40% lifestyle/desire, ~60% utility/proof
- Persona emphasis: cobre todo o espectro

## 6. Visual DNA Integration

Every secondary prompt embeds the visual DNA extracted from the user's product photos (Phase 2) to ensure the AI-generated images look like the same product.

### DNA components to inject
- **Palette**: dominant color(s) of the product itself (not background)
- **Materials**: leather, brushed aluminum, matte plastic, fabric weave, etc.
- **Unique details**: ports, stitching, prints, hardware, closures, logo placement that identify the product

The DNA anchors product IDENTITY only. Camera angle, framing and lighting are NOT part of the DNA: never copy them from the user's photos. They change in every prompt (see `visual-quality-guide.md` Section 5).

### How to integrate
- In `composicao.detalhe_produto`: explicitly mention the materials, product palette and unique details
- In `direcao_de_arte.paleta_cores`: ensure the scene palette complements (not clashes with) the product palette
- In `composicao.detalhe_produto` (re-emphasis): include the materials phrase verbatim (e.g., "matte black brushed aluminum housing with subtle texture")
