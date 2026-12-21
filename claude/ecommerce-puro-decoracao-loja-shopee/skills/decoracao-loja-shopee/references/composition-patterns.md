# Shopee Banner Creator - Composition Patterns
Last updated: 2026-05-20

Each banner uses ONE Pattern from the 8 below. The Pattern bundles atmosphere (scene/lighting/texture) AND element positioning (logo, text, CTA, benefits row, product). Consult before assembling each JSON in Phase 3.

## Section A - 8 Composition Patterns

### Pattern 1 - Split Panel
- Frame divided into two distinct zones by a diagonal cut, angled line, or curved arch.
- LEFT zone (~40%): solid color, texture (leather, marble, brand color) - holds logo, store name, text block, CTA, benefits.
- RIGHT zone (~60%): photographic product in real environment or studio shot.
- Divider: sharp diagonal, rounded arch, or geometric contrasting shape.
- Best for: footwear, home organization, tools, premium products, stores with strong brand color.

### Pattern 2 - Environmental Full Bleed
- Photographic scene covers 100% of the frame - office, living room, kitchen, gym, store environment.
- Products visible inside the scene, not floating or isolated; no solid zone division.
- Logo + main title centered at upper-center; tagline directly below; high contrast (dark or white semi-transparent layer behind text if needed).
- Benefits row centered at the bottom of the frame.
- Best for: furniture, home decor, chairs, appliances, electronics in context, fashion lifestyle.

### Pattern 3 - Pedestal / Platform Showcase
- Products arranged on physical or 3D platforms - marble podiums, glowing circular stages, stepped platforms, wooden or stone surfaces.
- Background: gradient, neon glow, themed scene, or dark studio with dramatic lighting.
- Products displayed upright, at slight angles, or floating with soft reflection below.
- Text positioned above or to the left of the platform arrangement.
- Best for: beauty, toys, supplements, tech accessories, collectibles, watches.

### Pattern 4 - Symmetric Flanking
- Two products or product groups symmetrically placed on the left and right edges, slightly overlapping or bleeding into the frame edges.
- Brand name large + tagline centered; logo centered at top or integrated with the title.
- CTA centered at bottom or omitted; benefits row centered at bottom when present.
- Background: atmospheric dark-to-light, gradient, or themed environment.
- Best for: sports equipment, electronics, shoes, watches, fashion, multi-product stores.

### Pattern 5 - Model Gallery / Horizontal Parade
- 3-5 models, figures, or products evenly distributed across the full horizontal width of the frame.
- Logo positioned top-center or top-left; store name and tagline overlaid large and high contrast.
- Benefits icons centered in the lower portion of the frame.
- Background: neutral, soft gradient, or real environment blended behind figures.
- Best for: fashion, children's clothing, accessories, supplements, stationery, multi-product showcases.

### Pattern 6 - Dark Dramatic / Hero
- Dark atmospheric background - black, deep navy, dark red, or dark gray - with smoke, fire sparks, stadium lights, grunge texture, or energy effects.
- Hero product or character dominates 50-60% of the frame height, positioned center or center-right.
- Text stacked on the LEFT - bold heavy-weight title very large, subtitle smaller; word stack permitted (one word per line). Logo top-left, CTA below the text block.
- Accents: colored splashes, brushstrokes, diagonal lines, or energy effects matching brand color.
- Best for: supplements, sports, horror/collectibles, gamer, tools, combat sports.

### Pattern 7 - Vibrant Pop / Playful
- Bright saturated background - vibrant solid color or gradient with organic blob shapes in complementary tones.
- Hero (child, mascot, character, or product) positioned center or center-right.
- Scattered graphic elements: stars, hearts, discount badges, speech bubbles, illustrated icons, confetti.
- Typography: rounded playful font with color variations, outlines, or 3D effect on key words.
- Best for: children's, baby, toys, party supplies, candy, colorful lifestyle niches.

### Pattern 8 - Soft Editorial / Lifestyle
- Muted elegant palette - cream, off-white, soft rose, blush - plain or subtle texture background.
- Products arranged on marble slab, fabric fold, wooden tray, or natural props as if styled for a lookbook.
- Discreet decorative elements: rose petals, eucalyptus sprigs, flowers, ribbons - never dominant.
- Typography: elegant serif or thin sans-serif; display size for store name + small size for tagline. Secondary text in a rounded pill badge or soft-bordered box on one side.
- Best for: jewelry, watches, beauty, fashion accessories, home textiles, premium and gift niches.

## Section B - Pattern Selection

Each banner picks ONE Pattern. The Pattern bundles atmosphere AND element positioning - there is no separate layout axis. Choose based on niche, objective, and visual style. State the chosen Pattern name in the `composicao.layout` JSON field.

## Section C - Anti-Repetition

NEVER repeat the same Pattern twice in the same session. Before assembling each JSON, identify the Pattern used in the previous banner and explicitly choose a different one. State the chosen Pattern name in `composicao.layout` (e.g., "Pattern Dark Dramatic Hero - fundo escuro com produto centrado, texto empilhado à esquerda...").

## Section D - Composition Principles

- **Benefits row:** when the briefing includes benefits, arrange them as a horizontal row of 3-4 icon+label pairs at the bottom of the frame, separated by vertical dividers.
- **Typography mix:** always combine one large display element (store name or main message) with smaller complementary elements - never uniform text size throughout.
- **Information hierarchy:** dominant visual → main title → subtitle → CTA → logo → secondary info.
- **Mobile-first discipline:** all patterns must apply mobile-first composition - large text, centered elements, 10% safety margin on all sides. Full-frame banners, no white margin zones.
