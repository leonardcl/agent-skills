# Origin

A full port of the author's working home-design skill and its checker, with private rules removed: the author's projects, clients, machines and folders are left out, and the photorealistic renderer and model export, which need a browser and downloaded libraries, are replaced by `scene.json` for a 3D tool of your choice. `floor_plan.py` keeps the original checker, fit drawing, schedule and self-test in the Python standard library; `plan.py` is a separate single-room clearance checker.

The plan conventions (rooms as polygons on wall centre lines, walls derived from shared edges, openings placed on edges) and the method for reading a plan drawing rewrite ideas from [HomeTwin by knaackee at 516422f](https://github.com/knaackee/hometwin/tree/516422fb2b9a5c8d7669fbc226bf6f798e755c32) in new words; no file is copied. The numbers in [standards](references/standards.md) name their own public sources.

See [license terms](LICENSE).
