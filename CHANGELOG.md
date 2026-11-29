# Changelog

What changed in Claude Blender Helper, newest first. Each commit bumps the last number of the version
(`.claude-plugin/plugin.json`, by `tools/git-hooks/pre-commit`); a new minor or major is set by hand.

## 1.1.1 (29 Nov 2026)
- The marketplace listing names the developer (Low-Key Lemon Games™), with the homepage, licence and category, so
  the plugin manager doesn't show "Unknown developer".

## 1.1.0 (29 Nov 2026)
- The build method is chosen by the kind of thing: hard-surface from code; organic (people, faces, creatures, flesh)
  from a CC0 base mesh, sculpt-style methods (voxel remesh, displacement, baked normal maps) or, if the project's rules
  allow it, AI generation.
- A compare sheet every round: the reference beside our render at the same angle and scale
  (`contact_sheet.py --cols 2`).
- Loop discipline: at least three rounds before the user sees it unless one scores 8; each round fixes the judge's
  top three faults; the next judge rechecks them; two flat rounds mean change the method.
- The judge calibrates against anchor renders listed in the project's rules, and reports its rechecks.
- Templates: Build method and Faults fixed in the brief; Generated models and Judge anchors in the project rules.
- Version numbers again, bumped on every commit by a git hook, and this changelog.

## 1.0.0 (29 Nov 2026)
- The blender-work plugin: the skill (brief, approved references, prototype, judge at 8/10, user review), the brief
  and project-rules templates, the judge's rubric, `contact_sheet.py`, the blender-judge agent, and the gate hook that
  refuses Blender changes until a batch's references are approved.
- README, MIT licence. By Low-Key Lemon Games™.
