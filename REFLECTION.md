# Project reflection

Nimra Sabir · A02

## What the comparison revealed

Three protected examples fooled the extension-only baseline. A thesis draft looked temporary, a current log looked disposable and a backup looked like cache data. The folder and inventory checks prevented those mistakes on the supplied examples. In a real workspace, the agent would need independent evidence about which files can be rebuilt.

## What the safety tests revealed

Restoring a file can itself cause data loss if someone has created a new file at the original location. The restore test creates this conflict and checks that the new draft stays intact while the old copy remains in quarantine.

## Limitations and improvements

- The rule set and test examples were designed together. A separate set of previously unseen cases would show whether the rules generalize.
- The effort penalty is a chosen estimate. Measuring actual rebuild times could make the trade-off more realistic.
- The inventory and log are session-bound. A durable recovery system would need persistent records and a tested restart procedure.
- The demo assumes one user and stable paths during a move. Concurrent modifications and interruptions remain outside the tested scope.
- Quarantine offers reversibility without freeing physical disk space.
