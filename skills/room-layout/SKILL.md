---
name: room-layout
description: "Plan a home or one room to scale from measured or drawn sizes, check it against clearance and space rules, and hand over plans, fit checks and a schedule. Triggers: floor plan, room layout, furniture fit, house concept, renovation sketch, read this plan drawing. Not for an app or page layout (layout-grouping)."
disable-model-invocation: true
---

# Room layout

One model file holds the whole home or room in metres. The plans, the checks, the fit drawings, the schedule and a scene for a 3D tool are all made from it, so a change is one edit and a rerun. The tool is [floor_plan.py](floor_plan.py) in this folder: Python 3 standard library only, and nothing leaves the machine. For one rectangular room and a few boxes, the smaller [plan.py](plan.py) is enough (see the end of this file).

Use this workflow when the user selects it or specifically asks for this deliverable.

## Steps

1. Brief. Collect the kind of job (new house, apartment, one room, renovation), city and country, outline sizes, which side faces the street and which way is north, who lives there and their daily routine, must-haves, budget level and taste. Take these from the request, photos and files first. Ask once, in one batch, only what would change the plan, each question with a default; with no answer, use the defaults. A floor-plan image or PDF: follow [reading a plan](references/reading-a-plan.md). Done when `brief.md` lists every fact as said, measured, read from a drawing, or assumed.
2. Local rules. Setbacks, ground coverage, floor-area ratio, green area and height are set per lot by the local plan or zoning. Take them from the user or the local document; unknown stays unknown and is named in `brief.md`. The numbers the checker uses, and how sure each one is, are in [standards](references/standards.md). Done when each lot rule in the model has a source or is marked unknown.
3. Schemes. Read [craft](references/craft.md). Make two or three schemes that differ in structure: where the entry, stairs, wet rooms and open space sit. Each is a rough model with rooms, doors, windows and stairs only, drawn with `floor_plan.py`. A single room or a one-room home gets two layouts with the big furniture in. Show the plans with one recommended and why, then go on with it. Done when each scheme has a drawn plan and one line on what it gives up.
4. Plan. Complete the chosen model by the [plan format](references/plan-format.md); [courtyard-house.json](courtyard-house.json) is a full two-storey example. Run `python3 floor_plan.py --check MODEL` until it reports 0 FAIL. Done when every WARN left is in `brief.md` with the reason it stays.
5. Look. Draw it with `python3 floor_plan.py MODEL NEWDIR`, open every plan and every fit drawing (the floor you can reach, the free space at each item), read `fit.md`, and walk through the home with the questions at the end of [craft](references/craft.md). Write down what is wrong, fix the model, check again. Done after a full pass that finds nothing to change; the first pass always finds something.
6. Character. Set `style`, floors, wall colours and lighting from one idea tied to the place (craft, Character), then look again. Done when the idea fits in one sentence and every material follows from it.
7. Pictures, only when asked for. `scene.json` holds walls with their openings, rooms, items, roofs, the sun and suggested camera views in metres, ready to script into a 3D tool you have; rendering is outside this folder. Done when every final picture has been opened at full size and none shows specks in shadows or doorways, an object through a wall, or a black edge. A model exported for augmented reality is run through that format's own validator before it is sent.
8. Deliver. In the project folder: `brief.md`, the model, the plans and fit drawings, `fit.md`, `schedule.md`, any chosen pictures, and a one-page `README.md` with the idea in three sentences, what is assumed, the questions still open, and what a local architect or engineer must settle. Done when every number in the README can be found in the model or `schedule.md`.

## Rules

- This is concept design. Structure, foundations, drainage, electricity, fire safety and permits belong to a licensed person in that country; say so once in the README, next to the checker's structure and drain warnings. In an existing building no wall is removed on paper until someone has confirmed it carries nothing.
- Sizes, lot rules and prices are never invented. A price comes from a dated quote or source with its link; without one, give the quantities in `schedule.md` and stop there.
- Pictures show the plan as it is. Change the model, never the picture; a nicer angle that hides a problem is a fault.
- A home's plan and address stay on the user's machine unless the user asks to share them. AI image services and cloud renderers are paid and upload the design: use one only on request, after asking, with its cost.
- A changed rule in `floor_plan.py` gets a planted fault in its self-test, and `python3 floor_plan.py --selftest` passes before the change is kept.

## The tool

| Command | Result |
| --- | --- |
| `python3 floor_plan.py MODEL NEWDIR` | a new directory with `level-N.svg` (plan to scale), `level-N-fit.svg` (fit drawing), `fit.md`, `schedule.md` and `scene.json` |
| `python3 floor_plan.py --check MODEL` | every finding, worst first, as FAIL, WARN or NOTE; exit 1 on any FAIL |
| `python3 floor_plan.py --items` | the furniture catalogue: size and the clear space each item needs |
| `python3 floor_plan.py --selftest` | plants each fault the checker knows and asserts it is caught |

Exit 2 means the model could not be read or the output directory already exists. The checker reports rooms that overlap or leave gaps, floor area per person, bedroom sizes, rooms the front door cannot reach, rooms reached only through a bathroom, a toilet seen from the front door, door and hall widths, daylight and fresh-air ratios, door swings that hit furniture or each other, blocked or narrow paths, furniture that overlaps or stands in a wall, the clear space at each item, unreachable seats, cabinets in front of windows, openings off a wall or across a corner, windows facing a close lot line, setbacks, the lot line, coverage and floor ratio, ceiling heights, stair rise, going and headroom, kitchen aisles and work triangle, low sills high above the ground, roof overhangs, direct sun hours, one-sided ventilation, west-facing glass, the share of floor taken by halls, upper wet rooms with no wet room below, and upper rooms standing on nothing.

## Try it

Place a 1.2 by 0.6 metre desk in a 3 by 4 metre study with an inward-opening door.

**Expected result.** Two scaled placements with the clearance, door swing and limiting measurement marked.

Reserve a 0.8 m square for a doorway in the corner of the plan. A desk whose rectangle intersects it needs to move even when the desk itself lies inside the room.

**Limit.** Concept planning only. Site measurements and applicable building requirements need independent verification.

## Draw and check one room

Run `python3 plan.py study.json study.svg` from this directory, choosing a new output filename. The [example](study.json) uses metres and rectangles in x, y, width, depth order. Origin is the upper-left corner. Include clearance regions as rectangles when they need to remain empty. A rectangle is a conservative approximation of a door sweep.

The sample yields zero overlap or boundary findings. Move the desk to x = 0 and compare the second SVG and overlap message. Exit 0 means no detected conflict, 1 means a geometry finding and 2 means an input or output error. This checker handles axis-aligned rectangles only.

## Draw connected rooms

For several rooms or levels, use the measured [two-room model](two-rooms.json). From this skill directory run `python3 floor_plan.py two-rooms.json drawing`, where `drawing` is a new output directory. The example has two adjoining rooms and seven wall segments, including one shared interior wall. `python3 floor_plan.py --check two-rooms.json` then reports one FAIL: the sample has no front door yet. Add a door with `"entry": true` on an outside wall and windows (see the [plan format](references/plan-format.md)) and check again.

The site lot and each rectangular room use x, y, width and depth. Room IDs must be unique within the whole model. Adjacent rooms share the coordinates of their common wall centre line. Inspect the SVG and schedule before using the geometry in another tool; the scene JSON is a structured interchange file and needs a separate viewer for a photorealistic render.
