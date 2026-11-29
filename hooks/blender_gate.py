"""The Blender gate: a PreToolUse hook on the Blender MCP tools (mcp__blender__*), part of the blender-work plugin.

Part of Claude Blender Helper by Low-Key Lemon Games™ (MIT licence).

Every piece of Blender work goes through the blender-work skill: a brief, reference images the user approves,
prototypes, the judge, the user's review. This hook makes sure the first two steps happened before anything is
built: it refuses the Blender tools that change or add things unless this session has an active batch whose brief
says the references are approved (or waived by the user).

- Looking is always allowed: get_scene_info, get_addon_status, look (and the harmless disable_telemetry and
  record_trajectory_feedback).
- Everything else (execute_blender_code, import_asset, search_assets, generate_3d, generate_gaussian_world and
  any tool added later) needs, in the project folder:
    .claude/blender-batch/<session id>.txt  - one line: the brief's path (from the project folder, or absolute)
    that brief                              - a line starting "References: approved" or "References: waived"
                                              (bold markers allowed: "**References:** approved by the user, ...")
- The <session id> is printed in the refusal, so Claude can write the pointer file. Add .claude/blender-batch/ to the
  project's .gitignore. It is per session, so batches running in parallel sessions don't unlock each other.

Reads the hook's JSON on stdin; prints a deny decision as JSON, or nothing (exit 0) to let the call through. If the
script itself fails, it refuses (fails closed).
"""
import json, os, re, sys

ALWAYS_ALLOWED = {"get_scene_info", "get_addon_status", "look", "disable_telemetry", "record_trajectory_feedback"}
APPROVED = re.compile(r"^[^\w\n]*references[^\w\n]*(approved|waived)\b", re.IGNORECASE | re.MULTILINE)


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": reason}}))
    sys.exit(0)


def main():
    data = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    tool = data.get("tool_name", "")
    short = tool.split("__")[-1]
    if not tool.startswith("mcp__blender__") or short in ALWAYS_ALLOWED:
        return
    session = data.get("session_id") or "unknown"
    root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
    pointer = os.path.join(root, ".claude", "blender-batch", session + ".txt")
    how = (" Follow the blender-work skill: write the batch's brief from its brief-template.md, find reference "
           "images, show the user the contact sheet and wait for their yes. Then write the line "
           "'References: approved by the user, <date>' in the brief, and write the brief's path as the only line "
           f"of .claude/blender-batch/{session}.txt in the project folder. "
           "Looking (get_scene_info, get_addon_status, look) is always allowed.")
    if not os.path.isfile(pointer):
        deny(f"Blender gate: no active Blender batch in this session (session id {session}), so {short} is refused."
             + how)
    with open(pointer, encoding="utf-8-sig") as f:
        brief_rel = f.readline().strip().strip('"')
    brief = brief_rel if os.path.isabs(brief_rel) else os.path.join(root, brief_rel)
    if not brief_rel or not os.path.isfile(brief):
        deny(f"Blender gate: the active batch points at '{brief_rel}', which doesn't exist, so {short} is refused."
             + how)
    with open(brief, encoding="utf-8-sig") as f:
        text = f.read()
    if not APPROVED.search(text):
        deny(f"Blender gate: the brief {brief_rel} has no 'References: approved' line yet, so {short} is refused. "
             "Show the user the reference contact sheet and wait for their yes before marking it approved "
             "(or 'References: waived by the user, <reason, date>' only if the user said to skip references).")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:  # a broken gate refuses rather than lets everything through
        deny(f"Blender gate: the hook script failed ({type(e).__name__}: {e}); fix the blender-work plugin's "
             "hooks/blender_gate.py.")
