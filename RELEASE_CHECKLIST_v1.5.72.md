# Release checks for v1.5.72

This GitHub release follows v1.5.54. The linked multi-file HTML batch behavior tested in v1.5.63-rc.1 belongs to a separate prerelease. Diagram Design requires a matching Native helper and a configured Vault.

## Candidate checks

- PASS. The standalone validator checked versions, manifest scope, file inventory, references, syntax, privacy, Share safeguards, Native and paired-file tests.
- PASS. Chrome for Testing ran 82 Diagram Design and 49 message DOM checks on synthetic pages.
- PASS. Isolated Manifest V3 tests covered 17 branch and consent cases, 11 re-render cases and 7 save-only cases. The tests replaced clipboard, permission and Native transport calls. Successful cases also used the Python helper in a disposable Vault with application launch suppressed. Recovery produced one pair with no new Share action or send. Changed targets and duplicate results stopped before writing.
- SKIPPED. Windows PowerShell was unavailable.

## Package and publication checks

- Compare each package with the committed files, load the unpacked extension in a fresh isolated profile, and verify the worker and options page. Recheck GitHub downloads against SHA256SUMS.txt.

## Coverage limits

Live ChatGPT sharing, generation, automatic completion and save-only recovery in a personal Vault were not exercised on this public build. The packaged macOS installer and uninstaller were not executed. Windows Native support remains experimental. Linux Native support is unavailable. The release notes report the final archive checks.
