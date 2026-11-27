# Elite Nail Bar · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW` (noindex ligado na prévia).
  - O salão não tem logo (a foto do perfil do Instagram é a sala). O letreiro "Elite / NAIL BAR" é desenhado em vetor em `assets-src/logo.py`, nas cores da sala, com o pingo do "i" em forma de unha amendoada. Letras em curvas a partir de `assets-src/fontes-logo/` (Bodoni Moda e Red Hat Display, licença OFL).
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (imagem do link no WhatsApp).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. O Google mostra +353 83 138 3181, que vira `353831383181`; confirmar com a Louise antes de ligar.
- Ideia principal: "Design your set". A cliente escolhe serviço, comprimento, formato, cor, acabamento, arte e ocasião; um leque de pontas de unha muda na hora (função `leque()` no script) e o briefing sai pronto no WhatsApp. "I want this one" na galeria põe a foto como referência e preenche formato e cor.
- Horário "open now" com `timeZone: "Europe/Dublin"` (horário do Treatwell, confere com o Google).
- Fotos (`img/`): do próprio salão. `estrelas-vinho`, `glitter-rosa` e `folhas-outono` são posts do Instagram @elite_nailbar (recortados para tirar a marca d'água); as outras vêm da galeria "Our Work" que o salão publicou no Treatwell. Nenhuma criança, nenhum banco de imagem.
- Preços e avaliações citados: página do Treatwell do salão, 27/11/2026.
