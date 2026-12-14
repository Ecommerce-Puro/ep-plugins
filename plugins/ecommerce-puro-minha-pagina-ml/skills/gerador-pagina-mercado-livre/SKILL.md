---
name: gerador-pagina-mercado-livre
description: Criar planejamento visual e banners para Minha Página do Mercado Livre, com peças separadas por marca, linha, categoria e campanha. Usar quando o usuário enviar produtos, marcas, fotos, prints ou links e pedir banners principais, banners secundários, galeria de categorias, versões desktop/mobile, Black Friday, Natal ou uma estrutura visual completa da página. Deve preservar embalagens reais, evitar inventar especificações e organizar produtos sem repetição.
---

# Ecommerce Puro Minha Página ML

Executar um fluxo reutilizável para transformar marcas, linhas e produtos em uma página organizada do Mercado Livre e em banners prontos para os módulos do editor.

## Padrão de dimensões do usuário

Aplicar por padrão as dimensões de entrega definidas pelo usuário em 29/10/2026, inclusive em campanhas sazonais e novas conversas, salvo instrução posterior diferente:

| Tipo | Mobile | Desktop |
|---|---|---|
| Banner secundário | 2070 x 1165 px | 5900 x 1475 px |
| Banner principal | 3000 x 2250 px | 9600 x 2400 px |

Planejar composições próprias para cada proporção. Preservar produtos, textos e identidade completos; não esticar nem cortar elementos para adaptar. Usar estas dimensões como padrão de criação do usuário, sem confundi-las com limites técnicos de upload da plataforma. Não substituir pelos tamanhos menores do editor sem solicitação.

## Fluxo

1. Identificar marcas, linhas, categorias, produtos e campanhas a partir do material enviado.
2. Separar produtos por marca/linha e evitar repetir o mesmo anúncio em várias vitrines sem necessidade.
3. Definir a arquitetura da página antes de gerar peças.
4. Gerar banners por marca/categoria usando imagens reais fornecidas pelo usuário como referência visual.
5. Gerar versões desktop e mobile conforme `references/formatos-mercado-livre.md`.
6. Quando solicitado, gerar campanhas sazonais sem inventar desconto, preço, data ou benefício não confirmado.
7. Entregar também uma estrutura visual da página com ordem dos blocos e destino de cada banner.
8. Validar texto, legibilidade, proporção e preservação dos produtos antes de concluir.

## Arquitetura padrão da página

Usar como base, adaptando ao mix do cliente:

1. **Cabeçalho** — identidade da loja.
2. **Banner principal** — institucional ou campanha vigente.
3. **Galeria de categorias** — uma peça por marca, linha ou categoria.
4. **Vitrines por marca/linha** — produtos correspondentes ao banner acima.
5. **Banners secundários** — destaques de campanhas, categorias ou benefícios, sempre associados à vitrine correta.
6. **Todos os produtos** — encerramento ou acesso geral.

Preferir a lógica `banner da marca -> produtos da marca -> próxima marca` quando o usuário quer uma página mais editorial e longa.

## Regras de organização

- Criar uma peça separada para cada marca quando houver identidade visual própria.
- Exemplos: Pluma Baby, Baby Free e Baby Star devem ser tratados como linhas distintas.
- Manter produtos de casa separados de bebê quando o mix justificar.
- Manter filamentos 3D em uma categoria própria e com linguagem visual técnica.
- Não repetir o mesmo produto em várias seções da home apenas para preencher espaço.
- Se um anúncio se encaixar em mais de uma categoria, escolher uma posição principal e usar links/categorias para navegação.

## Regras visuais

- Preservar fielmente embalagem, cor, formato, tampa, material e identidade do produto fornecido.
- Não inventar modelos, embalagens, certificações, especificações, quantidades, compatibilidades ou benefícios.
- Se não houver foto confirmada de um produto, usar direção conceitual sem simular uma embalagem específica vendida.
- Manter a marca mãe coerente entre as peças, mas permitir que cada submarca tenha sua própria paleta.
- Para mobile, reduzir textos e priorizar: marca/categoria, chamada principal e CTA.
- Garantir 5% de margem segura e leitura clara no tamanho final.
- Não incluir preços, descontos ou datas de campanha sem o usuário fornecer esses dados.

## Tipos de banner

### Banner principal
Usar para abertura institucional ou campanha de maior destaque. Exemplos:
- Boas-vindas da loja
- Esquenta Black
- Black Friday geral
- Natal

### Galeria de categorias
Usar para acesso visual a marcas e categorias. Exemplos:
- Pluma Baby
- Baby Free
- Baby Star
- Produtos para casa
- Filamentos 3D

### Banner secundário
Usar acima ou junto da vitrine correspondente. Exemplos:
- Black Friday Pluma Baby
- Black Friday Baby Free
- Black Friday Baby Star
- Black Friday Casa
- Black Friday Filamentos 3D

## Geração de imagens

Ao criar as peças finais, usar a ferramenta de geração/edição de imagem disponível no ambiente.

Para cada banner:
- usar as fotos fornecidas como referência de produto;
- especificar proporção e composição correta;
- manter texto curto e legível;
- separar produto e texto em zonas claras;
- evitar sobreposição entre produto e copy;
- revisar ortografia em português do Brasil.

Quando houver necessidade de exportar tamanhos exatos, usar `scripts/resize_banner.py` após a geração em alta resolução.

## Estrutura de entrega

Entregar uma tabela como esta:

| Tipo | Peça | Destino | Desktop | Mobile |
|---|---|---|---|---|
| Principal | [nome] | Início | [medida] | [medida] |
| Categoria | [marca] | Coleção da marca | [medida] | [medida] |
| Secundário | [campanha] | Vitrine correspondente | [medida] | [medida] |

Ao gerar muitos arquivos, organizar pastas por:
- `01-banner-principal`
- `02-galeria-categorias`
- `03-banner-secundario`
- `04-previa-pagina`

## Referências

- Ler `references/formatos-mercado-livre.md` para medidas e regras de exportação.
- Ler `references/exemplos-de-uso.md` para padrões de entrada e saída.
