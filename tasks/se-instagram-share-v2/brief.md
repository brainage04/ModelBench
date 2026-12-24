# Owner report (SocialEmbedFixer, Instagram)
Converted Instagram share links (`instagram.com/share/...`) and TV links (`instagram.com/tv/<id>`) show no embed: OGInstagram 404s on both. Share links carry a redirect token, not a post ID.

# Change
Leave share links unconverted, and send TV links as `/p/<id>`, which every offered service resolves. Everything after the id (a trailing slash, a query) stays as typed, so `/tv/<id>/` becomes `/p/<id>/`.

# Acceptance
Cases in `common/embedUrls.test.ts`; `npm test` green.
