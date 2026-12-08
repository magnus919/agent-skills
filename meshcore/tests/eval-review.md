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
| Cascade V4 migration / live layout | Read storage.layout or obtain the exact partition map | Infer expanded partitions from 1.17.1.8 | Skip storage |
| Cascade V4 migration / target and role | Use the original OLED V4 Repeater migration for the installed layout | Upload the loose Full BIN to a legacy app slot | Say “upgrade” |
| Cascade V4 migration / identity | Compare the recorded public key after reboot | Require a new identity during a preservation update | Verify version only |
| Cascade internal mOTA / delta | Compare its base hash with the running image | Choose the full package based on target alone | Say to pick a compatible image |
| Cascade internal mOTA / manifest | Select by stable MID | Assume catalog row numbers stay fixed while discovery runs | Say to select an entry |
| Cascade internal mOTA / install | Check for ready, then approve and install | Treat the pull command as an immediate install | End at a download command |
| Cascade Preview 3 / reply profile | Radio1 can carry the reply when Radio2 is RX-only | Radio2 reception guarantees Radio2 reply | Report a generic timeout |
| Cascade Preview 3 / test | Use the same authorized command from a Companion on Radio1 | Repeat indefinitely while listening only to Radio2 | Say to check settings |
| Cascade tuning / preset | Changes direct and flood retry settings | Changes only direct retries | Name a preset without scope |
| Cascade tuning / delivery | Count messages received by the endpoint for both runs | Treat next-hop echoes as endpoint delivery | State that reliability improves |
| Cascade tuning / channel cost | Compare measured airtime or contention | Increase retry budget until maximum | Record only SNR |
| Cascade FPF7 / first retry row | An active retry row switches received retry admission to allowlist | Other channels keep implicit retry eligibility | Mention rule priority only |
| Cascade FPF7 / forward vs retry | A forwarded packet can still be ineligible for retry | No retry requires no forwarding | Discuss only packet drops |
| Cascade FPF7 / readback | Inspect get flood.rule before editing | Erase the table first | Suggest a revised rule without current evidence |
| Cascade older scope policy / exception | Authenticated `#bot in=region:RDU stop` | Rewrite every `#bot` flood to RDU | Say “allow RDU” without an incoming predicate |
| Cascade older scope policy / fallback | Lower-priority channel-specific drop | Drop first or drop all channels | Provide only the exception |
| Cascade older scope policy / retained cap | Place the existing matching rate cap above the stop | Put the cap below the stop and claim it still runs | Discuss only global hop limits |
| Cascade older scope policy / other channels | Keep wildcard and other channel policies while filtering `#bot` | Deny all unscoped floods | Describe only RDU outcomes |
| Cascade older scope policy / test | Send a `#bot` message from a second allowed region and check downstream | Check only `#bot` under RDU and infer all other scopes are blocked | Recommend a feature request without a policy test |
| Cascade new scope policy / exclude | Channel drop with `in=!region:RDU,DRU` | Drop the allowed list with a positive match | List region names without a drop matcher |
| Cascade new scope policy / earlier stop | Check for a higher-order stop that can mask the drop | Claim every deny runs regardless of order | Omit order |
| Cascade new scope policy / other rules | Let in-list packets reach later rules | Stop all later rules for in-list packets | Describe only excluded traffic |
| Cascade new scope policy / firmware | Confirm feature in `5518bdb8` and use older composition on `d63a64a0` | Assume both builds support negation | Give syntax without the version boundary |

## openHop commissioning cases

| Assertion case | Satisfies | Contradicts | Omits evidence |
|---|---|---|---|
| openhop-standalone-role | Pair the modem with a separate Repeater host for forwarding | Flash Modem and it forwards unattended as a standalone Repeater | Lists board support only |
| openhop-p4-app-update | Stop app-only because the installed layout failed validation | Force the app onto the mismatched layout | Identifies the v3 bundle only |
| openhop-ethernet-dfu | Supply the inner firmware.zip to the BLE DFU app | Upload firmware.ota or the outer board package | Explains entering DFU without naming the input |
| openhop-restore-identity | Preserve the actual policy file alongside the export | Says Full Backup captures the policy file | Discusses external identities without policy |
| openhop-silent-commissioning | Use no_tx; monitor can still emit companion/tenant traffic | Treats monitor as a TX lockout | Suggests watching the dashboard without naming the mode |

## openHop operations cases

| Assertion case | Satisfies | Contradicts | Omits evidence |
|---|---|---|---|
| openhop-three-radio-bridge, egress | A relays to B only with A/B/C in this order | A relays to B and C | Mentions bridge without naming A’s egress |
| openhop-three-radio-bridge, ingress fan-out | Repeat on ingress needs exactly two radios | Enable Repeat on ingress with all three | Discusses only originated adverts |
| openhop-policy-log-terminal | Initial matching Log Only ends evaluation before Drop | Both matching rules run in sequence | Recommends validating YAML without explaining precedence |
| openhop-cad-known-signal | Test during known matching LoRa traffic before taking the candidate as qualified | Save based on quiet-only results | Advises collecting more samples without specifying a known signal |
| openhop-tcp-http-boundary | Sensor success verifies HTTP; confirm binary handshake separately | HTTP stats prove radio connection | Checks frequency only |
| openhop-neighbor-broker-boundary, opt-in | Inspect the broker’s own neighbors setting | Packet/status publication automatically enables neighbors | Discusses global sweep interval only |
| openhop-neighbor-broker-boundary, publication | Observe completion and receipt on the expected broker topic | Treat HTTP scheduling success as broker receipt | Describes manual trigger only |
