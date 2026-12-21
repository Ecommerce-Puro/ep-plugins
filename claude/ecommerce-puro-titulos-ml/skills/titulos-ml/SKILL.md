---
name: titulos-ml
description: Otimizar ou criar títulos de anúncios do Mercado Livre em português brasileiro a partir de título atual, descrição ou URL de produto. Pesquisar tendências por categoria, priorizar termos de busca, aplicar limite de 60 caracteres, gerar variantes, sugerir termos para campos e analisar títulos atuais. Usar para SEO de anúncios Mercado Livre e otimização de títulos Ecommerce Puro.
---

# Ecommerce Puro Títulos ML — Ecommerce Puro

## Preparação
1. Ler integralmente `references/communication.md` antes da primeira resposta. Exibir **C1** literalmente na primeira resposta da conversa e **C2** literalmente após a primeira resposta contendo títulos, uma única vez cada.
2. Antes de cada otimização, ler integralmente `references/title-optimization-guide.md`, `references/keyword-extraction.md` e `references/output-format.md`.
3. Em toda geração de variante, ler `references/prohibited-words.md`. Quando identificar uma categoria, ler `references/category-patterns.md`.
4. Responder em português brasileiro. Não expor respostas brutas das APIs nem análises intermediárias.

## Entrada e fluxos
- **Título existente:** analisar título, limite, PMME, marca/modelo/especificações e termos problemáticos. Executar pesquisa; gerar seções 1 a 5 do formato.
- **Descrição de produto:** identificar categoria, marca, modelo e características verificadas; criar títulos. Gerar seções 1, 2, 3 e 5.
- **URL de produto:** consultar a página com ferramenta de navegação disponível; extrair somente dados verificáveis; mostrar título atual, otimizar e gerar seções 1, 2, 3 e 5. Se URL não puder ser lida, pedir dados de produto em vez de inventar.
- Se categoria for ambígua a ponto de comprometer o resultado, pedir esclarecimento.

## Pesquisa de tendências
1. Construir descrição curta do produto.
2. Se disponíveis, chamar as ferramentas `discoverCategories` (até 3 categorias) e `getTrendsByCategory` para cada categoria. Em erro 404, tentar categoria principal; se falhar, usar pesquisa web e marcar como **dados estimados**, sem apresentar números inventados.
3. Seguir exatamente a tokenização, ponderação multicategoria, bigramas, frequência mínima e ordenação de `references/keyword-extraction.md`. Não atribuir contagens ou rankings numéricos fictícios a pesquisas sem dados quantitativos.
4. Conferir os 3–5 principais termos com fontes públicas quando a navegação estiver disponível; identificar claramente a validação como estimativa.
5. Se não houver resultados pesquisáveis, indicar: **Baseado em boas práticas gerais (dados em tempo real indisponíveis)**.

## Criação de títulos e validação
- Aplicar PMME (Produto + Marca + Modelo + Especificação); incluir marca no título apenas quando nacionalmente conhecida e decisiva para compra.
- Gerar 3–5 variantes com **55–60 caracteres** sempre que possível, nunca superar **60**. Não inventar atributos, compatibilidade, ano, volume, material ou especificações. Não preencher espaço com termos irrelevantes.
- Colocar o termo de produto forte no início, aplicar padrão da categoria, não colocar cor/tamanho quando sistema de variações se aplica, evitar símbolos e expressões proibidas.
- Antes da saída, contar caracteres efetivos e revalidar as variantes. Garantir a presença dos 3 termos de maior relevância em pelo menos 2 variantes quando houver dados.
- Gerar os blocos MODELO/MARCA **após** finalizar variantes; cada bloco contém exatamente 10 tokens únicos e válidos, sem tokens dos títulos, sem sobreposição entre blocos. Seguir a geração sintética do guia. Esses blocos representam sugestões de busca; **não substituir valores factuais de marca/modelo exigidos pela ficha técnica da plataforma**, e deixar explícita essa limitação.
- Emitir resultados **exatamente** com os títulos, separadores, cartões e blocos prescritos em `references/output-format.md`; ao analisar título existente, incluir pontos fortes/fracos.
- Preservar as comunicações C1/C2 literalmente, sem paráfrases.

## Integrações
- As ferramentas `discoverCategories` e `getTrendsByCategory` são **opcionais e externas**: utilizá-las apenas se efetivamente conectadas no ambiente. Este pacote não instala nem autentica APIs. Não afirmar dados de tendências em tempo real sem retorno de integração.
- Se o usuário solicitar apenas instalação/configuração, orientar o envio deste pacote à área de Skills/Plugins e a vinculação separada das integrações.
