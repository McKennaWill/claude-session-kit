# session-kit

How the owner's Claude Code sessions work, in any repository. The skills began as one repository's own
(`.claude/skills/` in a household calendar project) and were made general: each holds a procedure, and the
repository holds its facts in a small profile file.

## Skills

| Skill | What it does |
|---|---|
| `working-agreement` | The standing rules every session follows, and the repo profile the others read |
| `finish-a-session` | End-of-session wrap-up: capture everything, look back for lessons, hand off, say when it is safe to archive |
| `orchestrate-wave` | Run several items side by side, each in its own child session, with one session coordinating |
| `stuck-work-sweep` | Report-only look for work that sessions left behind: unmerged green pull requests, red CI, stale claims |
| `process-review` | How the sessions themselves worked: coordination, speed, tokens, CI minutes |
| `security-check` | A defensive check of the repository's own code and a local test instance |
| `feature-review` | What shipped and what is left, against the competition; a proposed order for the owner |
| `ideas-review` | One topic in turn, a few ranked ideas, only the picked ones reach the backlog |
| `ui-review` | Accessibility scan, a by-hand pass on changed screens, small fixes, the rest filed by severity |
| `update-user-guide` | Keep the user guide in step, in the pull request that makes the visible change |

In a session they are called with the plugin's name in front: `/session-kit:finish-a-session`.

## The repo profile

Each repository may have `.claude/session-kit.md` saying where its backlog is, which checks to run, what may be
merged without asking, and where lessons and review logs go. The keys and the defaults are in
`skills/working-agreement/repo-profile.md`. With no profile a skill looks in the repository's own documents, then
falls back to the defaults, and offers to write the profile at its end.

## What wins

The owner in the session, then the repository's `CLAUDE.md` and its own skills of the same name, then the profile,
then this plugin.

## Changing a skill

Edit it here, raise `version` in `.claude-plugin/plugin.json`, and save the plugin to the Claude account again
(from a Claude Code session: "save this plugin to my account").
