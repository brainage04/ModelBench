# Owner request (frontier task, SocialEmbedFixer)
Converting links in already-sent messages fires embed lookups too fast and for too much history. Look up embeds at a human pace:
- only the most recent 10 links in the open channel are converted, and their lookups go newest message first;
- one lookup at a time with a 1-2 s jittered pause between them;
- results cached (200 links, least recently used first out; "no embed" cached for 30 minutes);
- at most 3 retries, honouring `retry_after`;
- switching channel cancels the old channel's waiting lookups;
- a link that fails keeps its original message.
Settings changes apply 1 s after the last edit and only once a custom domain is valid: put that logic in a new module `common/linkSettings.ts` with its own tests (`common/linkSettings.test.ts`); the lookup queue lives in `common/sentMessages.ts`. Wire both into the Vencord and Revenge plugins, and update the README and the site's plugin page.

# Interface (the owner's tests call exactly this)
`common/sentMessages.ts`:
- `export const CANCELLED = "cancelled"`; `createEmbedLoader(client: UnfurlRestClient, options?: { cacheSize?, noEmbedMs?, maxRetries?, pauseMs?: [min, max], retryBaseMs?, random?(): number }): { load(url): Promise<Embed[] | null | typeof CANCELLED>; cancelPending(): void }`, defaults 200, 30 min, 3, [1000, 2000] ms, 2000 ms, `Math.random`. One `client.post({ url: "/unfurler/embed-urls", body: { urls: [url] } })` at a time; the next starts `min + random() * (max - min)` ms after the previous ended. An empty or missing embed list is `null` (no embed). A rejection with `{ status: 429, body: { retry_after: <seconds> } }` is retried up to `maxRetries` times, each after `max(retry_after * 1000, retryBaseMs * 2^retry)` ms; any other failure, or running out of retries, gives `null` at once. Results are cached, least recently used out first; `null` expires after `noEmbedMs` (tests mock `Date` and `setTimeout`). Concurrent `load`s of one URL share one lookup. `cancelPending` resolves every queued, not yet started lookup to `CANCELLED` (not cached); the running one finishes.
- `createSentMessageConverter({ chat, loader, convert, enabled, maxLinks? })` (replacing `loadEmbeds` with `loader`; `maxLinks` defaults to 10) keeps `start`, `stop`, `refresh` and `reapply`. Switching the selected channel calls `loader.cancelPending()`; a message whose links got `null` or `CANCELLED` keeps its original content and embeds; `reapply` does not ask again for links already looked up.

`common/linkSettings.ts`: `LinkSettingValues = { convertAlreadySentMessages, convertOtherServiceDomains, xDomain, xCustomDomain, instagramDomain, instagramCustomDomain }` and `createDisplayedSettings(read: () => LinkSettingValues, apply: () => void, delayMs = 1000): { current(): { domains: EmbedDomains; convertOtherServiceDomains: boolean; enabled: boolean }; changed(): void; stop(): void }`. `changed()` restarts a `delayMs` timer, and `current()` keeps showing the old values until it fires; when it fires, the values are taken over (and `apply` called once) only if every platform set to the custom domain has a valid one (`normalizeEmbedDomain`) and the result differs from the current one. `stop()` drops a pending change.

# Acceptance
`npm test` green, with tests for the queue, cache, retries, cancellation and settings debounce.
