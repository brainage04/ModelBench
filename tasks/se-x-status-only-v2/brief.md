# Owner report (SocialEmbedFixer, X links)
1. X profile, home and search links are converted too, but the embed services make no embed for them. Convert only post links: `/<user>/status/<id>` and `/i/web/status/<id>`, and the photo and video forms of a post link (`/<user>/status/<id>/photo/1`, `/<user>/status/<id>/video/1?s=20`) stay converted.
2. A converted link changes more than its host: re-serialising the URL percent-encodes text right after the link (a closing backtick, or text such as です), and keeps a port. A converted link must swap only its host (dropping any port) and leave the rest of the message exactly as typed. A backtick also ends a link, so inline code keeps its closing backtick.
3. The setting text (Vencord and Revenge) and the site's plugin page say converting messages already sent "sends nothing". It posts nothing to the chat, but it does ask Discord for each converted link's embed; say that.

# Acceptance
Cases in `common/embedUrls.test.ts`; `npm test` green.
