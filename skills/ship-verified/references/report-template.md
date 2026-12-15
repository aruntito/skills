# Release verification report

Copy this shape. Keep each line tied to evidence you checked yourself.

```markdown
## Verdict
Not verified. PR #42 is merged, but production is still serving the previous commit.

## Verified
- Source: main at a1b2c3d on the remote host; PR #42 merged into main.
- CI: run 12345 for a1b2c3d, 4 suites started and finished, 212 tests, 0 failures.
- Deploy route: production builds from main through the Git integration.
- Live: production reports version 1.4.1 (commit 9f8e7d6), not 1.4.2 (a1b2c3d).

## Agent-reported
- "Theme fixed on all pages" (coding agent). Not yet checked route by route.

## Untested / broken
- /support checked signed out only; signed-in view not checked.
- Mobile header not compared against desktop.

## Next / decision needed
Trigger the production deploy of a1b2c3d, or wait for the scheduled build.
Rollback: redeploy 1.4.1 (9f8e7d6). No migration in this release.
```

Rules for the report:

- One verdict line first. No verdict means no verification happened.
- Every "Verified" line names its evidence: commit, CI run, route, version or timestamp.
- Anything you did not check yourself goes under "Agent-reported", never "Verified".
- Name broken and untested items individually. Do not bury them in a general claim.
- End with the exact decision or step that is missing, and who owns it.
