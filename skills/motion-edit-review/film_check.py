#!/usr/bin/env python3
"""Measure an encoded film: frame count, blink frames, stray jumps, black edges.

Usage: python3 film_check.py FILM [--frames N] [--cuts 1.5,3.07]
       python3 film_check.py --self-test
--frames is the planned total frame count; --cuts are the planned cut times in seconds.
Prints one line per check and exits 1 when any check flags something to look at.
Needs ffmpeg and ffprobe on PATH."""
import argparse, os, re, statistics, subprocess, sys, tempfile

YAVG = r"pts_time:([\d.]+)\n.*?YAVG=([\d.]+)"


def log(film, vf):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", film, "-vf", vf, "-f", "null", "-"],
                          capture_output=True, text=True).stderr


def series(film, vf):
    out = log(film, vf + ",signalstats,metadata=print:key=lavfi.signalstats.YAVG")
    return [(float(t), float(v)) for t, v in re.findall(YAVG, out)]


def spans(times, step):
    out = []
    for t in times:
        if out and t - out[-1][1] <= step * 1.5:
            out[-1][1] = t
        else:
            out.append([t, t])
    return ", ".join("%.2f-%.2f s" % (a, b) if b > a else "%.2f s" % a for a, b in out)


def check(film, frames=None, cuts=""):
    """Return (flagged, report lines) for one encoded film."""
    lines, flagged = [], False
    p = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_frames,r_frame_rate,width,height", "-of", "csv=p=0", film],
                       capture_output=True, text=True).stdout.strip().split(",")
    w, h, rate, count = int(p[0]), int(p[1]), p[2], int(p[3])
    num, den = rate.split("/")
    step = float(den) / float(num)
    bad = frames is not None and count != frames
    flagged |= bad
    lines.append("frames: %d at %s fps%s" % (count, rate, " (plan says %d)" % frames if bad else ""))

    y = [v for _, v in series(film, "scale=320:-1")]
    blinks = ["frame %d (%.2f s, %d frame%s)" % (i, i * step, n, "s" if n > 1 else "") for i in range(1, len(y))
              for n in (1, 2, 3) if i + n < len(y) and abs(y[i + n - 1] - y[i]) < 3
              and abs(y[i] - y[i - 1]) > 10 and abs(y[i] - y[i + n]) > 10]
    flagged |= bool(blinks)
    lines.append("blink frames: " + ("; ".join(blinks) or "none"))

    d = series(film, "scale=320:-1,tblend=all_mode=difference")
    v = [x for _, x in d]
    jumps = [t for i, (t, x) in enumerate(d) if x > 6 and x > 3 * statistics.median(v[max(0, i - 3):i] + v[i + 1:i + 4])]
    planned = [float(c) for c in cuts.split(",") if c]
    stray = [t for t in jumps if planned and all(abs(t - c) > step * 1.5 for c in planned)]
    flagged |= bool(stray)
    lines.append("jumps: " + (" ".join("%.2f" % t for t in jumps) or "none") +
                 ("; not at a planned cut: " + " ".join("%.2f" % t for t in stray) if stray else ""))

    edges = []
    for line in log(film, "cropdetect=round=2:reset=1").splitlines():
        m = re.search(r" t:([\d.]+) .*crop=(-?\d+):(-?\d+):", line)
        if m and (int(m.group(2)) < 0.96 * w or int(m.group(3)) < 0.96 * h):
            edges.append(float(m.group(1)))
    flagged |= bool(edges)
    lines.append("black edges (outer 2%): " + (spans(edges, step) or "none"))
    return flagged, lines


def self_test():
    """Build a grey clip with a three-frame black flash at frame 60 and confirm the check finds it."""
    with tempfile.TemporaryDirectory() as tmp:
        clip = os.path.join(tmp, "flash.mkv")
        src = ["-f", "lavfi", "-i", "color=c=gray:s=320x240:r=30:d=2",
               "-f", "lavfi", "-i", "color=c=black:s=320x240:r=30:d=0.1",
               "-f", "lavfi", "-i", "color=c=gray:s=320x240:r=30:d=2"]
        subprocess.run(["ffmpeg", "-v", "error", *src, "-filter_complex", "[0][1][2]concat=n=3:v=1:a=0",
                        "-c:v", "ffv1", clip], check=True)
        flagged, lines = check(clip, frames=123)
    report = "\n".join(lines)
    assert flagged, report
    assert "frames: 123 at 30/1 fps" in report, report
    assert "frame 60 (2.00 s, 3 frames)" in report, report
    print("self-test passed: three-frame flash found at frame 60 of 123")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("film", nargs="?")
    ap.add_argument("--frames", type=int)
    ap.add_argument("--cuts", default="")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        self_test()
        return 0
    if not a.film:
        ap.error("FILM is required")
    flagged, lines = check(a.film, a.frames, a.cuts)
    print("\n".join(lines))
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
