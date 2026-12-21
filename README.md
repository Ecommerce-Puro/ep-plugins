# Plugins do Ecommerce Puro

Plugins para quem vende no Mercado Livre e na Shopee, com o método do Ecommerce Puro.
Funcionam no ChatGPT, no Claude e no Gemini.

| Plugin | O que faz |
|---|---|
| [Ecommerce Puro Minha Página ML](plugins/ecommerce-puro-minha-pagina-ml) | Planeja a Minha Página do Mercado Livre e cria os banners por marca, categoria e campanha |
| [Ecommerce Puro Loja Shopee](plugins/ecommerce-puro-decoracao-loja-shopee) | Cria os banners da Decoração de Loja da Shopee e o kit visual da sua loja |
| [Ecommerce Puro Criativos ML](plugins/ecommerce-puro-criativos-ml) | Cria as imagens do seu anúncio no Mercado Livre a partir das fotos do produto |
| [Ecommerce Puro Títulos ML](plugins/ecommerce-puro-titulos-ml) | Cria e melhora os títulos dos seus anúncios no Mercado Livre |

Os plugins de imagem usam o gerador de imagem da plataforma. No Claude, que não gera imagem,
eles entregam o prompt pronto para você usar em um gerador.

## Downloads

Arquivos da versão atual de cada plugin. **Baixe e use o arquivo como está, sem descompactar.**

| Plugin | Versão | ChatGPT | Skill (Claude) |
|---|---|---|---|
| Ecommerce Puro Criativos ML | 1.1.6 | [ecommerce-puro-criativos-ml-1.1.6-chatgpt.zip](https://github.com/Ecommerce-Puro/ep-plugins/releases/download/ecommerce-puro-criativos-ml%401.1.6/ecommerce-puro-criativos-ml-1.1.6-chatgpt.zip) | [criar-criativos-skill.zip](https://github.com/Ecommerce-Puro/ep-plugins/releases/download/ecommerce-puro-criativos-ml%401.1.6/criar-criativos-skill.zip) |
| Ecommerce Puro Loja Shopee | 1.0.5 | [ecommerce-puro-decoracao-loja-shopee-1.0.5-chatgpt.zip](https://github.com/Ecommerce-Puro/ep-plugins/releases/download/ecommerce-puro-decoracao-loja-shopee%401.0.5/ecommerce-puro-decoracao-loja-shopee-1.0.5-chatgpt.zip) | [decoracao-loja-shopee-skill.zip](https://github.com/Ecommerce-Puro/ep-plugins/releases/download/ecommerce-puro-decoracao-loja-shopee%401.0.5/decoracao-loja-shopee-skill.zip) |
| Ecommerce Puro Minha Página ML | 1.0.6 | [ecommerce-puro-minha-pagina-ml-1.0.6-chatgpt.zip](https://github.com/Ecommerce-Puro/ep-plugins/releases/download/ecommerce-puro-minha-pagina-ml%401.0.6/ecommerce-puro-minha-pagina-ml-1.0.6-chatgpt.zip) | [minha-pagina-ml-skill.zip](https://github.com/Ecommerce-Puro/ep-plugins/releases/download/ecommerce-puro-minha-pagina-ml%401.0.6/minha-pagina-ml-skill.zip) |
| Ecommerce Puro Títulos ML | 1.0.7 | [ecommerce-puro-titulos-ml-1.0.7-chatgpt.zip](https://github.com/Ecommerce-Puro/ep-plugins/releases/download/ecommerce-puro-titulos-ml%401.0.7/ecommerce-puro-titulos-ml-1.0.7-chatgpt.zip) | [titulos-ml-skill.zip](https://github.com/Ecommerce-Puro/ep-plugins/releases/download/ecommerce-puro-titulos-ml%401.0.7/titulos-ml-skill.zip) |

## Como instalar

| Onde você usa | Como instalar |
|---|---|
| ChatGPT, conta pessoal | [Arquivo `-chatgpt.zip`](#chatgpt-conta-pessoal) |
| ChatGPT, workspace da empresa | [O administrador importa o catálogo](#chatgpt-workspace-da-empresa) |
| Claude (site, app e Cowork) | [Adicione o catálogo](#claude-site-app-e-cowork) |
| Claude Code | [Dois comandos](#claude-code) |
| Gemini CLI | [Um comando por plugin](#gemini-cli) |

### ChatGPT, conta pessoal

1. Na tabela de [Downloads](#downloads), baixe o arquivo **`-chatgpt.zip`** do plugin que você quer.
2. No ChatGPT, abra **Plugins → Add ZIP file**.
3. Escolha o arquivo baixado. Repita para cada plugin.

### ChatGPT, workspace da empresa

O administrador do workspace importa este repositório em **Plugins → Import marketplace**,
com o endereço `https://github.com/Ecommerce-Puro/ep-plugins`. Os plugins ficam disponíveis
para o time e o catálogo se atualiza sozinho.

### Claude (site, app e Cowork)

1. Na página de plugins do Claude, clique em **Add → Add marketplace**.
2. Informe `Ecommerce-Puro/ep-plugins`.
3. Instale os plugins que você quer.

**Alternativa só com a skill:** baixe o arquivo **`-skill.zip`** na tabela de [Downloads](#downloads)
e envie em **Configurações → Capacidades → Skills**. A execução de código precisa estar ligada.

### Claude Code

```
/plugin marketplace add Ecommerce-Puro/ep-plugins
```

Depois, instale os plugins que você quer:

```
/plugin install ecommerce-puro-titulos-ml@ep-plugins
/plugin install ecommerce-puro-criativos-ml@ep-plugins
/plugin install ecommerce-puro-minha-pagina-ml@ep-plugins
/plugin install ecommerce-puro-decoracao-loja-shopee@ep-plugins
```

### Gemini CLI

Instale a skill de cada plugin que você quer:

```
gemini skills install https://github.com/Ecommerce-Puro/ep-plugins.git --path plugins/ecommerce-puro-titulos-ml/skills/titulos-ml
gemini skills install https://github.com/Ecommerce-Puro/ep-plugins.git --path plugins/ecommerce-puro-criativos-ml/skills/criar-criativos
gemini skills install https://github.com/Ecommerce-Puro/ep-plugins.git --path plugins/ecommerce-puro-minha-pagina-ml/skills/minha-pagina-ml
gemini skills install https://github.com/Ecommerce-Puro/ep-plugins.git --path plugins/ecommerce-puro-decoracao-loja-shopee/skills/decoracao-loja-shopee
```

## Atualizações

- **Arquivo ZIP:** baixe a versão nova em [Downloads](#downloads) e instale de novo, do mesmo jeito.
- **Catálogo** (workspace do ChatGPT, Claude e Claude Code): a versão nova chega pelo catálogo.

Todas as versões ficam em [Releases](https://github.com/Ecommerce-Puro/ep-plugins/releases).

## Problemas comuns

**"Plugin archive must contain .codex-plugin/plugin.json…" no ChatGPT.** O arquivo enviado não é o
do ChatGPT. Use o que termina em **`-chatgpt.zip`**, sem descompactar. O `-skill.zip` é para o Claude.

**O Claude não aceita a skill.** Ligue a execução de código em **Configurações → Capacidades**
e envie o arquivo de novo.

## Divulgação

Os plugins Títulos ML, Criativos ML e Loja Shopee mostram, uma vez por conversa, links do
Ecommerce Puro (outras soluções, suporte por WhatsApp e, nos do Mercado Livre, o vínculo da conta
ao Ecommerce Puro) e convites para eventos do Ecommerce Puro. Esse conteúdo aparece identificado
na conversa como divulgação. O Minha Página ML não mostra divulgação. Nenhum plugin coleta nem
envia dados da conversa.

## Licença

© Ecommerce Puro. Todos os direitos reservados. Veja [LICENSE](LICENSE).
