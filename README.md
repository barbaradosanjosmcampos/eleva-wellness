# ELEVA WELLNESS

Site estático de afiliação para o público dos Estados Unidos. Todo o conteúdo público está em inglês americano. O site usa HTML, CSS e JavaScript e não precisa de instalação ou build.

## Estrutura

- `public/` contém todo o site, incluindo a página inicial, os suplementos em `supplements/`, o blog em `blog/` e as páginas institucionais.
- `public/assets/affiliate-config.js` centraliza as três URLs de afiliada. Substitua cada `AFFILIATE_URL_PENDING` pela URL HTTPS de afiliada fornecida pelo fornecedor oficial. Cada botão correspondente será ativado automaticamente e marcado com `rel="sponsored"`.
- As três imagens de produto em `public/assets/products/` foram fornecidas para o site e estão no formato WebP original. A página inicial e as páginas individuais usam os mesmos arquivos.
- Para acrescentar um artigo, crie `public/blog/nome-do-artigo/index.html`, use o artigo existente como modelo, atualize o título, a descrição e os metadados de compartilhamento e inclua o link no índice do blog.

- A [fotografia de lifestyle](https://www.pexels.com/photo/anonymous-couple-walking-along-pond-in-park-9710827/) é servida pelo CDN oficial sob a [licença Pexels](https://www.pexels.com/license/). O banner reserva o espaço da foto e mantém o conteúdo legível se o CDN estiver indisponível.

## Verificação local

Na raiz do repositório, execute `python3 -m http.server 3000 --directory public` e acesse `http://localhost:3000/`. O servidor do Python serve os arquivos locais. O Cloudflare Pages aplica os cabeçalhos de `public/_headers` e serve `public/404.html` em produção.

## Cloudflare Pages — prévia de revisão

No plano gratuito, conecte o repositório `barbaradosanjosmcampos/eleva-wellness` usando a integração Git do Pages. Configure:

| Campo | Valor |
| --- | --- |
| Production branch | `main` |
| Framework preset | `None` |
| Root directory | vazio (raiz do repositório) |
| Build command | vazio |
| Build output directory | `public` |
| Environment variables | nenhuma |

Em **Settings → Builds & deployments → Configure Production deployments**, desative **Enable automatic production deployments**. Em **Configure Preview deployments**, escolha **Custom branches** e inclua `preview/cloudflare-pages`. Mantenha o PR sem merge e use o endereço identificado como **Preview** em **Deployments**. Se a criação inicial do projeto tentar compilar `main` antes de permitir configurar essas opções, essa branch ainda não contém o diretório `public`. O primeiro deploy da versão de revisão deve partir da branch de prévia.

A Cloudflare deve devolver `X-Robots-Tag: noindex` para as rotas da prévia. Cada página HTML também contém a meta tag `robots` com `noindex`. O `robots.txt` permite o rastreamento para que os buscadores possam ler essa diretiva. Após o deploy de teste, verifique o cabeçalho com `curl -I https://ENDERECO-DA-PREVIA/`. O `noindex` impede a indexação por mecanismos que respeitam a diretiva, mas não restringe quem pode abrir a URL.

## Após a aprovação final

1. Revise os links oficiais, as imagens e a política de privacidade conforme as práticas de produção.
2. Configure o domínio com `python3 tools/configure-domain.py https://SEU-DOMINIO`. O comando gera sitemap, URLs canônicas e metadados de compartilhamento.
3. Na versão aprovada para produção, retire `X-Robots-Tag: noindex` de `public/_headers` e a meta tag de cada página indexável. Preserve a meta tag da página 404 e mantenha as prévias fora do índice.
4. Após a autorização de publicação, use as URLs finais dos produtos ou artigos no Pinterest e no TikTok e envie o sitemap ao Google Search Console. A versão entregue não contém pixels ou tags de anúncios.
