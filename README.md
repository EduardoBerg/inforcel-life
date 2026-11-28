# Inforcel Life — vitrine de celulares

Site no ar: **https://inforcellife.com.br**

Vitrine de celulares novos e seminovos (iPhone, Xiaomi, Redmi, Poco, Realme) com preços atualizados e compra direto pelo WhatsApp.

## Destaques
- Site 100% estático, rápido e leve, hospedado na **Cloudflare Pages**
- Catálogo gerado a partir de `produtos.json` (script em `ferramentas/`)
- Filtros por marca/condição configuráveis em `config.json`
- Cabeçalhos de segurança e cache (`_headers`)

## Tecnologias
HTML, CSS, JavaScript (vanilla), Python (geração do catálogo), Cloudflare.

## Rodando localmente
Copie `config.example.json` para `config.json` e rode `python -m http.server 8000`.
