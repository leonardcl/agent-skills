# From a drawing or photo to the model file

1. Find the drawing. On a sheet with several, use only the floor plan of the storey wanted; leave the title block, legend, site plan and sections out. Note the printed storey name, floor level and room height.
2. Fix the scale from printed dimension lines, long outer ones first. Check that each chain adds up to its total. Units vary: 3.40 or 3,40 m; 340 cm; 3400 mm; 12'-6". A small raised digit adds a fraction of the last one (11 with a raised 5 is 11.5 cm). Korean plans print millimetres; a sales plan often has no scale and prints only the exclusive area.
3. Trace rooms on the wall centre lines, outline first, then cut. Hallways, storage and shafts are rooms. **Printed dimensions beat measured pixels.** Where a room prints clear sizes, add half a wall on each side.
4. Openings: walk along every wall of every room. A door shows a leaf and a quarter circle (the arc starts at the hinge); a window shows parallel lines inside the wall; sliding doors show overlapping leaves. Printed width and height labels beat the drawing.
5. Stairs: note the arrow (up), the number of steps and the width.
6. Check: draw it with `floor_plan.py`, put your plan and the original side by side and compare room by room: name, size, printed area against your clear area (within 3%), every door and its swing, every window. Correct and draw again. Done when every printed area and dimension agrees or the difference is explained.
7. Mark anything unreadable as assumed in `brief.md`, with the one measurement the user should take. A photo gives proportions, never sizes: ask for one known length (a door is usually 2.0 to 2.1 m high, a floor tile has a printed size) and say the result is an estimate.

Never invent a dimension. If a room's size cannot be read and no known length is in the picture, ask for its width and depth.
