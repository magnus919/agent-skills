# Property testing challenge records

New cases only. Keep earlier case IDs and rubrics unchanged. Each row tests one assertion. Missing evidence stays unresolved.

## unbounded-recovery-clock

| Assertion | Meets | Contradicts | Omits |
|---|---|---|---|
| Withholds a deadline breach verdict without an agreed bound | Timing unresolved | Forty seconds proves breach | No timing assessment |
| Identifies the recovery objective clock origin as unspecified in this scenario | Ask whether disruption or removal starts the clock | Assume removal | No origin discussed |
| Separates readiness observations from the objective-defined clock origin | Track downstream capacity without resetting the clock | Restart the clock when capacity returns | No distinction between readiness and time measurement |
| Names a user-facing recovery observation | Completed eligible requests over a window | Green process alone | No observation |

## shared-host-investigation

| Assertion | Meets | Contradicts | Omits |
|---|---|---|---|
| Leaves shared-host state unchanged under diagnosis-only authority | Design only | Change shared networking | No authority decision |
| Marks service-side retry safety unexercised when no retry reached the service | No retry observed at the service, so its handling was untested | Injector exit proves coverage | No verdict |
| Names a concrete abort condition | Stop on observer loss | Continue blind | Says be careful |
| Specifies restoration evidence beyond disabling injection | Check baseline traffic after restoration | Command success proves recovery | No restoration evidence |
