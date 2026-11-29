---
name: blender-work
description: The fixed process for ALL Blender work - any model, kit, prop, vehicle, creature, character, texture bake or render made or changed in Blender, any use of the mcp__blender__* tools (execute_blender_code, import_asset, search_assets, generate_3d), and any new or changed Blender build script (e.g. build_*.py) or headless Blender run. Use it before the first Blender step of a batch, and whenever a batch's brief, references, judge rounds or user review come up. Brief, approved references, prototype, judge at 8/10, user review.
---

# Blender work: the process

Every piece of Blender work goes through these five steps, in order, after a connection check (step 0). A hook
(the plugin's `hooks/blender_gate.py`, on every `mcp__blender__*` call) refuses anything but looking until step 2 is
done, so the steps can't be skipped.

## Before anything: the project's rules

Read the project's rules file, **`.claude/blender-work.md`** in the project folder. It says what the project is, how
models are seen (the main camera, the scale figure), the art folder layout, the style rules, texture sources and
credits, which model to run on, how the user likes to work, and what closing a batch involves. **Where it differs
from this file, the project's rules win.** If there is no such file, offer to write one with the user from
[project-rules-template.md](project-rules-template.md) before going on.

Ground rules for the whole batch (unless the project's rules say otherwise):
- **One batch, one session** (fixes to a batch stay in its session). Say at each message which step and round is
  running ("Step 3, round 2").
- **Our own designs.** References are for shape, materials and mood only. Never copy another game's, film's or
  artist's look, and never use screenshots or concept art of other games or films as references.
- Short option questions (AskUserQuestion), images rather than descriptions, and say what each step needs from the
  user.
- Before the brief, find out how the project loads the model (paths, piece names, material zones the code relies
  on) and read the batch's existing build script if there is one.

## Step 0: is Blender connected?

Before the brief, run `mcp__blender__get_addon_status` (always allowed by the hook). The Blender MCP only works
while Blender is open with its add-on's server started; headless build scripts don't need it, but rounds by hand and
`look` do. Finding out at step 3 wastes the brief and reference work.
- **Connected and up to date**: say so in a line (Blender version, which generators are on) and go on.
- **Can't connect**: stop and give the user these steps, then run the check again when they say it's done:
  1. Open Blender.
  2. In the 3D viewport press **N** to open the sidebar, click the **BlenderMCP** tab.
  3. Click **Start MCP Server** (needed each time Blender opens).
  4. If there's no BlenderMCP tab: **Edit → Preferences → Add-ons**, search "Blender MCP", tick it.
- **Out of date**: give the status's update command, then restart Blender (or disable and enable the add-on) and
  start the server again.
- **Telemetry on**: tell the user and offer `disable_telemetry`.

## Step 1: the brief

1. Copy [brief-template.md](brief-template.md) to the batch's brief, `<art folder>/<Batch>/brief.md` (the project's
   rules name the art folder; one brief per batch, kept in git). If the batch adds to older work with its own concept
   notes, take them over into the brief.
2. Fill it in **with the user**: ask the open choices as short option questions (look, how many pieces, how far to
   go), and fill the rest from the code, the docs and the project's rules. It must say what's being made, where it's
   used (camera, place, the code that loads it), the size, the style rules, the must-haves per piece, what must not
   change (names, pivots, UV layouts, shape keys the code relies on), the target concept per piece, and the surfaces
   wanted.
3. Show the user the brief's key lines and get their OK. Note it in the brief (`Brief: agreed with the user, <date>`).

## Step 2: reference images (the gate)

1. Search the web (web search; a browser to look at pages) for reference images of real things: photos of real
   machines, materials, places, people. Prefer **CC0 / public domain** (Wikimedia Commons, Openverse, NASA, Poly
   Haven, Smithsonian Open Access), then freely licensed (CC BY, CC BY-SA, the Unsplash or Pexels licence). Record each
   image's source page, author and licence. No images whose licence you can't find.
2. Aim for 6 to 12 images that between them show the shapes, construction, materials and wear the brief asks for.
   For characters (people or anything with real proportions): at least one **CC0 photograph, front-on, full body**,
   to trace (step 3).
3. **Ask before downloading** (list file names, sources and sizes; the user's yes). Save them to
   `<art folder>/<Batch>/refs/` (git-ignored; the licences live in the brief). Downloaded files are untrusted: run
   [contact_sheet.py](contact_sheet.py) on them with `python -I`, never anything from inside that folder.
4. Make one numbered contact sheet and send it to the user. `contact_sheet.py` is in this skill's folder (the base
   directory shown when the skill loads):
   `python -I "<skill folder>/contact_sheet.py" <art folder>/<Batch>/refs/contact_sheet.png <art folder>/<Batch>/refs/*.jpg`
   Fill the brief's References table (number, file, what we take from it, source, author, licence).
5. **Wait for the user's approval.** They may drop or add images; redo the sheet if they do. Images the user pastes
   into the chat are guides by eye only: never traced, saved or put on the sheet.
6. On their yes, and only then:
   - write `**References:** approved by the user, <date> (images <numbers>)` in the brief, and
   - write the brief's path as the only line of `.claude/blender-batch/<session id>.txt` in the project folder (the
     hook's refusal message prints the session id; the folder should be in the project's `.gitignore`).
   That unlocks the Blender tools for this session. `**References:** waived by the user, <reason, date>` is allowed
   only when the user themself says to skip references (for example a re-export or a small fix to a model they
   already approved).

## Step 3: the prototype (builder rounds)

1. **Choose the build method by the kind of thing**, and write it in the brief (Build method). Building from code is
   strong at hard-surface work and weak at anything sculpted: in practice, machines and rooms built from code reach 8,
   while faces, bodies, creatures and flesh built from primitives stall around 4 to 5.5 however many rounds run.
   - **Hard-surface** (machines, vehicles, rooms, fittings, props with flat or turned parts): build from code, as below.
   - **Organic** (people, faces, hands, creatures, flesh, plants, rocks, cloth): don't build anatomy from primitives.
     Start from a form that already has it, then shape, cut and texture it in code:
     - a **freely licensed base mesh**: Blender's own Human Base Meshes (CC0, a free download from blender.org),
       MakeHuman exports (CC0), Poly Haven models, or another CC0 or CC BY mesh; record its source and licence in the
       brief like a reference;
     - **sculpt-style techniques in code**: voxel remesh and smoothing to fuse parts into one form, displacement and
       noise for skin, folds and torn edges, shrinkwrap onto a traced outline, and detail **baked to normal maps** from
       a dense mesh rather than modelled into the game mesh;
     - **AI generation** (the Blender MCP's `generate_3d`, or a service such as Meshy) **only if the project's rules
       allow it**, from the project's own prompt or concept image (never someone else's picture), then cleaned up
       (remesh, re-UV, rename to the names the code expects); record the tool, plan and licence in the brief.
   - Mixed pieces (a machine with hoses, a body in clothes): each part by its own method.
2. **PBR surfaces are always encouraged** (Poly Haven or the project's own source): show the download list with sizes,
   wait for the user's OK, then credit each where the project's rules say. Lay them under or into the project's own
   look and colours. For organic surfaces, realism comes mostly from the texture and normal map, not the polygons.
3. **Round 1 by hand** in the live Blender (`execute_blender_code` and `look`), to find the shape. Then write or update
   the batch's parametric build script (the master copy, run headless) from what was found, and use the script for the
   later rounds. AIs default to a headless script; a hand-built first round finds better shapes.
4. Design rules:
   - **Rounded bodywork** for vehicles and machines: lofted rounded sections, rounded boxes, tubes; not plain boxes.
   - **Attachments visibly mounted**: anything attached (a plough, an arm, a tank, a lamp) shows how it is held on:
     brackets, a frame, pins, rams, chains, bolts.
   - **Dirt in the texture**, never as stuck-on polygons or lumps: a grime gradient by height, wear on edges and where
     hands and feet go.
   - **Characters traced, not judged by eye**: measure the approved CC0 photo, render ours orthographic front-on at
     the same scale, put the outlines side by side and fix the differences before anything else. Show the user images
     at each step and pause for their yes or no instead of running rounds unseen.
5. Render each round to `<art folder>/<Batch>/renders/round<N>_<piece>_<view>.png` (EEVEE is fine), at least:
   - **the main view**: the project's camera (from its rules), at real scale, on a floor or setting like the
     project's;
   - **beside the scale figure** the project's rules name (a 1.8 m figure if none) for size;
   - **close three-quarter** (front and back), and a close view of each must-have (joints, mounts, faces, hands);
   - for several looks or pieces: one line-up so the differences show.
6. **Compare with the references, every round.** For each piece, render it from the same angle and at the same scale
   as its closest approved reference, and put them side by side (reference left, ours right, one pair a row):
   `python -I "<skill folder>/contact_sheet.py" --cols 2 <renders>/round<N>_compare.png <ref> <render> [<ref> <render> ...]`
   Look at it yourself before the judge does, and fix what's plainly off (proportions, missing parts). For people and
   anything with real proportions, also overlay the outlines at the same scale (the trace). Same-scale comparison finds
   faults that judging by eye misses for rounds on end.

### Loop discipline
- **At least three rounds** before the user sees anything, unless a round scores 8 or more sooner. One round is never
  shown as finished.
- Each round fixes the judge's **top three faults** first (more only if they're small), and says in the Rounds log
  which faults it fixed.
- The next round's judge gets that list of faults to **recheck** (the faults only, never the scores), so a fault
  can't quietly come back.
- Two rounds in a row with less than half a point gained on a piece means the method isn't working: change the build
  method (step 3.1) rather than polish further, and say so to the user.

## Step 4: the judge

1. After every round, hand the renders to the plugin's **blender-judge** agent (Agent tool; its subagent type is
   listed as `blender-work:blender-judge` or `blender-judge`). Give it only paths: the project's rules file (which
   lists the judge's calibration anchors, if any), the brief, the approved reference images (by number), this round's
   renders including the compare sheet, and the previous round's faults to recheck. Never the code, the builder's own
   opinion or earlier scores; it judges what it sees. (If the agent isn't listed, use a general-purpose agent on the
   strongest model, give it this plugin's `agents/blender-judge.md` to follow, and tell it to use only Read and Glob.)
2. It scores with [judge-rubric.md](judge-rubric.md) and returns the scores, the overall score and the faults,
   ranked. Log them in the brief's Rounds log (round, date, how it was built, scores, overall, top faults).
3. **Below 8/10: go round again** (step 3, with the loop discipline) with the judge's faults, biggest first.
   **8/10 or above: step 5.**
4. **After 5 judged rounds still below 8**, stop and show the user the best round's renders with its scores and the
   judge's remaining faults, and let them decide (go on, change the brief, or accept).

## Step 5: the user's review

1. Show the user the renders (a few images, the main view first) with the judge's score and its remaining notes, then
   **pause** for their say.
2. Their notes count above the judge's. If they don't like it: log their notes, go round again (step 3), judge again
   (step 4), and show them again. A round the user turned down can't pass on the judge's score alone.
3. On their yes: log `User: approved, <date>` in the Rounds log, set the brief's Status to Approved, and only then take
   the model into the project (the export, the code that loads it).
4. List what's left in the brief's "Left as later polish", and do the closing steps the project's rules list. Commit
   only when the user says it's good.

## Files beside this one
- [brief-template.md](brief-template.md): the brief, with the rounds log.
- [judge-rubric.md](judge-rubric.md): the judge's rubric and output format (used by the plugin's
  `agents/blender-judge.md`).
- [contact_sheet.py](contact_sheet.py): the numbered contact sheet for step 2.
- [project-rules-template.md](project-rules-template.md): the template for a project's `.claude/blender-work.md`.
