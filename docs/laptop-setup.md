# Opening prompt: set the laptop to read claude-session-kit

Model: Sonnet 5.6 (claude-sonnet-5-6), recommended for a small set-up that follows these steps; the owner confirms
it by picking it when starting the session. Check your own model first and stop if it differs.

Run this in a Claude Code session **on the owner's Windows laptop**, with the owner there for the questions.

Goal: the laptop's global rules and session skills come from `https://github.com/McKennaWill/claude-session-kit`
(public), refreshed when the laptop is online, and the last good local copy is used when it is not.

1. **Look before changing anything.** Take stock of `%USERPROFILE%\.claude\` (`CLAUDE.md`, `skills\`, the
   permissions and hooks in `settings.json`), the laptop's own scheduled Claude tasks, and the open Claude Code
   sessions and git worktrees, each with its branch and any uncommitted or unpushed work. Tell the owner what is
   there; this list stays in the chat, never in the kit.
   - **Save the work first.** With the owner's yes, push what exists only on the laptop to its own repository before
     anything is replaced. Leave work that a running session is still changing to that session.
   - **Sort laptop-only skills and lessons.** General ones go to the kit by pull request once it is cloned (in general terms, after
     `python3 checks/privacy_check.py --staged`); project ones stay in that project's repository.
2. **Clone** the repository to `%USERPROFILE%\claude-session-kit` (no sign-in needed).
3. **Merge the laptop's own global rules, once.** If the laptop has a `CLAUDE.md` of its own: sort its lines into
   (a) already in `global/CLAUDE.md` or the working agreement, (b) general and missing, (c) about this laptop only.
   Ask the owner about (b) one decision at a time, and put what they keep into `global/CLAUDE.md` by pull request.
   Keep (c) in a file the installer never touches and tell the owner where. Back the old file up beside it
   (`CLAUDE.md.before-session-kit`) before it is replaced; never delete it.
4. **Install.** `install.sh` is bash (Git for Windows has it). It writes `~/.claude/CLAUDE.md` only when the file is
   missing or its own, and copies skills only where no skill of that name exists. On the laptop the skills are
   better taken as the plugin (`/session-kit:<skill>`, so a repository's own `/finish-a-session` still wins): run
   the installer with `SESSION_KIT_SKILLS=0`, then save or install the plugin from the clone ("save this plugin to
   my account"; the owner answers one prompt). Say which way was used.
5. **Keep it fresh.** A Windows scheduled task, daily and at sign-in: `git -C <clone> pull --ff-only`, and only if
   that succeeded, the installer again. Offline, the pull fails, nothing is touched, and the installed copy stays.
   Show the owner the task's exact command before creating it, and how to remove it.
6. **Prove it.** Run the task once by hand online; then once with the network off (or the remote URL made
   unreachable for the test) and show that the installed files are unchanged. Start a new session in another
   folder and check it sees the rules.
7. **Move the sessions over.** A session started before the install keeps the rules it started with. List those
   still open and say which to finish first and which can simply be restarted; close none without the owner's yes.
   From then on a laptop session sends a general lesson to the kit as a cloud session does (working agreement,
   *This kit's own rules, skills and lessons*).
8. Report what was installed, what was backed up and where, the scheduled task's name, and anything left for the
   owner. Delete this file's line from the repository's to-do if there is one.
