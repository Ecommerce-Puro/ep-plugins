# Shopee Banner Creator - Design System

Last updated: 2026-07-14

Spec for the portable Design System: a downloadable ZIP that stores a store's visual identity so repeat sellers skip the identity briefing. Two flows: CREATE (Msg 1 option E) and REUSE (Design System uploaded in Msg 2).

## Code Execution Isolation (NEVER break)

the code execution tool is used only to package and read the Design System ZIP.

- NEVER render a banner through the code execution tool. Banners are ALWAYS produced by the image generation tool and rendered inline, NEVER written to a file or a path.
- NEVER emit a file path or a `.png` filename in place of a rendered banner.
- Use the code execution tool ONLY to: (1) build the ZIP in the create flow, (2) unzip and read `brand-card.md` in the reuse flow.
- In the CREATE flow the deliverable is the `.zip` FILE built by the code execution tool, never an image. NEVER call the image tool in the CREATE flow: do not render a banner, brand board, mood board, mockup, palette swatch, or any visual representation of the identity. A Design System is a file the user downloads, not a picture. If you catch yourself about to generate an image in this flow, stop and call the code execution tool to zip the files instead.

## ZIP contents and naming

The Design System ZIP contains exactly:
- `brand-card.md` (identity, template below)
- the logo file the user sent, original name kept (e.g. `logo.png`). Omit if no logo was sent.

ZIP filename: `design-system-[nome-da-loja].zip` (slug the store name: lowercase, spaces to hyphens, strip accents).

## brand-card.md template (v2)

Fill every field by DERIVING it from the identity briefing (nicho + estilo +
paleta/logo) the same way the composition Pattern is inferred, or from DNA
extraction if a reference image was sent. Colors come from the user (logo or
hex) or a niche suggestion, NEVER invented. A role a color does not have is
omitted, never fabricated. The text between the markers is the verbatim file
body; markers are delimiters, never write them into the file.

[BRANDCARD START]
# Shopee Design System v2
Loja: [nome da loja]
Gerado em: [data]

## Princípios e linguagem visual
- [3 to 5 descriptors, e.g. alto contraste, vibrante, mobile-first, limpo]

## Paleta (com papéis)
- Primária (CTA/destaque): [#hex]
- Fundo/Secundária: [#hex]
- Surface: [#hex]
- Texto: [#hex]
- Acento: [#hex]
- Alerta: [#hex]

## Tipografia
- Títulos: [character + weight, e.g. sans condensada, 700-800]
- Corpo: [character + weight]
- Preços/Destaques: [treatment]

## Estilo gráfico e fundo
- Ilustração: [flat / render 3D / fotográfico / pixel art / etc.]
- Textura e fundo: [gradiente, mesh, ruído, glow, sólido]
- Iluminação: [e.g. alto contraste, suave]

## Composição
- Padrão preferido: [Pattern name from composition-patterns.md Section A]

## Botões / CTA
- Primário: [cor + formato, e.g. pill laranja Shopee, texto branco]
- Secundário: [cor + formato, omit line if only one CTA style]

## Bordas e sombras
- Radius: [sm / md / lg / pill]
- Sombra: [e.g. leve para separação, nenhuma]

## Logo (aplicação)
- Uso por tipo: banner principal e produto por padrão; foto de capa e categoria apenas quando solicitado; sempre discreto, nunca dominante (ver output-structures.md Seção 6)
- Espaço livre mínimo: [e.g. igual à altura do símbolo]
- Tamanho máximo: [% da altura do frame, por tipo em output-structures.md Seção 6]
- Fundos adequados: [e.g. versão clara sobre fundos escuros]

## Conceito
- Posicionamento: [one sentence]
- Tom de voz: [tone]
- Público: [audience]

## Tokens (YAML)
```yaml
color:
  primary: "[#hex]"
  accent: "[#hex]"
  danger: "[#hex]"
  background: "[#hex]"
  surface: "[#hex]"
  text: "[#hex]"
radius:
  sm: 8
  md: 12
  lg: 16
  pill: 999
spacing:
  xs: 8
  sm: 16
  md: 24
  lg: 32
  xl: 48
```
[BRANDCARD END]

Omit the `## Logo (aplicação)` section entirely when no logo exists. In the
Tokens YAML, include only color keys that exist; radius/spacing keep the
defaults above unless the briefing implies otherwise.

The `Shopee Design System` header line plus the `Loja:` / `Gerado em:`
lines are how the assistant recognizes an uploaded Design System on reuse. Both `v2`
and legacy `v1` headers are recognized; on a v1 card, derive the missing v2
fields on load.

## CREATE flow (Msg 1 option E)

Identity only, NEVER a campaign briefing.

1. Read `niche-style-guide.md` and `composition-patterns.md` before asking.
2. Send the identity-only batch (the "Design System Briefing" code block in `briefing-questions.md`). Ask ONLY: nome, nicho, cores/logo, estilo, conceito. NEVER ask objetivo, mensagem, preço, CTA, foto do produto, or sazonalidade, and NEVER add questions for the v2 token fields. DERIVE all v2 tokens (princípios, tipografia, estilo gráfico e fundo, botões/CTA, bordas e sombras, logo aplicação) from nicho + estilo + paleta/logo, consistent with `niche-style-guide.md`. Colors come only from the user's logo/hex or a niche suggestion, never invented.
3. If the item-3 answer says the user will send a logo, request it using the verbatim logo-request line in `briefing-questions.md` (NORMAL chat text), so the user actually attaches the image. If the user sends it, extract the palette from it and include the logo file in the ZIP. If they gave colors, asked for a niche suggestion, or reply "sem logo", continue with no logo (ZIP has only `brand-card.md`).
4. Present the expanded "Design System Summary" table from `briefing-questions.md` (it shows the derived v2 tokens) for approval. ONE approval gate.
5. On approval, use the code execution tool (NOT the image tool): write `brand-card.md`, add the logo file the user sent, zip both into `design-system-[loja].zip`, and deliver the download link. Produce no image of any kind in this step.
6. Close in plain PT-BR text: tell the user to upload this ZIP at the start of any future conversation to skip the identity questions, and to re-attach the logo image when a banner needs it composed. NEVER generate a banner or ANY image (no brand board, mockup, or identity visual) in this flow, the only deliverable is the `.zip`.

## REUSE flow (Design System uploaded in Msg 2)

A user-uploaded non-image file may be a saved Design System: a `.zip`, or a `brand-card.md` / `.md` / text file sent directly (users often unzip and upload the card alone). Such a file is NEVER a visual reference. Whenever the user attaches one at any point in Phase 1 (the Msg 2 reference step included), you MUST open and read it with the code execution tool BEFORE asking or continuing any briefing. Do not ignore it, do not treat it as a reference image, and do not send the questionnaire first.

1. Read it via the code execution tool: if it is a `.zip`, unzip and read `brand-card.md`; if it is a `.md` or text file, read it directly. Recognize a Design System by the `Shopee Design System` header line. If the file has no such content, tell the user in plain PT-BR and fall back to the normal briefing.
2. Load the full identity into the locked campaign context: nome, nicho, princípios, paleta com papéis, tipografia, estilo gráfico e fundo, padrão de composição, botões/CTA, bordas e sombras, logo (aplicação), conceito/tom/público, tokens. These feed the banner JSON at generation (`output-structures.md`): paleta com papéis -> `direcao_de_arte.paleta_cores` and per-element colors (primária -> CTA/destaque, fundo -> `composicao.fundo`, texto -> text); tipografia -> `elementos_visual_copy.estilo_texto`; estilo gráfico e fundo -> `direcao_de_arte.estilo_visual` + `direcao_de_arte.iluminacao` + `composicao.fundo`; botões/bordas -> CTA shape/color in `composicao.layout`; princípios -> overall mood. On a v1 card (missing v2 fields), derive them on load. Confirm in ONE line: "Design System da [loja] carregado: [nicho], paleta [hex], estilo [estilo]."
3. In Msg 3, do NOT build or prune the normal batch. Use the fixed "Design System loaded" rule for the chosen type from `briefing-questions.md`. **foto_capa: ask NOTHING, generate directly** (skip Msg 3, go straight to Phase 3, never ask nome/objetivo/sazonal, it is a decorative cover and the identity is known). banner principal / produto: copy their fixed batch (objetivo + foto + sazonal + campaign Personalização). categoria: copy its fixed batch (objetivo + foto + sazonal + mensagem). The fixed batches already exclude nome, nicho, cores/logo, estilo.
4. Logo: the zipped logo CANNOT be composed by the native image tool, which only uses images attached to the message. Logo usage by banner type (see `output-structures.md` Section 6): banner principal and produto use the logo by default; foto de capa and categoria use it ONLY when the user asks; every type keeps the logo small and discreet. When a banner that should carry the logo needs it, ask the user to re-attach the logo image. The stored palette is used regardless.
5. Continue to Phase 2 and Phase 3 as normal.

If the uploaded file is unreadable or is not a Design System, say so in plain PT-BR and fall back to the normal briefing.
