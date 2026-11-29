# Blender work: <project name>'s rules

The project's own rules for the blender-work skill. Save as `.claude/blender-work.md` in the project folder. Where
these differ from the skill, these win. The judge reads this file too, so keep it about how things should look and
be made, not about the code.

## The project
- What it is (game, film, product...), its world and mood in two or three lines:

## How models are seen
- The main camera (angle, distance, what it sees most):
- Close views (if any: photo mode, trailer, cut-scenes):
- The scale figure for renders (e.g. a 1.8 m character):

## Where things go
- The art folder: batch briefs at `<art folder>/<Batch>/brief.md`, references in `<art folder>/<Batch>/refs/`
  (git-ignored), renders in `<art folder>/<Batch>/renders/`, build scripts:
- Where finished models go and what loads them:

## Style rules
- 

## Surfaces and credits
- Where PBR textures come from, how they're fetched, where they're credited:

## Generated models
- Are AI-generated meshes allowed (the Blender MCP's generate_3d, Meshy and the like), and for what? From whose
  prompts or images, on which plan, and how are they credited:

## Judge anchors
Two or three renders the user agrees are a known score, so the judge's scores mean the same from batch to batch.
Ideally one that passed (8) and one that didn't (about 5). Paths from the project folder.
| Score | Render | What it is |
|---|---|---|

## Model and working style
- Which Claude model runs Blender batches:
- How the user likes to work (questions, how much detail, when to pause):

## Closing a batch
- What else to update when a batch is done (changelog, docs, credits, commit rules):
