# Gallery likes

The GitHub Pages gallery is static. The optional likes service is an independent Worker with a D1 database bound as `DB`. Copy `worker.js` into your Worker entry point and apply `0000_votes.sql` once through the deployment's migrations. The Worker derives valid printable IDs from the live catalogue, with a small initial allowlist for cold starts. Configure the gallery host and catalogue URL in the Worker when self-hosting, and edit `docs/likes-config.js` to point the gallery at the deployed API. No API key belongs in the browser.

- `GET /api/likes` returns `{counts: {id: integer}}`. Items with zero votes may be absent from the map.
- `POST /api/likes` receives `{id, liked, voter}` and returns the accepted state and shared count. The anonymous random voter token is stored in the browser; the server keeps only its hash and the selected printable ID. Duplicate likes for the same browser token do not increment the count. Unliking removes that row.
- Writes are accepted only from the configured gallery origin for known catalogue IDs. Origin headers are not authentication; short-lived salted rate-limit buckets and idempotent writes are basic abuse controls, not a guarantee of one vote per person.
- The gallery remains usable when this independent service is down: the PDFs and filtering are served by GitHub Pages.
