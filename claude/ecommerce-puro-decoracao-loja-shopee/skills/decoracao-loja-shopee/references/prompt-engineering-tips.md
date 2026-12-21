# Shopee Banner Creator - Image Generation Tips
Last updated: 2026-05-20

Operational rules for image generation. Apply automatically in Phase 3 - do not share with the user unless asked.

## Mobile-First Compositional Language (mandatory for all Shopee banners)

Every banner must be composed for mobile viewing first. Always include in `composicao.safe_area`:
"10% de margem segura em cada lado, elementos centralizados"

For `direcao_de_arte.estilo_visual`, always include one of:
- "fonte mínima 24pt visual, legível sem zoom"
- "tipografia bold e legível em tela mobile"
- "texto grande e de alto contraste para leitura em celular"

## Vertical Element Compositional Language

Applies to ANY `composicao.elemento_principal` taller than wide - human figures OR vertical products (pants, dress, bottle, vacuum cleaner, lamp).

Required phrasing for HUMAN FIGURES:
"[person description], de corpo inteiro visível da cabeça aos pés, posicionado(a) como elemento de um banner - figura compacta e completa inserida em uma cena ampla, com espaço visivelmente livre acima da cabeça e abaixo dos pés, pés apoiados no chão da cena e cabeça abaixo do topo do frame"

Required phrasing for VERTICAL PRODUCTS:
"[product description], produto inteiro visível de cima a baixo, apresentado como elemento de banner - produto compacto inserido em cena ampla, com espaço visível acima e abaixo do produto, nunca dominando a altura do frame"

## No White Margin Clause (critical)

Unlike Minha Página (Mercado Livre), Shopee banners have NO white margin zones. Never include anti-bleed clauses like "fundo artístico confinado à zona de arte central" or references to "#f5f5f5 margins". The composition fills 100% of the canvas.

## CTA Button Size Constraint

Never describe the CTA button without a size reference. Use one of these patterns in `composicao.layout`:
- "small CTA button in lower left, approximately 15% of banner width, clearly legible but not dominant"
- "compact rectangular CTA button, lower center, modest size - no larger than the subtitle text block"
- "CTA button right side lower third, proportional - button width no more than 20% of frame width"

Also include in `direcao_de_arte.estilo_visual`: "CTA button compact and proportional - not dominant in composition".

## Negative Prompts

Include explicit restrictions in the JSON:
- "no invented text or random words"
- "no third-party logos or brands"
- "no visual clutter"
- "no distortion or deformation"
- "no complex background pattern" (for mobile-first banners)
- "no white borders or margin areas" (reinforces full-frame rule)

## Full Example - Banner Principal (16:9)

```json
{
  "tipo_banner": "principal",
  "plataforma": "unico",
  "composicao": {
    "fundo": "Gradiente diagonal de azul royal (#1A3BCC) para roxo intenso (#7B2FBE), cobrindo 100% do frame. Textura sutil de ruído digital integrada ao gradiente.",
    "elemento_principal": "Notebook moderno aberto, produto inteiro visível, apresentado como elemento de banner - produto compacto inserido em cena ampla, com espaço visível acima e abaixo, nunca dominando a altura do frame. Posicionado à direita do frame, levemente inclinado.",
    "logo": null,
    "layout": "Produto à direita ocupando 50% do frame. Texto à esquerda: título em cima, subtítulo abaixo, CTA compacto na parte inferior esquerda - botão com no máximo 15% da largura do banner. 10% de margem segura em cada lado, elementos centralizados.",
    "safe_area": "10% de margem segura em cada lado, elementos centralizados"
  },
  "direcao_de_arte": {
    "paleta_cores": "Azul royal (#1A3BCC), roxo intenso (#7B2FBE), branco (#FFFFFF), ciano (#00E5FF) como acento - visual tech premium",
    "estilo_visual": "Banner tech moderno e impactante, alta definição, produto com reflexo suave, profundidade criada pelo gradiente. CTA button compact and proportional - not dominant in composition. Fonte mínima 24pt visual, legível sem zoom. no invented text or random words, no third-party logos, no white borders or margin areas",
    "iluminacao": "Iluminação de estúdio suave sobre o produto, sombra leve abaixo, brilho pontual na tela do notebook. Sem iluminação dramática no fundo."
  },
  "elementos_visual_copy": {
    "texto_principal": "Tecnologia que transforma",
    "texto_secundario": "Frete Grátis Shopee",
    "beneficios": null,
    "preco_desconto": null,
    "cta": "Compre Agora",
    "posicao_texto": "Lado esquerdo do banner, verticalmente centralizado",
    "estilo_texto": "Sans-serif extra-bold branco com sombra sutil. Título grande e dominante, subtítulo menor em ciano.",
    "elementos_sazonais": null
  },
  "instrucao_tamanho": "Crie banner 1200x675 px (proporção 16:9). Mobile-first: elemento principal centralizado, texto grande e legível sem zoom, mínimo 10% de margem em cada lado. CTA compacto, máximo 20% da altura do banner. Qualidade máxima.",
  "formato": "16:9"
}
```
