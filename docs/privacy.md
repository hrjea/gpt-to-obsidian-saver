# Privacy

GPT to Obsidian Saver is local-first and user-initiated.

## What Is Processed

When the user clicks Save to Obsidian, the extension reads the relevant ChatGPT message and nearby conversation context needed to build the note. It may also inspect the current assistant turn for page-readable HTML or generated detailed-Markdown artifacts and one exact current download when page extraction is unavailable.

Conversation text is processed locally in the browser extension. The current ChatGPT page URL can be recorded in the Markdown frontmatter as the note source.

For a non-project explicit previous-answer Visualize request whose required conversation anchors are temporarily unmounted, the extension may briefly scroll the current conversation to verify adjacent virtualized windows and then restore the logical position. When the stable clicked window contains a unique role-bearing turn immediately after A2, its in-memory identity/content fingerprint and scroller-relative pixel offset may be used once as navigation-only evidence to calculate the initial restoration position; it is not note content or chronology proof and is not logged, persisted, or transmitted. When the clicked window contains only Q2/A2, it requires one A1/Q2 overlap followed by one Q1/A1 overlap; it does not infer chronology from a direct scroll jump. The recovered A1 is copied into an independent, conversion-only in-memory DOM clone so its Markdown and fingerprint remain available after A1 is unmounted again. That clone is not used to operate ChatGPT UI. If a verified missing-only window appears during consent, the extension does not scroll or recover inside the consent callback; after approved consent it may spend one bounded restore to rebind the A1/Q2 anchors required by the frozen proof while retaining the exact original A2 and production conversation scroller. The following-turn geometry anchor is not reused by that post-consent recovery. If response Share moves the app iframe into its final surface, the extension compares only in-memory source fingerprints and structural counts to the pre-Share A2 proof. Turn text, identity, cloned conversion data, relocation evidence, and rich-app runtime evidence used for these checks stay in attempt-local memory; raw runtime sources are not logged or persisted, and all proof is discarded when the attempt ends.

In version 1.5.53, recognized ChatGPT project conversations save locally without Share consent, Share controls, clipboard permission/read, or supplemental Share links. The original page URL is frozen as the source. Local artifact completeness, exact-current downloads, Native/Vault checks and explicit partial-save consent remain in force. Project apps with missing local content cancel or save only as explicitly approved partial notes with permanent warnings; they do not enter specialized remote-reference sharing.

For every non-project ordinary Markdown, HTML learning, generated detailed-Markdown, or explicitly approved partial save, the extension asks for separate explicit ChatGPT Share consent before creating the Obsidian note. Continue can create, update, reuse, or copy a ChatGPT-hosted response link; only when response Share is missing may a separately disclosed whole-conversation fallback be used. Cancel requests no clipboard permission, clicks no Share control, and creates no note. The strictly validated URL is added as a supplemental link to the local note; it does not make the locally captured body a rich-app remote reference.

For a supported non-project interactive-app response, the extension retains its specialized, explicitly consented ChatGPT Share flow. In that mode the strictly validated URL is the remote reference for behavior that was not copied locally, so the note is not an offline copy of the app. A whole-conversation fallback is broader than a response link and requires its own consent in either flow.

## Settings Storage

Extension settings are stored in Chrome extension storage:

- General settings such as language, vault name, save folder, and feature toggles use `chrome.storage.sync`.
- Machine-specific settings such as `vaultPath` and `htmlSaveDir` use `chrome.storage.local`.

## Downloads Permission

The downloads permission is used only for a bounded current-action watch for an expected `.html`, `.htm`, or generated `.md` filename. That exact file can then be copied or read by the local Native helper for the configured Obsidian Vault.

The extension does not scan, upload, or transmit unrelated files from the Downloads folder.

## Optional Clipboard Permission

The optional `clipboardRead` permission may be requested only during an explicitly approved ordinary supplemental-link or specialized remote-reference Share flow. Immediately before making that synchronous request from the consent action, the extension revalidates its runtime and the applicable selected-turn proof: ordinary attempts check the frozen selected assistant, nearest earlier user, any ordered intervening-assistant provenance, route, and exact Share scope/control; hydrated rich-app attempts retain their stronger conversation/app/scroller proof. A mismatch stops before Chrome is asked for permission, except that one strictly verified missing-only virtualization window skips the optional permission with zero permission requests and defers its bounded recovery until after consent returns approved. Recovery never scrolls inside the consent callback, and the skipped permission is not requested automatically afterward. The extension then keeps clipboard reading disabled and may use its own empty manual URL field. Consent, the request, the read, and use of the value are bounded to the approved attempt. It reads at most one clipboard value only after both permission and a fresh, strict copy-success signal for the current action. Chrome's granted optional permission may persist until the user or browser revokes it; the extension does not automatically remove it. Raw clipboard/manual values are not logged or persisted. A value enters the note only after strict ChatGPT share-URL validation.

## Local Saving

Data is saved locally through:

- Obsidian URI mode, using an `obsidian://` URI.
- Chrome Native Messaging, using a local native helper that writes inside the configured vault path.

## What This Extension Does Not Add

- No analytics.
- No telemetry.
- No tracking.
- No developer server.
- No sale of user data.
- No remote upload of notes, Vault files, downloaded attachments, or logs by the extension. General settings use Chrome's sync storage and may be synchronized by Chrome according to the user's browser/account configuration.

ChatGPT Share and Diagram Design both require user approval. They use ChatGPT's own visible UI and service, not a developer-operated server or private ChatGPT API. Version 1.5.53 adds no required or optional permission, telemetry, remote note store, or new runtime/Native payload field. If a response Create/Update action or a whole-conversation dialog action/instant-copy occurred and the later Obsidian save fails, the link may remain active; the extension warns the user and does not automatically revoke it. Merely reusing or copying an existing response link does not by itself enter that persistence-warning state.

This document describes the extension's behavior. Chrome, ChatGPT, Obsidian, and the operating system may have their own network and privacy behavior outside this extension.

## Diagram Design branch

On a completed ordinary branch, **Save Diagram Design** can finish a local save with your confirmation. It uses the existing response link from the exact request and downloads its one HTML file. It does not open that link, use the clipboard, share or send anything. The last successful result ID and route are kept in memory for that document to block repeat clicks.

After local destination preflight, confirmation authorizes one ChatGPT branch request, one generated HTML download and a local note with the original question and answer. The request can use account quota. ChatGPT may consult the public design guide. The extension does not fetch the guide.

In ordinary conversations the extension creates or reuses a Share link for the selected answer only. Anyone with the link may be able to read the shared response. Copying may replace your clipboard. Optional clipboard permission allows a single read after a fresh copy signal. The approved link goes into the new ChatGPT prompt, the Vault HTML and the note. ChatGPT can retain the prompt or draft. Projects skip sharing and clipboard access. Cancel before approval to stop all these actions.

Extension session storage holds tab and message identifiers, routes, an answer hash, mode, language, version, correlation identifiers, phase and expiry for up to two minutes of eligibility. Inactive records are pruned on the next action or cleared on reload or browser exit. The extension keeps the approved link, original Q&A and destination proof in memory for this operation. It sends the note content, validated link, local paths and download metadata to the local Native helper. No clipboard contents or link are separately persisted by the extension. A failure can leave a share, branch, prompt or download. The extension never resends automatically or revokes a link.
