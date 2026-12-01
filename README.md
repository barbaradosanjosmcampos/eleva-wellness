# ELEVA WELLNESS

Site estático de afiliação para o público dos Estados Unidos. Todo o conteúdo público está em inglês americano. O site usa HTML, CSS e JavaScript e não precisa de instalação ou build.

## Estrutura

- `public/` contém todo o site, incluindo a página inicial, os suplementos em `supplements/`, o blog em `blog/` e as páginas institucionais.
- `public/assets/affiliate-config.js` centraliza as três URLs de afiliada. Substitua cada `AFFILIATE_URL_PENDING` pela URL HTTPS de afiliada fornecida pelo fornecedor oficial. Cada botão correspondente será ativado automaticamente e marcado com `rel="sponsored"`.
- As ilustrações de embalagens são temporárias e estão identificadas no site. Para usar fotografias reais, substitua os blocos `figure.visual` da página inicial e das páginas individuais por imagens autorizadas, com dimensões e texto alternativo adequados.
- Para acrescentar um artigo, crie `public/blog/nome-do-artigo/index.html`, use o artigo existente como modelo, atualize o título, a descrição e os metadados de compartilhamento e inclua o link no índice do blog.

## Verificação local

Na raiz do repositório, execute `python3 -m http.server 3000 --directory public` e acesse `http://localhost:3000/`. O servidor do Python serve os arquivos locais. O Cloudflare Pages aplica os cabeçalhos de `public/_headers` e serve `public/404.html` em produção.

## Cloudflare Pages

1. Revise os links oficiais, as imagens e a política de privacidade conforme as práticas que serão usadas em produção.
2. Quando o domínio for definido, execute `python3 tools/configure-domain.py https://SEU-DOMINIO`. O comando atualiza os URLs canônicos, os metadados Open Graph, o sitemap e o robots.txt. Execute novamente ao acrescentar páginas ou mudar de domínio. O site já inclui a imagem de compartilhamento.
3. Após aprovar a publicação, use a opção de upload direto do Cloudflare Pages com o conteúdo de `public/`. Para integração Git, selecione **None** como framework, deixe o comando de build vazio e use `public` como diretório de saída. Habilite a implantação automática somente quando desejar.
4. Para divulgação, use as URLs finais dos produtos ou artigos como destino no Pinterest e no TikTok. Envie o sitemap ao Google Search Console após verificar o domínio. A versão entregue não contém pixels, tags de anúncios ou rastreamento.
