# Preserve selectable tracks

Inventory first with `ffprobe -v error -show_format -show_streams -show_chapters -show_stream_groups -of json input.mkv`. On older builds without stream-group reporting record that gap. For each absolute index record type, codec, language, title, disposition, dependencies, destination index and keep, convert or omit decision. A language tag may be absent or repeated. Audition ambiguous tracks. Distinguish forced subtitles from default subtitles.

For compatible Matroska inputs start with an all-stream copy. When several tracks lack a default, automatic default selection can change playback. Reproduce each intended disposition explicitly. For example, for exactly two audio streams with no flags add `-disposition:a:0 0 -disposition:a:1 0`. Do the same for unflagged subtitles. Restore existing flags rather than clearing them indiscriminately.

```sh
ffmpeg -n -i input.mkv -map 0 -map_metadata 0 -map_chapters 0 -c copy archive.mkv
```

Example approved MP4 derivative after probing one H.264 picture, English AAC at a:0, Spanish AAC at a:1 and a forced text track. Choose English as default, retain Spanish as alternate. Disposition assignments replace existing flags, so preserve any additional required flags explicitly.

```sh
ffmpeg -n -i input.mkv -map 0:V:0 -map 0:a:0 -map 0:a:1 -map 0:s:0 \
  -map_chapters 0 -map_metadata 0 -c copy -c:s mov_text \
  -metadata:s:a:0 language=eng -metadata:s:a:1 language=spa \
  -disposition:a:0 default -disposition:a:1 0 -disposition:s:0 forced review.mp4
```

If the language order differs, reorder the maps to match the output tags. Verify the forced flag after muxing and test player behavior before relying on automatic display. The example excludes attached pictures, font attachments, data and further tracks. Keep the archive if those matter. ASS styling can be lost. For bitmap subtitles keep a compatible container or render a separately approved derivative. For supported MP4 artwork map the verified picture index separately and set attached_pic on its output video ordinal. Attachments are distinct streams. Check filename and MIME type, never execute extracted attachments. For IAMF or other groups inspect the build's -stream_group support and reconstruct group membership using output indices before claiming preservation.

Repeat the inventory on both outputs. Compare chapter times in seconds, language, track order, dispositions, attachment hashes, group membership and subtitle timing. Check actual default, forced and alternate selections in the named player. Stop on an unapproved difference.
