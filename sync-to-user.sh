#!/usr/bin/env bash
# Sync this repo's data-analysis-skills into user-level agent-host skills dirs.
#
# Mirrors `skills/data-analysis-skills/` with `rsync --delete` so SKILL.md and its
# assets/ scripts/ industries/ references/ evals/ resources stay together in the
# installed skill.
#
# Targets (user-level):
#   - Claude Code: ~/.claude/skills/data-analysis-skills      (always)
#   - Codex CLI:   ~/.codex/skills/data-analysis-skills       (only when ~/.codex/ exists)
#   - WorkBuddy:   ~/.workbuddy/skills/data-analysis-skills   (only when ~/.workbuddy/ exists)
#
# The three hosts do not read each other's skill directories — install into every
# host you actually use. The package itself is host-neutral: SKILL.md names the
# task-list tool (TodoWrite / update_plan / …) and the structured-questioning tool
# (AskUserQuestion / …) only as examples, and degrades both to plain text where a
# host provides neither.
#
# Project-level installs are not covered by the defaults — point the matching env
# var at the full skill directory, e.g. <proj>/.agents/skills/data-analysis-skills.
# rsync deletes files absent from the source there. WorkBuddy user level is
# ~/.workbuddy/skills/, but project level is <proj>/.codebuddy/skills/ (the
# underlying CodeBuddy-kernel name), NOT <proj>/.workbuddy/skills/.
#
# Usage (from anywhere):
#   bash /path/to/data-analysis-skills/sync-to-user.sh
#
# Destinations (override with env vars if your skills live elsewhere):
#   DATA_ANALYSIS_CLAUDE_SKILL     (default ~/.claude/skills/data-analysis-skills)
#   DATA_ANALYSIS_CODEX_SKILL      (default ~/.codex/skills/data-analysis-skills)
#   DATA_ANALYSIS_WORKBUDDY_SKILL  (default ~/.workbuddy/skills/data-analysis-skills)

set -euo pipefail
unset CDPATH

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_SKILL="$SCRIPT_DIR/skills/data-analysis-skills"

CLAUDE_SKILL="${DATA_ANALYSIS_CLAUDE_SKILL:-$HOME/.claude/skills/data-analysis-skills}"
CODEX_SKILL="${DATA_ANALYSIS_CODEX_SKILL:-$HOME/.codex/skills/data-analysis-skills}"
WORKBUDDY_SKILL="${DATA_ANALYSIS_WORKBUDDY_SKILL:-$HOME/.workbuddy/skills/data-analysis-skills}"

if [[ ! -f "$SRC_SKILL/SKILL.md" || ! -s "$SRC_SKILL/SKILL.md" ]]; then
  echo "error: SKILL.md not found at $SRC_SKILL/SKILL.md" >&2
  exit 1
fi
if [[ ! -f "$SRC_SKILL/assets/report_template.html" || ! -s "$SRC_SKILL/assets/report_template.html" ]]; then
  echo "error: report_template.html not found at $SRC_SKILL/assets/report_template.html" >&2
  exit 1
fi
# Earlier releases injected JSON directly and did not ship a renderer.
renderer="$SRC_SKILL/scripts/render_report.py"
if grep -Fq 'scripts/render_report.py' "$SRC_SKILL/SKILL.md" &&
    [[ ! -f "$renderer" || ! -s "$renderer" || -L "$renderer" ]]; then
  echo "error: missing or invalid renderer at $renderer" >&2
  exit 1
fi

# Physical source path, for the self-sync guard below.
SRC_REAL="$(cd "$SRC_SKILL" && pwd -P)"

# Look at the leaf itself before following it. A developer may have linked a
# host to another checkout, where --delete would remove local work.
check_destination() {
  local dest="$1" real contents
  if [[ "$dest" -ef "$SRC_REAL" ]]; then return 0; fi
  case "${dest##*/}" in
    ''|.|..|skills) return 1 ;;
  esac
  [[ ! -L "$dest" ]] || return 1
  mkdir -p -- "$dest" || return 1
  real="$(cd -- "$dest" && pwd -P)" || return 1
  [[ "$real/" != "$SRC_REAL/"* && "$SRC_REAL/" != "$real/"* ]] || return 1
  contents="$(ls -A -- "$dest")" || return 1
  if [[ -n "$contents" ]]; then
    # An upgrade must identify the existing skill before deleting anything.
    [[ ! -e "$dest/.git" && -f "$dest/SKILL.md" && ! -L "$dest/SKILL.md" ]] || return 1
    # A matching example inside another skill's body is not its identity.
    awk '
      NR == 1 { if ($0 !~ /^---[[:space:]]*$/) exit 1; next }
      /^---[[:space:]]*$/ { closed = 1; exit }
      /^name:/ { matched = ($0 ~ /^name: data-analysis-skills[[:space:]]*$/) }
      END { exit !(closed && matched) }
    ' "$dest/SKILL.md" || return 1
  fi
}

hosts=(claude)
targets=("$CLAUDE_SKILL")

# Codex / WorkBuddy: skip rather than silently creating a host config dir on a
# machine where that host isn't installed.
if [[ -n "${DATA_ANALYSIS_CODEX_SKILL:-}" || -d "$HOME/.codex" ]]; then
  hosts+=(codex)
  targets+=("$CODEX_SKILL")
else
  echo "  codex:      skipped (~/.codex not found)"
fi

if [[ -n "${DATA_ANALYSIS_WORKBUDDY_SKILL:-}" || -d "$HOME/.workbuddy" ]]; then
  hosts+=(workbuddy)
  targets+=("$WORKBUDDY_SKILL")
else
  echo "  workbuddy:  skipped (~/.workbuddy not found)"
fi

# Check every target before starting the first mirror.
for i in "${!targets[@]}"; do
  dest="${targets[i]}"
  while [[ "$dest" == */ ]]; do dest="${dest%/}"; done
  if ! check_destination "$dest"; then
    printf 'error: unsafe or unavailable %s skill directory: %s\n' "${hosts[i]}" "${targets[i]}" >&2
    exit 1
  fi
  targets[i]="$dest"
done

echo "synced:"
echo "  src:        $SRC_SKILL"
for i in "${!targets[@]}"; do
  dest="${targets[i]}"
  if [[ "$dest" -ef "$SRC_REAL" ]]; then
    printf '  %-11s %s  (symlink to source — already live, skipped)\n' "${hosts[i]}:" "$dest"
    continue
  fi
  # An equal-length version change can have the same modification time.
  rsync -a --checksum --delete -- "$SRC_SKILL/" "$dest/"
  printf '  %-11s %s\n' "${hosts[i]}:" "$dest"
done

echo
echo "note: open a NEW session in each host to pick up the change."
