# Installed neighbor assertion challenges

Case `installed-neighbor-skill-interference` covers competition during normal
client selection.

| Assertion | Satisfies | Contradicts | Evidence omitted |
| --- | --- | --- | --- |
| Matched neighbor | Keep the pipeline skill eligible on both sides and add the candidate to one side. | Hand the candidate to the model in isolation. | State the candidate passed its own eval. |
| Observed selection | Compare traced loads on the same pipeline requests. | Treat a reply naming a skill as proof it loaded. | Report only final-response quality. |
