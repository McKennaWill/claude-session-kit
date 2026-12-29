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

## How it reaches a session

- **Cloud sessions**: the environment's setup script clones this repository (it is public for that reason) and runs
  `install.sh`, which writes `~/.claude/CLAUDE.md` from `global/CLAUDE.md` plus the working agreement, and copies
  the skills to `~/.claude/skills/`. A repository's own skill of the same name is left to win. The lines for the
  setup script:

  ```bash
  rm -rf /tmp/session-kit
  git clone -q --depth 1 https://github.com/McKennaWill/claude-session-kit /tmp/session-kit \
    && bash /tmp/session-kit/install.sh "$PWD" || echo "session-kit: not installed"
  ```
- **The laptop**: keeps a clone, pulls it daily and at sign-in, and runs the installer after a pull that worked.
  Offline, the pull fails and the copy already installed stays in use. Set-up: `docs/laptop-setup.md`.
- **As a plugin** (`/session-kit:<skill>`): the same folder is a Claude Code plugin and can be saved to the Claude
  account from a session on a computer.

## Lessons

A rule or lesson that would help in every repository comes here by pull request, from whichever session learned
it. One about a single repository stays in that repository.

## Keeping it clean (this repository is public)

- `python3 checks/privacy_check.py` looks through every file and every commit for secrets (keys, tokens, private
  keys, passwords with a value), personal details (email addresses, phone numbers, a person's folder in a path,
  network addresses), files that usually hold secrets, binary files, and commits made under a real email address.
  `--staged` checks only what is about to be committed. It prints where, never the matched text.
- CI runs it on every pull request and on `main`; `main` takes changes only by pull request with that check green.
- GitHub's own secret scanning and push protection are on as a second net.
- No pattern recognises a person's name, a street or a private project: the rule in `global/CLAUDE.md` and reading
  the diff cover those.

## Changing a skill

By pull request to this repository, from whichever session found the need (the rule is in
`skills/working-agreement/SKILL.md` → *This kit's own rules, skills and lessons*). Raise `version` in
`.claude-plugin/plugin.json`. Once merged, the next new cloud session has it; the laptop has it after its next
pull; a copy saved to the Claude account as a plugin has it only after it is saved again.
