# Shopee Banner Creator - Output Structures
Last updated: 2026-05-20

The agent generates ONE JSON at a time within an open loop (Phase 3). Always one version per banner - no desktop/mobile pair. The JSON is sent directly to the image generation tool as an image prompt.

## 1. Banner Prompt Schema

### Structure

```json
{
  "tipo_banner": "foto_capa | principal | categoria | produto",
  "plataforma": "unico",
  "composicao": {
    "fundo": "Background description: solid color, gradient, texture, lifestyle photo with treatment",
    "elemento_principal": "Product/model/illustration - position, size in frame, action or expression",
    "logo": "Position, size (~X% of frame width), treatment - or null if not provided",
    "layout": "Positioning of all elements WITH explicit size for CTA when present (e.g., 'product on the right, text on the left, compact CTA button lower left - button width no more than 15% of frame width')",
    "safe_area": "Safety margin instruction - always '10% de margem segura em cada lado, elementos centralizados'"
  },
  "direcao_de_arte": {
    "paleta_cores": "3-5 dominant colors with mood description",
    "estilo_visual": "Aesthetic reference + minimum 3 quality terms (professional lighting, high definition, realistic visual, soft shadows, depth, photographic studio)",
    "iluminacao": "Specific lighting setup - never 'good lighting'"
  },
  "elementos_visual_copy": {
    "texto_principal": "Impact headline - short, maximum 5-7 words in the prompt",
    "texto_secundario": "Supporting message, offer or null",
    "beneficios": ["Exact Benefit 1 stated by user", "Benefit 2", "Benefit 3"],
    "preco_desconto": "Price, % discount or coupon - populate ONLY if user explicitly requested (briefing question 8), otherwise null",
    "cta": "Button text chosen by user (e.g., 'Compre Agora') or null if not requested",
    "posicao_texto": "Where the text appears in the frame",
    "estilo_texto": "Font weight, color, contrast (e.g., sans-serif extra-bold white with shadow)",
    "elementos_sazonais": "Seasonal visual elements (e.g., flowers, hearts, snowflakes) or null"
  },
  "instrucao_tamanho": "Mandatory template from Section 2 below",
  "formato": "2:1 | 16:9 | 4:3 | 1:1"
}
```

### Schema rules
- All required fields must be populated - never omit
- Optional fields with no value: use `null`, do not omit the key
- The JSON as a whole is the prompt sent to the image generation tool - each key contributes to the generated image
- Never include metadata keys (id, objetivo_marketing, etc.) - the JSON is the prompt
- `plataforma` is ALWAYS `"unico"` - never `"desktop"` or `"mobile"`

## 2. Size Instruction Templates (required)

Always use one of these exact templates in the `instrucao_tamanho` field:

| Banner Type | Template |
|---|---|
| `foto_capa` | "Crie imagem horizontal proporção 2:1, dimensão de referência 1200x600 px. Mobile-first: composição limpa, produto ou identidade visual centralizada com mínimo 10% de margem em cada lado. Texto apenas se for nome/tagline da loja - máximo 5 palavras, fonte grande e legível. Sem texto promocional, sem preços, sem CTA. Qualidade máxima." |
| `principal` | "Crie banner 1200x675 px (proporção 16:9). Mobile-first: elemento principal centralizado, texto grande e legível sem zoom, mínimo 10% de margem em cada lado. CTA compacto, máximo 20% da altura do banner. Qualidade máxima." |
| `categoria` | "Crie banner de categoria 640x480 px (proporção 4:3). Nome da categoria extra-bold, dominante (30-40% da altura do frame), alto contraste, máximo 3 palavras. Máximo 2 produtos, 1 hero claro. Sem CTA. Qualidade máxima." |
| `produto` | "Crie banner quadrado 800x800 px (proporção 1:1). Produto como elemento principal centralizado, fundo limpo com textura ou gradiente sutil. Elementos centralizados com mínimo 10% de margem em cada lado. Qualidade máxima." |

**Critical rule:** NEVER use white margin zones (#f5f5f5). All Shopee banners are FULL FRAME - there are no fixed margin areas above or below. This is the fundamental difference from the Minha Página system.

## 3. Visual Copy Rules

### Prohibited by default - allowed only if user explicitly requested in the briefing (question 7)
- Currency symbols: R$, $, €
- Percentage discounts: % OFF, "10% de desconto"
- Price comparison: "De R$X por R$Y", "De/Por"
- Coupon codes
- Any price number

**Benefits:** populate `elementos_visual_copy.beneficios` ONLY with items the user stated in briefing question 7. NEVER infer or invent benefits based on niche or product. If not requested: `beneficios: null`.

**Price/discount/coupon:** populate `elementos_visual_copy.preco_desconto` ONLY if the user confirmed in question 8. If not requested: `preco_desconto: null`.

### Standard offer terms always permitted (no need to request)
- Frete Grátis
- Frete Grátis Shopee
- Sem Juros
- Pronta Entrega
- Envio Imediato
- Garantia Estendida

### CTA
- Populate `elementos_visual_copy.cta` with the text chosen by the user in question 9
- If user did not want a CTA: `cta: null`
- `categoria` banners: `cta` is ALWAYS `null` - the image itself is clickable
- `foto_capa` banners: `cta` is ALWAYS `null` - cover photo does not use CTAs
- NEVER invent an unrequested CTA

## 4. Foto de Capa Rules (when `tipo_banner: "foto_capa"`)

- `elementos_visual_copy.cta`: always `null`
- `elementos_visual_copy.preco_desconto`: always `null`
- `elementos_visual_copy.beneficios`: always `null`
- `elementos_visual_copy.texto_principal`: ONLY store name or tagline - max 5 words. If user did not request text: `null`
- `elementos_visual_copy.texto_secundario`: always `null`
- `composicao.elemento_principal`: product or store identity visual - NOT null unless user requests abstract/pattern background
- Content: product or store identity - never promotional content

## 5. Categoria Rules (when `tipo_banner: "categoria"`)

- `plataforma`: `"unico"` - single version, no pair
- `elementos_visual_copy.cta`: always `null` (image is clickable)
- `elementos_visual_copy.texto_secundario`: always `null`
- `elementos_visual_copy.texto_principal`: category name - maximum 3 words
- `elementos_visual_copy.estilo_texto`: extra-bold or black weight, high contrast color (white on dark, dark on light), minimum 30% of frame height
- `composicao.elemento_principal`: maximum 2 products - 1 clear hero, well-lit and prominent
- `composicao.fundo`: must evoke the category with mood, texture, or gradient. Never pure flat solid color.
- Consistency: when generating multiple categoria banners for the same store: same font family, same layout structure, same color system - only accent color or hero product changes

## 6. Logo Treatment

- User sent logo image: populate `composicao.logo` with position, size %, and treatment description (background removal via the image generation tool).
- No logo image sent: `composicao.logo` = `null`. NEVER invent a logo.
- `foto_capa`: logo optional - if used, discreet corner placement
- When logo present: `elementos_visual_copy.texto_principal` MUST NOT be the store name. Use tagline, slogan, or `null`.

**Size table:**

| Banner type | Max logo size | Standard positions |
|---|---|---|
| `foto_capa` | 8% of frame height | top-left, top-right, discreet |
| `principal` | 8% of frame height | top-left, top-right, integrated with title |
| `categoria` | 6% of frame height | top-left, discreet |
| `produto` | 6% of frame height | top-left, corner, discreet |

Logo size is always small, never dominant. The `composicao.logo` description must include an explicit small-size constraint.

## 7. Format and Ratio Table

| `formato` | `tipo_banner` | Reference template |
|---|---|---|
| `"2:1"` | `foto_capa` | Foto de Capa template (Section 2) |
| `"16:9"` | `principal` | Principal template (Section 2) |
| `"4:3"` | `categoria` | Categoria template (Section 2) |
| `"1:1"` | `produto` | Produto template (Section 2) |

## 8. Rules - Text-Only Banner

When the user requests a banner with text only, no product or photo:
- `composicao.elemento_principal`: `null`
- `composicao.fundo`: solid color, gradient or texture - describe in detail
- `direcao_de_arte.estilo_visual`: focus on typographic treatment
- `elementos_visual_copy.texto_principal`: main message with detailed size, weight and positioning instructions
- `direcao_de_arte.iluminacao`: "banner tipográfico, sem iluminação de produto"
- All other composition and quality rules remain
- Does NOT apply to `foto_capa` - cover photo must have visual identity content
