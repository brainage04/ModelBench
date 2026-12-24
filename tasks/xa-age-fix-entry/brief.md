# Task (XAgeRestrictionFixer, Android Morphe patch)
The Android build moved from LSPatch/Xposed to a Morphe patch bundle (`android-patch/`). The patch (`patches/.../AgeRestrictionFixPatch.kt`) injects a call into X's OkHttp client builder that hands the builder to the extension's entry point, `app.xagefixer.extension.AgeRestrictionFix`. That class is missing.

# Change
Write `AgeRestrictionFix` in `extensions/extension` (a final class with no instances):
- `public static void install(OkHttpClient.Builder builder)`, the call the patch injects at the start of every `OkHttpClient.Builder.build()` in X. It adds the extension's one shared interceptor, kept in the package-private field `static final Interceptor INTERCEPTOR` (a `VisibilityResultsInterceptor`), as the outermost interceptor (first in the list), so it sees the body after every decoding interceptor has run. It never adds it twice, including on builders made with `newBuilder()`, which copy the list. It runs for every client in the app, so it is cheap and never throws (a null builder included): failures are logged and the builder is left alone.
- `static final String TAG = "XAgeFix"`, the log tag the other extension classes use.

# Acceptance
A JVM unit test (`AgeRestrictionFixTest`); `./gradlew :extensions:extension:testDebugUnitTest` (in `android-patch/`) and `npm run check` green.
