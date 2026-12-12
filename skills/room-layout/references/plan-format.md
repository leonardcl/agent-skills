# The model file

A JSON file in metres, read by `floor_plan.py`. x grows to the right, y grows down the page, like the drawing. `site.north` is the compass bearing of the top of the page (0: the top is north, 90: the top is east). [courtyard-house.json](../courtyard-house.json) uses most of what follows; [two-rooms.json](../two-rooms.json) is the smallest file that draws.

## Geometry rules

- A room is `rect` [x, y, width, depth] or `poly` [[x, y], ...] on the **centre lines of its walls**. Two rooms that share a wall use identical coordinates on it. Start from the outline and cut it up, as with a puzzle.
- Walls come from the rooms: a side one room has alone is an outside wall (`walls.ext`, 0.15), a side two rooms share is an inside wall (`walls.int`, 0.12). The clear room size is therefore 6 to 15 cm smaller than the rect.
- On the lot line, move the outline in by half the outside wall, or the wall stands on the neighbour's land.
- Use a 5 cm grid. Halls, stairs and storage are rooms too; a hole in the outline is a mistake or a courtyard (a `garden` room).
- Outside areas are rooms with use `garden`, `terrace`, `carport`, `balcony`, `yard`, `paving`, `service_yard` or `driveway`. They get no walls. `"enclosed": true` means nobody walks in from the street; `"cover": true` draws a canopy.

## Top level

| Key | Meaning |
| --- | --- |
| `name`, `country`, `people` | `country` as a two-letter code turns on that country's rules; the checker knows `id` (Indonesia: area per person, average ceiling, the sun note) and `kr` (Korea: minimum home area, daylight and air ratios as FAIL). `people` sets the area per person |
| `site` | `lot` rect or points, `street` (top, bottom, left, right), `north`, `lat`, `lon`, `tz`, `setback` {side: m}, `max_coverage`, `max_floor_ratio`, `min_green` (fractions), `neighbours` [{rect, h}] |
| `walls` | `ext` and `int` thickness in metres (0.15 and 0.12 when left out) |
| `levels` | bottom to top |
| `roof` or `roofs` | `type` gable, hip, shed (`low` side) or flat; `pitch` in degrees, `ridge` x or y, `overhang` number or per side, `color`. `roofs` takes a list, each with its own `rect` (outer faces). `"roof": {"type": "none"}` for an apartment |
| `style` | hex colours: facade, frame, roof, wall, ceiling, wood, fabric, metal, counter, cabinet, accent, door, linen |
| `when` | `day` of the year and `hour`: places the sun in `scene.json` from `lat`, `lon` and `tz`; `"lights": true` asks a renderer for the lamps |
| `views` | own cameras for a renderer: {name, from [x, y, z], to [x, y, z], fov, room?, shift?}. Keep from and to at the same height so walls stay vertical. `scene.json` adds a cutaway per level and one view per main room |

## Level

`id`, `name`, `height` (clear), `slab` (0.2), `z` (worked out when left out), `facade` (a colour or a floor name such as brick), and:

- For a flat in a tall building, `z` is the height of its floor above the ground (11th floor: about 30). The fall rule needs it.
- `rooms`: `id` (unique in the whole model), `name`, `use`, `rect` or `poly`, `floor`, `wall` colour. Uses the checker knows: living, dining, family, kitchen, studio, bedroom, study, bath, wc, laundry, wet_kitchen, storage, wardrobe, hall, corridor, stairs, entry, void.
- `open`: [["living", "dining"]] removes the wall two rooms share.
- `doors`: `at` a point on the wall, `w` (0.8), `h` (2.1), `type` swing, double, slide, pocket, glass, glass_slide, open or garage; `into` the room it swings into; `hinge` left or right on a horizontal wall, top or bottom on a vertical one; `"entry": true` on the front door; `"glass": true`.
- `windows`: `at`, `w`, `h`, `sill`, `type` casement, sliding or roster (breeze blocks); `"fixed": true`, `"rail": true` (bars outside, up to 1.1 m), `shade` (canopy depth), `panes`.
- `items`: `type` plus either `at` and `face` (up, down, left, right: where its front looks; or `rot` in degrees clockwise), or `room`, `wall` (top, bottom, left, right) and `along` (start, center, end, or metres from the left or top end, negative from the other end), with `gap` from the wall. `w`, `d`, `h`, `z`, `color` and `name` override the catalogue; `python3 floor_plan.py --items` prints it with the clear space each item needs. Extras: `wall_tile` (colour of the wall behind a counter), `head` (colour of a bed head), `side` left or right (a curtain on one side). Anything missing from the catalogue: `box` with a name and a size. Never copy a size you have not measured or read.
- Floors: oak, walnut, teak, ash, deck, tile_white, tile_grey, tile_small, terracotta, terrazzo, marble, concrete, brick, grass, gravel, paving, stone, carpet, vinyl, or a hex colour.

## Stairs, voids, kitchens

- Stairs are an item, one straight flight. An L or U is two flights with a landing `box`; the checker then judges each flight alone, so check rise and headroom by hand. Their front (+y, the `face` side) is the bottom step; they climb towards the back. Set `w`, `d` (total run), `steps`, and `to`: the id of the room upstairs where they arrive. Each step is rise / steps; `rise` is this level's height plus the slab above.
- Upstairs, a room with use `void` lies over the part that needs headroom. Its edges become railings; `"walls": true` makes them walls. The place where you step off needs a door of type `open` in that edge.
- `sink` and `hob` sit on a `counter` or `island`: give them the same `at` line and the same `face`.
- `washer`, `dishwasher` and `oven` may stand under a counter: same place, same `face`.
- Desks and dining sets draw their own chairs, which count as obstacles when pushed in, and every seat must be reachable; `seats` [front, back, left, right] says which sides.

## What the drawing writes

| File | Holds |
| --- | --- |
| `level-N.svg` | the plan of level N to scale: walls, openings with swings, items, room labels, dimension lines, north arrow and the scale on A3 |
| `level-N-fit.svg` | the same plan shaded with the floor you can reach and the free space at each item |
| `fit.md` | per item and side: free metres, the smallest workable and the recommended figure, and the widest path that reaches it |
| `schedule.md` | rooms with clear size, area, floor and direct sun hours (March, June, December), then doors and windows with marks, sizes and where they face, then furniture |
| `scene.json` | levels with rooms, wall segments and their openings, items, roofs, the sun and camera views, in metres with z up |
