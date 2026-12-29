# The owner's rules for every Claude Code session

These rules come from the `claude-session-kit` repository and reach every session: a cloud session's environment
installs them at start, and the laptop keeps a local copy that it refreshes when it is online. The working
agreement below is the full text; the session skills beside it (`finish-a-session`, `orchestrate-wave`,
`stuck-work-sweep`, `process-review`, `security-check`, `feature-review`, `ideas-review`, `ui-review`,
`update-user-guide`) hold the procedures.

- **A repository's own `CLAUDE.md` and its own skills win over this file.**
- **One source.** Never edit the installed copy (`~/.claude/CLAUDE.md` or the installed skills): the next install
  overwrites it. A rule or lesson that would help in *every* repository goes to `claude-session-kit` as a pull
  request (`global/CLAUDE.md` for a rule, the skill's own file for a procedure), from whichever session learned
  it, laptop or cloud; say so to the owner, who merges it. A lesson about one repository stays in that repository.
- Where the working agreement says "beside this file", that is the `working-agreement` skill's folder
  (`repo-profile.md` is there).
- **`claude-session-kit` is public.** Nothing personal or secret goes into it, in a file, a commit message or a
  pull request: no names of people, addresses, email, phone numbers, account or device details, no keys, tokens or
  passwords, no private project's code, data or findings. Write a lesson in general terms ("a scheduled run had no
  repository attached"), never with who, where or which account. Run `python3 checks/privacy_check.py --staged`
  before every commit there; CI runs the same check and a pull request can't merge without it. The check can't
  recognise a name or a place, so read the diff as well.
- **Offline is fine.** If `claude-session-kit` can't be reached, the copy already installed is the one to use.

