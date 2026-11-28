# Site de celulares

Site estático (sem servidor). Hospedagem prevista: Cloudflare Pages.

## O que editar
- `config.json` (copie de `config.example.json`): nome da loja, WhatsApp (formato 5521999999999), CNPJ, endereço, cor.
- `produtos.json`: um bloco por aparelho. `disponivel: false` marca como vendido.
- `fotos/`: coloque as fotos reais e aponte `"foto": "fotos/arquivo.jpg"` no produto.

## Regras para não ter problema com marcas
- Use só fotos reais dos aparelhos que você tem. Nada de logo da Apple/Samsung nem imagens oficiais.
- Não escreva "oficial", "autorizada" ou "original de fábrica" sem comprovação.
- Mantenha o aviso do rodapé e os dados da empresa.

## Testar no PC
`python -m http.server 8000` dentro desta pasta e abrir http://localhost:8000

## Logo
A logo fica em logo-160.webp / logo-320.webp (cabecalho), favicon.png e apple-touch-icon.png. Recortadas em circulo da arte original.
