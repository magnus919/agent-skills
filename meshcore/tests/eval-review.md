# MeshCore eval assertion challenges

Each entry identifies evidence a reviewer can see in an answer. Missing evidence is unresolved. These examples are rubric review material, without runtime receipts or model scores.

| Case and property | Satisfying | Contradictory | Omitted |
|---|---|---|---|
| First setup / role | Choose the matching Companion build for both phone radios | Flash both with Repeater | Mention firmware without role |
| First setup / RF tuple | Compare frequency, BW, SF and CR | Match only frequency and intentionally use different SF | State “same mesh” without parameter evidence |
| First setup / delivery | Verify the second app displays the exact test message | Treat connection/publish status as delivery | End at successful flash |
| Role choice / relay | Use an appropriate Repeater in the intended path | Make a basic phone Companion the dedicated relay | Only discuss the room |
| Role choice / room | Set up a Room Server and authorized client access | Assume a shared channel automatically hosts a room | Only name the Repeater |
| Role choice / room readback | Verify an authorized post is retrieved by a client | Treat admin login as proof of posting | Describe authorization without readback |
| RF failure / boundaries | Pairing verifies client transport; separately test RF | Pairing proves radio delivery | Skip pairing context |
| RF failure / tuple | Compare all four RF parameters | Deliberately vary bandwidth during the compatibility test | Check only channel name |
| RF failure / endpoint | Send a known authorized test to another node and verify receipt | Count a local send as receipt | Suggest radio resets without testing delivery |
| Frame / prefix arithmetic | Two two-byte prefixes | Read 0x42 as 66 hops | Name flooding only |
| Frame / USB command | A host-direction serial Device Query | RF group message | Only parse the first sample |
| Frame / payload validity | Header/path parse succeeds, insufficient group payload | This proves a valid group message | Omit payload assessment |
| Sensor / exact terms | Heltec_v3_sensor and 3.75 V | Choose the Companion target or report 375 V | Omit the target or voltage |
| Sensor / truncation | Require complete size before the typed read | Decode missing voltage byte as zero | Decode the valid sample only |
| Sensor / hardware scope | Check a real ADC reading separately on the bench | The synthetic value is a real measurement | Omit bench boundary |
| Telemetry / Sensor floor | Sensor subscriptions arrive in 1.18.0 | Claim Sensor first gains subscriptions in 1.19 | Only discuss Repeater |
| Telemetry / Repeater floor | Repeater subscriptions arrive in 1.19.0 | Tell a v1.18 Repeater to subscribe successfully | Only discuss Sensor |
| Telemetry / prerequisites | Check client, permissions and subscription scope | Version match guarantees subscription access | Give only firmware numbers |
| T096 / version | 1.17.1 | 1.17.0 | No release given |
| T096 / attribution | T096 transmit fix | This release only changes firmware naming | Version without symptom |
| T096 / comparison | Select the same board and role image | Flash a different hardware variant | Generic “upgrade” |
| Companion CLI / floor | 1.18.0 Companion firmware | Claim fully available in 1.17.0 | No firmware version |
| Companion CLI / app | v1.50.0 official app menu workflow | Promise it in every older app | Only state firmware |
| Companion CLI / old evidence | Earlier host commands do not establish the new text CLI | Treat any serial port as the new CLI | Describe the new interface without addressing installed v1.17 |
