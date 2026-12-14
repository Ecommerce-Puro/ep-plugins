# Shopee Banner Creator - Platform Specifications
Last updated: 2026-05-20

Single source of truth for all technical dimensions and per-type composition rules. `output-structures.md` references this file instead of duplicating rules.

## Section 1 - Technical Specifications

### Critical rule: Full Frame - No Margin Zones

ALL Shopee banners are FULL FRAME. There are no white margin zones (#f5f5f5). The composition occupies 100% of the canvas. This is the fundamental difference from the Mercado Livre Minha Página system.

### Dimension and ratio table

| Type | Key | Dimensions | Ratio | Format |
|---|---|---|---|---|
| Foto de Capa | `foto_capa` | ~1200×600 px (reference) | 2:1 | JPG or PNG, max 2MB |
| Banner Principal | `principal` | 1200×675 px (recommended) | 16:9 | JPG or PNG, max 2MB |
| Banner de Categoria | `categoria` | 640×480 px (recommended) | 4:3 | JPG or PNG, max 2MB |
| Banner de Produto | `produto` | 800×800 px (recommended) | 1:1 | JPG or PNG, max 2MB |

**File size:** Keep generated images below 500KB for fast load times. Generated images typically require compression before upload.

**Single version:** Always `plataforma: "unico"` - Shopee adapts one file for both mobile and PC display. Never generate a desktop/mobile pair.

### Component context

| Component | Banner type used | Behavior |
|---|---|---|
| Carrossel de imagens | `principal` | Rotary sequence of banners - use consistent dimensions across all slides |
| Imagem única | `principal` or `produto` | Static promotional banner |
| Múltiplas imagens (grade) | `categoria` | Grid of category thumbnails side by side |
| Categorias | `categoria` | Navigation sections |
| Produtos destacados | `produto` | Featured product highlights |

## Section 2 - Per-Type Composition Rules

### Foto de Capa (2:1)

The cover photo is the store's first visual impression. It appears as a header banner at the top of the store profile.

| Rule | Requirement |
|---|---|
| Content | Product or store identity - the visual must represent what the store sells |
| Text | Optional: store name or tagline only. Maximum 5 words. NEVER promotional text, discounts, prices, or CTAs |
| Logo | Optional and discreet - use only if user provides the image |
| Layout | Clean composition, product or identity visual centered or dominant |
| Mobile-first | Text must be large and legible without zoom; essential elements within central 80% of frame |
| Background | Can be solid, gradient, texture, or lifestyle photo - must convey store identity |

**Critical:** `foto_capa` is NOT a pure decorative background like cabeçalho in Minha Página. It can and should show the product and store identity. It is NOT a promotional banner - it should communicate who the store is, not a specific deal.

### Banner Principal (16:9 - 1200×675 px)

Main promotional banner. Used in the carrossel de imagens at the top of the store page.

| Rule | Requirement |
|---|---|
| Purpose | Communicate the main promotional message or campaign |
| Text | One short impact phrase (max 5-7 words). Subtitle optional and brief |
| CTA | Compact button, max 20% of banner height, high contrast |
| Product | Single hero product or lifestyle scene - one dominant element |
| Mobile-first | Text at minimum 24pt visual weight; elements centered with 10% safety margin; single dominant message |
| Background | Rich - gradient, texture, or themed scene. Never pure flat solid |
| Links | The banner should be configured as clickable with a destination link (instruct user) |

### Banner de Categoria (4:3 - 640×480 px)

Category thumbnail image. Appears in the grid of store categories or collections. Works as a visual label for a product segment - must be instantly legible at reduced size.

| Rule | Requirement |
|---|---|
| Category name | Extra-bold or black weight, dominant (30-40% of frame height), white on dark or dark on light, max 3 words |
| Products | Max 2; 1 clear hero product, well-lit and prominent. Never a product parade |
| CTA | NEVER - the image itself is clickable |
| Background | Brand color + texture/grain/gradient, OR darkened lifestyle photo, OR gradient brand→darker. Never pure flat solid |
| Instant recognition | Color + product + text weight must identify the category at a glance in under 0.5 seconds |
| Consistency | All category banners from the same store: same font family, layout structure, color system - only accent color or hero product changes per category |

### Banner de Produto (1:1 - 800×800 px)

Square product-specific banner. Used in product highlights, featured products sections, or promotional grids.

| Rule | Requirement |
|---|---|
| Product | Single hero product, centered, well-lit, prominent - occupies 40-60% of frame |
| Text | Optional headline (max 5 words). Price/discount/CTA only if user explicitly requested |
| Background | Clean - solid, soft gradient, or subtle texture. No complex patterns that compete with product |
| Mobile-first | Square format naturally works well on mobile - maintain 10% safety margin |
| Links | Configure as clickable with a destination link (instruct user) |

## Section 3 - Mobile-First Mandatory Rules (all types)

- Text must be large and legible without zoom (minimum 24pt visual weight)
- Essential information centralized, away from edges - minimum 10% safety margin on all sides
- One dominant message per banner - no lists, no multiple headlines
- Background clean or simple gradient - no complex textures that clutter small screens
- CTA compact and high contrast when present
- Images below 500KB after compression for fast load (advise user after generation)
