"""Explicit-state property check: visit every reachable state of a small model. See references/properties.md."""
from collections import deque

def pay(s, amount):                    # stand-ins: import the project's own pure functions instead
    if s["status"] != "open" or amount < 1 or s["paid"] + amount > s["total"]:
        raise ValueError("refused")
    paid = s["paid"] + amount
    return {**s, "paid": paid, "status": "paid" if paid == s["total"] else "open"}

def cancel(s, _):
    if s["status"] not in ("open", "paid"):
        raise ValueError("refused")
    return {**s, "status": "cancelled"}

STEPS = {  # name: (function, values to try, precondition, postcondition), pre and post from the spec
    "pay": (pay, [-1, 0, 1, 2, 4],
            lambda s, a: s["status"] == "open" and 1 <= a <= s["total"] - s["paid"],
            lambda s, t, a: t == {**s, "paid": s["paid"] + a,
                                  "status": "paid" if s["paid"] + a == s["total"] else "open"}),
    "cancel": (cancel, [None],
               lambda s, _: s["status"] in ("open", "paid"),
               lambda s, t, _: t == {**s, "status": "cancelled"}),
}
INVARIANTS = {"paid within total": lambda s: 0 <= s["paid"] <= s["total"]}
init = {"total": 3, "paid": 0, "status": "open"}

key = lambda s: tuple(sorted(s.items()))
seen, todo, fails = {key(init)}, deque([init]), []
while todo:
    s = todo.popleft()
    fails += [f"invariant {n!r} broken in {s}" for n, ok in INVARIANTS.items() if not ok(s)]
    for name, (fn, values, pre, post) in STEPS.items():
        for v in values:
            try:
                t = fn(s, v)
            except ValueError:
                if pre(s, v): fails.append(f"guard: {name}({v}) refused in {s}, the spec allows it")
                continue
            if not pre(s, v): fails.append(f"guard: {name}({v}) accepted in {s}, the spec forbids it")
            if not post(s, t, v): fails.append(f"post: {name}({v}) from {s} gave {t}")
            if key(t) not in seen:
                seen.add(key(t)); todo.append(t)
print("\n".join(fails[:10]) or f"exhaustive: {len(seen)} states, every step and value tried")
raise SystemExit(1 if fails else 0)
