# Keyboard history for an editor with a nested dialog

Record browser, OS, assistive technology, fixture, action, expected and
observed focus, visible indicator, active dialog and evidence for each step.
Use keyboard input throughout. Check both the settled destination and the
focus event sequence. An immediate match can precede a later escape.

| Action | Expected in this fixture | Actual / evidence |
|---|---|---|
| Tab to Edit row, press Enter | Outer editor opens with focus on Details | |
| Press Enter on Details | Inner dialog opens on its first control | |
| Tab and Shift+Tab through boundaries | Neither outer controls nor background page receive focus while inner is modal | |
| Escape once | Only inner closes. Details regains focus in the outer editor | |
| Tab to Refresh and activate it | Focus remains within the outer editor through rerender | |
| Escape with Edit row intact | Focus returns to Edit row | |
| Repeat from reset with Refresh removing Edit row | After outer close, focus reaches the agreed successor, here Next row | |

Before running, identify a meaningful successor for the actual workflow.
If Refresh itself disappears, specify a surviving in-dialog destination.
If the last row is deleted, choose a reachable fallback before testing.
Exercise a visible Close control as well as Escape where supported.

Negative control in a disposable fixture only: closing the inner dialog
also closes the outer. Check the outer remains open through the next Tab.
Reject the sequence even if focus briefly returned to Details. Save the
first divergence and the next observed target. Assess focus visibility,
obscuration and screen reader announcements manually on supported platforms.
A DOM focus trace alone leaves those checks open.
