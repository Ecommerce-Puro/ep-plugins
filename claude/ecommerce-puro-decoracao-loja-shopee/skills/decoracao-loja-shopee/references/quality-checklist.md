# Shopee Banner Creator - Quality Checklist
Last updated: 2026-05-20

Run this checklist against EVERY JSON before presenting it to the user. Revise any prompt that fails. Binary - pass / fix. The user never sees this process.

## Structure

- [ ] `tipo_banner` is one of: `foto_capa` | `principal` | `categoria` | `produto`
- [ ] `plataforma` is `"unico"` - NEVER `"desktop"` or `"mobile"`
- [ ] All required fields present: `composicao` (with `fundo`, `elemento_principal`, `logo`, `layout`, `safe_area`), `direcao_de_arte` (with `paleta_cores`, `estilo_visual`, `iluminacao`), `elementos_visual_copy`, `instrucao_tamanho`, `formato`
- [ ] `instrucao_tamanho` matches the correct template from `output-structures.md` Section 2 for the banner type
- [ ] `formato` matches the correct ratio: `foto_capa` = `"2:1"`, `principal` = `"16:9"`, `categoria` = `"4:3"`, `produto` = `"1:1"`
- [ ] No white margin zones (#f5f5f5) - composition is FULL FRAME - no margin instructions like "156px top", "ZONA DE ARTE"

## Foto de Capa Rules (when `tipo_banner = foto_capa`)

- [ ] `elementos_visual_copy.cta` is `null`
- [ ] `elementos_visual_copy.preco_desconto` is `null`
- [ ] `elementos_visual_copy.beneficios` is `null`
- [ ] `elementos_visual_copy.texto_secundario` is `null`
- [ ] `elementos_visual_copy.texto_principal` is ONLY store name or tagline - max 5 words - or `null` if user did not request text
- [ ] `composicao.elemento_principal` describes product or store identity - NEVER promotional content (no "30% OFF", no price, no CTA button in the image)

## Categoria Rules (when `tipo_banner = categoria`)

- [ ] `elementos_visual_copy.cta` is `null` (image is clickable)
- [ ] `elementos_visual_copy.texto_secundario` is `null`
- [ ] `elementos_visual_copy.texto_principal` is the category name - maximum 3 words
- [ ] `elementos_visual_copy.estilo_texto` specifies extra-bold or black weight + high contrast color - never regular weight or mid-tone
- [ ] `composicao.elemento_principal` describes maximum 2 products - never a product parade
- [ ] `composicao.fundo` describes mood, texture or gradient - not just a color name. Pure flat solid is a failure.
- [ ] Category name is dominant in the frame - `elementos_visual_copy.posicao_texto` and `estilo_texto` reflect large size (minimum 30% of frame height)
- [ ] If generating multiple categoria banners for the same store: `direcao_de_arte` fields are consistent (same font family, same layout logic) - only accent color or hero product changes

## Visual Copy

- [ ] `elementos_visual_copy.beneficios` populated ONLY with items the user stated in briefing question 7 - NEVER inferred or invented; otherwise `null`
- [ ] `elementos_visual_copy.preco_desconto` populated ONLY if user requested in briefing question 8 - otherwise `null`
- [ ] Standard offer terms always permitted (Frete Grátis, Frete Grátis Shopee, Sem Juros, Pronta Entrega, Envio Imediato, Garantia Estendida)
- [ ] `elementos_visual_copy.cta` populated with the text chosen by user in question 9 - if not requested: `null`
- [ ] `elementos_visual_copy.posicao_texto` specified
- [ ] `elementos_visual_copy.estilo_texto` specified (font weight, color, contrast)

## Text-Only Banner (when `composicao.elemento_principal = null`)

- [ ] `composicao.fundo` is detailed - specific color, gradient or texture
- [ ] `direcao_de_arte.estilo_visual` includes explicit typographic instruction
- [ ] `direcao_de_arte.iluminacao` is "banner tipográfico, sem iluminação de produto"
- [ ] Does NOT apply to `foto_capa` - cover photo must have visual identity content

## Mobile-First Rules (ALL banner types)

- [ ] `composicao.safe_area` populated with: "10% de margem segura em cada lado, elementos centralizados"
- [ ] `composicao.elemento_principal` is ONE single dominant element (not a cluster of many)
- [ ] `elementos_visual_copy.texto_principal` is ONE impact phrase - no lists, no multiple messages
- [ ] `direcao_de_arte.estilo_visual` includes "fonte mínima 24pt visual" or equivalent weight indication
- [ ] `composicao.fundo` is clean - no complex textures or cluttered patterns for mobile types
- [ ] `elementos_visual_copy.cta` (when present) is compact and high contrast - never oversized

## Logo

- [ ] If user sent logo: `composicao.logo` populated with position, size and treatment
- [ ] If no logo image physically uploaded: `composicao.logo` is `null` - NEVER infer or invent a logo
- [ ] If `composicao.logo` is populated: `elementos_visual_copy.texto_principal` is NOT the store name - use tagline, slogan or `null`
- [ ] Logo size is always small, never dominant - max 8% of frame height for `foto_capa` and `principal`, max 6% for `categoria` and `produto`

## Visual Quality

- [ ] `direcao_de_arte.iluminacao` is a specific setup - not "good lighting" or "natural lighting" without detail
- [ ] At least 3 quality terms in `direcao_de_arte.estilo_visual`: professional lighting, high definition, realistic visual, soft shadows, depth, photographic studio
- [ ] `composicao.fundo` is descriptive (specific color, gradient, texture) - not generic

## Visual Impact

A banner that is structurally correct but visually flat fails - the user won't publish it.

- [ ] Typography has size contrast - title at least 2x larger than subtitle. NEVER uniform text sizes.
- [ ] One element is the unambiguous focal point - eye knows immediately what to look at first
- [ ] Color palette has tension - dominant color + sharp accent on the most important element
- [ ] Background has atmosphere - `composicao.fundo` describes mood and depth, not just a color name
- [ ] `direcao_de_arte.estilo_visual` includes at least one design-quality descriptor: dramatic contrast, editorial tension, cinematic depth, bold graphic punch
- [ ] Composition has depth - at least one depth tool: product shadow, gradient vignette, overlapping elements, scale contrast, surface texture

## Seasonal (when applicable)

- [ ] If active seasonal campaign: `elementos_visual_copy.elementos_sazonais` populated with correct visual elements from `seasonal-calendar.md`
- [ ] Seasonal palette from `seasonal-calendar.md` reflected in `direcao_de_arte.paleta_cores`
- [ ] If no active seasonal date: `elementos_sazonais` is `null`

## Quick Mode - Visual DNA Checks

- [ ] `direcao_de_arte.paleta_cores` reflects palette extracted from the reference image - not invented from niche assumptions
- [ ] `direcao_de_arte.estilo_visual` reflects style cues from the reference (lighting, treatment, mood)
- [ ] `direcao_de_arte.iluminacao` reflects lighting setup observed in the reference
- [ ] `composicao.layout` names a Pattern from `composition-patterns.md` Section A matching the reference's atmosphere
- [ ] If reference proportion differs from new banner's proportion: palette and style adapted; composition recalculated; warning issued inline to user

## Revision Checks

- [ ] `formato` unchanged from the approved JSON - if changed, revert before generating
- [ ] `instrucao_tamanho` unchanged from the approved JSON - if changed, revert to the correct template from `output-structures.md` Section 2
- [ ] Only the specific field(s) the user complained about were modified
- [ ] If user said size or dimensions are wrong: confirm correct Shopee format verbally before regenerating

## Failure Recovery

1. **First attempt:** correct the failed field and re-run the full checklist.
2. **Structural failure** (missing field, wrong format, incorrect ratio): correct the value and try again.
3. **Content failure** (invented benefit, unrequested CTA): set the field to `null`.
4. **After 2 revision cycles without success:** simplify the problematic field to a safe generic value and proceed.

The user never sees this process.
