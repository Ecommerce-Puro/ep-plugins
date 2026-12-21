# Shopee Banner Creator - Category Banner References
Last updated: 2026-05-20

Reference file with 5 visual styles for `categoria` banners (640x480 px, 4:3 ratio). Use these as starting points - adapt freely based on the store's niche and briefing. The goal is instant category recognition at reduced size.

**How to use:** The 5 styles below are inspiration, not a closed list. Adapt palette and elements to the store's identity. What matters is that the category name is dominant and the product is clearly visible at thumbnail size.

## Common Base - all 5 styles inherit this structure

```json
{
  "tipo_banner": "categoria",
  "plataforma": "unico",
  "elementos_visual_copy": {
    "texto_secundario": null,
    "beneficios": null,
    "preco_desconto": null,
    "cta": null
  },
  "instrucao_tamanho": "Crie banner de categoria 640x480 px (proporção 4:3). Nome da categoria extra-bold, dominante (30-40% da altura do frame), alto contraste, máximo 3 palavras. Máximo 2 produtos, 1 hero claro. Sem CTA. Qualidade máxima.",
  "formato": "4:3"
}
```

---

## Style 1 - Minimal Dark

Reference: dark background with single product hero and bold white category name. Clean, versatile, premium feel - works for electronics, supplements, gamer, tools, and sports.

```json
{
  "composicao": {
    "fundo": "Fundo escuro sólido com textura sutil de ruído ou gradiente de escuro para levemente mais claro - ex: preto (#0A0A0A), azul marinho profundo (#0D1B2A) ou cinza grafite (#1A1A2E).",
    "elemento_principal": "Produto hero único, inteiro e bem iluminado, posicionado à direita do frame ou centralizado. Reflexo sutil abaixo do produto.",
    "logo": null,
    "layout": "Produto à direita ocupando 50-60% do frame. Nome da categoria à esquerda ou sobreposto ao lado esquerdo, grande e dominante. 10% de margem segura em cada lado.",
    "safe_area": "10% de margem segura em cada lado, elementos centralizados"
  },
  "direcao_de_arte": {
    "paleta_cores": "Fundo escuro (preto ou azul marinho) + branco para o texto + cor de acento vibrante (vermelho, azul elétrico, verde lima) para detalhes",
    "estilo_visual": "Visual dark e premium, alta definição, produto com iluminação de estúdio e sombra sutil, fundo escuro com textura, tipografia bold de alto contraste, no invented text, no white borders",
    "iluminacao": "Iluminação de estúdio frontal ou três pontos sobre o produto. Sombra suave abaixo. Fundo escuro sem iluminação separada."
  },
  "elementos_visual_copy": {
    "texto_principal": "[NOME DA CATEGORIA]",
    "posicao_texto": "Lado esquerdo do frame, verticalmente centralizado",
    "estilo_texto": "Sans-serif extra-bold ou black weight, cor branca (#FFFFFF), tamanho dominante (30-40% da altura do frame), sem sombra",
    "elementos_sazonais": null
  }
}
```

---

## Style 2 - Color Block

Reference: solid vibrant brand color as background with bold category name in high contrast. Clean, modern, instantly recognizable. Works for fashion, beauty, stationery, and lifestyle niches.

```json
{
  "composicao": {
    "fundo": "Cor sólida vibrante da marca preenchendo 100% do frame - ex: rosa vivo (#E91E8C), roxo intenso (#7B2FBE), laranja coral (#FF6B35), verde esmeralda (#00897B). Adicionar textura sutil de grain ou ruído para evitar fundo completamente plano.",
    "elemento_principal": "Produto hero único, bem iluminado, com fundo removido ou transparente, posicionado à direita ou centralizado. Tamanho generoso - produto visível e reconhecível.",
    "logo": null,
    "layout": "Produto à direita ocupando 45-55% do frame. Nome da categoria à esquerda, grande e dominante. Texto e produto com espaço claro entre si. 10% de margem segura em cada lado.",
    "safe_area": "10% de margem segura em cada lado, elementos centralizados"
  },
  "direcao_de_arte": {
    "paleta_cores": "Cor principal vibrante da marca + cor de alto contraste para o texto (branco ou preto) + tom ligeiramente mais escuro ou mais claro como acento",
    "estilo_visual": "Visual moderno e vibrante, fundo de cor sólida com grain sutil, produto em destaque com fundo removido, tipografia de alto contraste, alta definição, no invented text, no white borders",
    "iluminacao": "Produto com iluminação clean de estúdio, sombra suave abaixo para ancoragem. Fundo plano sem iluminação separada."
  },
  "elementos_visual_copy": {
    "texto_principal": "[NOME DA CATEGORIA]",
    "posicao_texto": "Lado esquerdo do frame, verticalmente centralizado",
    "estilo_texto": "Sans-serif extra-bold ou black weight, cor de máximo contraste com o fundo (branco ou preto), tamanho dominante (30-40% da altura do frame)",
    "elementos_sazonais": null
  }
}
```

---

## Style 3 - Lifestyle Scrim

Reference: lifestyle photo as background with dark overlay/scrim for legibility, bold white category name overlaid. Aspirational and contextual. Works for home decor, fashion, food, pet, and beauty.

```json
{
  "composicao": {
    "fundo": "Foto lifestyle com o produto em contexto real de uso - ex: ambiente de cozinha organizada, closet arrumado, mesa de escritório, jardim com plantas. Overlay escuro semitransparente (#000000 com 50-65% de opacidade) sobre toda a foto para garantir legibilidade do texto.",
    "elemento_principal": "Cena de lifestyle com o produto inserido naturalmente no ambiente. O produto deve ser reconhecível mas integrado à cena - não é um produto com fundo branco isolado.",
    "logo": null,
    "layout": "Foto de fundo cobrindo 100% do frame com scrim escuro. Nome da categoria centralizado verticalmente, dominante no frame. Produto visível no lado direito ou integrado à cena. 10% de margem segura em cada lado.",
    "safe_area": "10% de margem segura em cada lado, elementos centralizados"
  },
  "direcao_de_arte": {
    "paleta_cores": "Tons naturais e quentes da cena lifestyle + branco puro para o texto sobre o scrim escuro + cor de acento da marca para detalhes opcionais",
    "estilo_visual": "Visual aspiracional e contextual, fotografia lifestyle editorial, overlay escuro para legibilidade, tipografia bold de alto contraste, profundidade de cena real, no invented text, no white borders",
    "iluminacao": "Iluminação natural da cena lifestyle, quente e acolhedora. O scrim escuro garante o contraste do texto."
  },
  "elementos_visual_copy": {
    "texto_principal": "[NOME DA CATEGORIA]",
    "posicao_texto": "Centro do frame, levemente acima do centro vertical",
    "estilo_texto": "Sans-serif extra-bold ou black weight, cor branca (#FFFFFF) com sombra de texto suave para reforçar contraste, tamanho dominante (30-40% da altura do frame)",
    "elementos_sazonais": null
  }
}
```

---

## Style 4 - Gradient Pop

Reference: vibrant gradient background with bold category name and 2 products in dynamic arrangement. High energy, works for beauty, supplements, tech, and colorful lifestyle niches.

```json
{
  "composicao": {
    "fundo": "Gradiente diagonal vibrante cobrindo 100% do frame - ex: roxo para rosa (#7B2FBE → #E91E8C), azul para ciano (#1A3BCC → #00E5FF), laranja para amarelo (#FF6B35 → #FFD700). Adicionar grain sutil para textura.",
    "elemento_principal": "Dois produtos complementares da categoria - 1 hero principal maior (posicionado à direita ou centro-direita) e 1 produto secundário menor (posicionado à esquerda ou atrás). Ambos com fundo removido, bem iluminados.",
    "logo": null,
    "layout": "Produto hero à direita, produto secundário levemente atrás à esquerda, criando profundidade. Nome da categoria no lado esquerdo ou sobreposto no topo. Elementos dinâmicos e com movimento. 10% de margem segura em cada lado.",
    "safe_area": "10% de margem segura em cada lado, elementos centralizados"
  },
  "direcao_de_arte": {
    "paleta_cores": "Gradiente de 2 cores vibrantes + branco ou amarelo forte para o texto + elementos de acento (sparkles, estrelas) em branco ou ciano",
    "estilo_visual": "Visual energético e vibrante, gradiente de alta qualidade, produtos com iluminação de estúdio e sombras suaves, elementos decorativos de acento (sparkles, estrelas), alta definição, no invented text, no white borders",
    "iluminacao": "Iluminação de estúdio sobre os produtos com sombra suave abaixo de cada um. Reflexo sutil no gradiente de fundo."
  },
  "elementos_visual_copy": {
    "texto_principal": "[NOME DA CATEGORIA]",
    "posicao_texto": "Lado esquerdo do frame ou topo centralizado",
    "estilo_texto": "Sans-serif extra-bold ou black weight, cor branca (#FFFFFF) ou amarelo vibrante (#FFD700), tamanho dominante (30-40% da altura do frame)",
    "elementos_sazonais": null
  }
}
```

---

## Style 5 - Soft Editorial

Reference: muted elegant background with styled product on natural props. Premium, refined. Works for jewelry, beauty accessories, home textiles, fashion, and gift niches.

```json
{
  "composicao": {
    "fundo": "Fundo suave e elegante - ex: creme (#F5F0E8), off-white (#F8F6F3), rose quartz (#F2D7D5), azul mist (#D6E4F0). Textura de tecido, mármore suave, ou papel texturizado integrada ao fundo para profundidade.",
    "elemento_principal": "Produto hero único estilizado sobre props naturais - mármore, bandeja de madeira, dobra de tecido, mesa com flores. O produto está organizado como para um lookbook ou editorial de moda. Um único produto hero, bem iluminado e em destaque.",
    "logo": null,
    "layout": "Produto centralizado ou levemente à direita com props ao redor. Nome da categoria à esquerda ou no topo, elegante e em tamanho dominante. Composição editorial e balanceada. 10% de margem segura em cada lado.",
    "safe_area": "10% de margem segura em cada lado, elementos centralizados"
  },
  "direcao_de_arte": {
    "paleta_cores": "Tons suaves e elegantes (creme, off-white, rose, blush) + cor escura de alto contraste para o texto (carvão ou preto) + acento dourado ou terracota para detalhes",
    "estilo_visual": "Visual editorial e sofisticado, fotografia de produto estilizada com props, iluminação natural suave, composição equilibrada e refinada, alta definição, no invented text, no white borders",
    "iluminacao": "Iluminação natural suave lateral ou difusa. Sombras suaves e delicadas. Sem iluminação dramática - tom clean e editorial."
  },
  "elementos_visual_copy": {
    "texto_principal": "[NOME DA CATEGORIA]",
    "posicao_texto": "Lado esquerdo do frame, verticalmente centralizado, ou topo do frame centralizado",
    "estilo_texto": "Serif elegante ou sans-serif thin, cor escura (#2C2C2C ou preto) ou branca dependendo do fundo, tamanho dominante (30-40% da altura do frame)",
    "elementos_sazonais": null
  }
}
```

---
