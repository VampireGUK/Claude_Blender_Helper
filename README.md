# Claude Blender Helper

<img src="docs/low-key-lemon-games.jpg" alt="Low-Key Lemon Games" width="140" align="right">

By **Low-Key Lemon Games™**.

A [Claude Code](https://claude.com/claude-code) plugin that puts Blender work done through a Blender MCP server
(tools named `mcp__blender__*`) through a fixed, enforced process:

1. **Brief**: you and Claude write a brief for the batch (what's made, where it's used, size, style, must-haves).
2. **Reference images**: Claude finds freely licensed reference photos (CC0 first, sources and licences recorded),
   shows you a numbered contact sheet, and waits for your approval.
3. **Prototype**: the first round by hand in the live Blender, then a parametric build script; PBR surfaces
   encouraged.
4. **Judge**: an independent judge agent scores each round's renders against the brief and the references with a
   fixed rubric. Below 8/10 it goes round again; after 5 rounds under 8 you see it anyway.
5. **Your review**: your notes count above the judge's. Every round's scores and notes are logged in the brief.

A **hook** makes the process stick: Blender MCP calls that change things (running code, importing, generating) are
refused until the batch's brief says the references are approved. Looking at the scene always works.

## What's in it
| Path | What it is |
|---|---|
| `skills/blender-work/SKILL.md` | The process, step by step |
| `skills/blender-work/brief-template.md` | The brief, with a rounds log |
| `skills/blender-work/judge-rubric.md` | The judge's nine criteria, caps and output form |
| `skills/blender-work/contact_sheet.py` | Makes the numbered reference contact sheet (needs Pillow) |
| `skills/blender-work/project-rules-template.md` | Template for your project's own rules |
| `agents/blender-judge.md` | The judge agent (Read and Glob only) |
| `hooks/blender_gate.py`, `hooks/hooks.json` | The gate on `mcp__blender__*` tools |

## Install
In Claude Code:
```
/plugin marketplace add VampireGUK/Claude_Blender_Helper
/plugin install blender-work@claude-blender-helper
```
Or for a whole project, in its `.claude/settings.json`:
```json
{
  "extraKnownMarketplaces": {
    "claude-blender-helper": { "source": { "source": "github", "repo": "VampireGUK/Claude_Blender_Helper" } }
  },
  "enabledPlugins": { "blender-work@claude-blender-helper": true }
}
```
That only declares it: each person still installs it once (the `/plugin` commands above, or in the Claude desktop app the **+** by the prompt box, then **Plugins**). Add `"autoUpdate": true` beside `"source"` to pull new versions automatically.
Needs Python on the PATH as `python` (the hook and the contact sheet), and Pillow for the contact sheet.

## Set up a project
1. Write `.claude/blender-work.md` in your project from `project-rules-template.md`: what the project is, how models
   are seen (main camera, scale figure), where art goes, style rules, texture sources and credits. Claude offers to
   write it with you the first time if it's missing.
2. Add to the project's `.gitignore`:
   ```
   .claude/blender-batch/
   <art folder>/*/refs/
   ```
   The first is the gate's per-session unlock files; the second keeps downloaded reference images out of git (their
   licences are recorded in each brief).

Briefs, references and renders live in your project, never in this plugin.

## How the gate unlocks
When you approve the references, Claude writes `**References:** approved by the user, <date>` in the brief and the
brief's path into `.claude/blender-batch/<session id>.txt`. The hook checks both before every Blender call that
changes something. `**References:** waived by the user, <reason>` is for when you say to skip references (a
re-export, a small fix).

## Versions
Each commit is a new version (`version` in `.claude-plugin/plugin.json`), so installed copies pick up every change.
What changed is in [CHANGELOG.md](CHANGELOG.md). Working on the plugin? Turn on the version hook once per clone:
`git config core.hooksPath tools/git-hooks`. It bumps the last number on every commit; set a new minor or major by
hand.

## Who made it
Made by **Low-Key Lemon Games™**, a one-person studio, with AI assistance. Built for our own game work and shared in case it helps
others.

## Licence
MIT: see [LICENSE](LICENSE). The Low-Key Lemon Games™ name and logo are trademarks and aren't covered by the MIT licence.

© 2026 Low-Key Lemon Games™
