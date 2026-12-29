#!/bin/bash
# Installs the global rules and the session skills from this checkout into Claude Code's user folder.
#
#   bash install.sh [folder that holds the repository checkouts]
#
# - ~/.claude/CLAUDE.md is written only when it is missing or was written by this script (its first line says so).
#   A file of the owner's own is left alone.
# - Each skill goes to ~/.claude/skills/<name>, unless a checkout has its own .claude/skills/<name> (the
#   repository's own skill wins) or a skill of that name is there that this script didn't install.
# - SESSION_KIT_SKILLS=0 installs the rules only (for a machine that gets the skills as a plugin instead).
# - Never fails the caller: a session must still start when something here goes wrong.
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
WORK="${1:-$PWD}"
MARK='<!-- Installed by claude-session-kit: do not edit here, change global/CLAUDE.md in that repository. -->'

mkdir -p "$DEST/skills" || { echo "session-kit: cannot write $DEST"; exit 0; }

f="$DEST/CLAUDE.md"
if [ ! -e "$f" ] || [ "$(head -n 1 "$f")" = "$MARK" ]; then
  {
    echo "$MARK"
    cat "$SRC/global/CLAUDE.md"
    awk 'n >= 2 { print } /^---$/ { n++ }' "$SRC/skills/working-agreement/SKILL.md"
  } > "$f.tmp" && mv "$f.tmp" "$f" && echo "session-kit: wrote $f"
else
  echo "session-kit: $f is the owner's own file, left as it is"
fi

[ "${SESSION_KIT_SKILLS:-1}" = 0 ] && exit 0
for d in "$SRC"/skills/*/; do
  name="$(basename "$d")"
  if compgen -G "$WORK/.claude/skills/$name" > /dev/null || compgen -G "$WORK/*/.claude/skills/$name" > /dev/null; then
    echo "session-kit: $name skipped, a repository here has its own"
    continue
  fi
  t="$DEST/skills/$name"
  if [ -e "$t" ] && [ ! -e "$t/.session-kit" ]; then
    echo "session-kit: $name skipped, $t is not this script's"
    continue
  fi
  rm -rf "$t.new" && cp -r "$d" "$t.new" && touch "$t.new/.session-kit" && rm -rf "$t" && mv "$t.new" "$t" \
    && echo "session-kit: installed $name"
done
exit 0
