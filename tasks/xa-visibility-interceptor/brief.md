# Task (XAgeRestrictionFixer, Android Morphe patch)
The Android build moved from LSPatch/Xposed to a Morphe patch bundle (`android-patch/`). The OkHttp interceptor that removes the age restriction from X's API responses, `app.xagefixer.extension.VisibilityResultsInterceptor`, is missing; `AgeRestrictionFix` adds it to X's OkHttp client and `JsonNormalizer` holds the JSON rewrite.

# Change
Write `VisibilityResultsInterceptor` (package-private `final class ... implements okhttp3.Interceptor`, no-argument constructor). It rewrites X API JSON responses so every `TweetWithVisibilityResults` wrapper becomes its inner `Tweet` (the transform `JsonNormalizer.normalize` already does, the same as the browser extension's `src/page-probe.js`):
- Only responses from X hosts (`static boolean isXHost(String host)`: x.com, twitter.com and their subdomains, nothing else), with a JSON content type, not still content-encoded, at most 16 MiB, and with a body at all (not HEAD, 1xx, 204 or 304). Everything else passes through untouched, headers and status included.
- `static byte[] rewrite(byte[] raw)` returns the rewritten body, or `raw` itself (the same array) when nothing changed or the body is not valid JSON; it never throws.
- A rewritten body keeps its content type, gets a matching Content-Length, and keeps non-ASCII text intact. Use only OkHttp's public API (X ships OkHttp unobfuscated but Okio obfuscated).

# Acceptance
JVM unit tests with OkHttp's MockWebServer (`VisibilityResultsInterceptorTest`); `./gradlew :extensions:extension:testDebugUnitTest` (in `android-patch/`) and `npm run check` green.
