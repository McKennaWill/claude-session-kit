# Opening prompt: set the laptop to read claude-session-kit

Model: Sonnet 5.6 (claude-sonnet-5-6), recommended for a small set-up that follows these steps; the owner confirms
it by picking it when starting the session. Check your own model first and stop if it differs.

Run this in a Claude Code session **on the owner's Windows laptop**, with the owner there for the questions.

Goal: the laptop's global rules and session skills come from `https://github.com/McKennaWill/claude-session-kit`
(public), refreshed when the laptop is online, and the last good local copy is used when it is not.

1. **Look before changing anything.** Read `%USERPROFILE%\.claude\CLAUDE.md` if it exists and list
   `%USERPROFILE%\.claude\skills\`. Tell the owner what is there.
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
7. Report what was installed, what was backed up and where, the scheduled task's name, and anything left for the
   owner. Delete this file's line from the repository's to-do if there is one.
