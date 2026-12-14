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

## Como instalar

### ChatGPT

**Conta pessoal:** baixe em [Releases](https://github.com/Ecommerce-Puro/ep-plugins/releases) o arquivo
que termina em **`-chatgpt.zip`**, sem descompactar. No ChatGPT, abra **Plugins → Add ZIP file** e escolha o arquivo.

**Workspace da empresa:** o administrador importa este repositório em **Plugins → Import marketplace**.
O catálogo se atualiza sozinho todo dia.

### Claude

**Claude.ai:** baixe em [Releases](https://github.com/Ecommerce-Puro/ep-plugins/releases)
o arquivo que termina em **`-skill.zip`** e envie em **Configurações → Capacidades → Skills**.
A execução de código precisa estar ligada.

**Claude Code e Cowork:**

```
/plugin marketplace add Ecommerce-Puro/ep-plugins
/plugin install ecommerce-puro-titulos-ml@ep-plugins
```

Troque `ecommerce-puro-titulos-ml` pelo plugin que você quer.

### Gemini

Baixe o arquivo que termina em **`-skill.zip`** em [Releases](https://github.com/Ecommerce-Puro/ep-plugins/releases)
e crie a skill na página **Skills** do app Gemini com o conteúdo do arquivo.

## Atualizações

Cada versão nova sai em [Releases](https://github.com/Ecommerce-Puro/ep-plugins/releases).
Se você instalou pelo ZIP, instale a versão nova do mesmo jeito. No workspace e no Claude,
a atualização vem pelo catálogo.

## Licença

© Ecommerce Puro. Todos os direitos reservados. Veja [LICENSE](LICENSE).
