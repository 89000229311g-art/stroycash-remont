# Remont: actual HTTP status for error documents

Production config captured 2026-12-15 from the mounted default.conf, not the historical root nginx.conf in this repository. Baseline SHA-256: 9bd17c17cd77ea88d31835031e37072e62976f740b34e4a6bd1568ea82e5dea2.
Candidate SHA-256: b91c5655d77ad5f393347d26ab3f8323d3c1d5c8d7481b9fad8df67768915e77.

Only two exact locations are added. Direct /404.html returns 404; /page52048683.html becomes internal to the unchanged error_page handler. Existing custom error HTML remains byte-identical; no HTML, media, forms, policy, contacts, redirects or other services change.

Preflight: full effective configuration nginx -t; isolated existing immutable Nginx image, no network or published ports, readonly public HTML, four 404 paths and one real 200 page. Capture fresh route responses before/after.

Release must guard host and container config SHA, container identity and image. Single-file bind mount requires writing the existing inode, with backup and original uid/gid/mode preserved. Verify mounted SHA, nginx -t, graceful reload; never atomic-rename this mounted file.

Rollback: only if current host AND mounted SHA equal this candidate; restore exact before.conf into the existing inode, fsync, nginx -t, graceful reload; verify baseline SHA and original route response/status table. Do not overwrite another release. Operational receipts live in Marketing/site-work-20261215/remont-error-status; no credentials or visitor records are included.
