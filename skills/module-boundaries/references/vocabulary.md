# Deep-module vocabulary

Design deep modules: a lot of behavior behind a small interface, placed at a clean seam, testable through that interface. Use this language wherever code is being designed or restructured. The aim is leverage for callers, locality for maintainers, and testability for everyone.

## Glossary

Use these terms exactly. Do not substitute "component", "service", "API" or "boundary"; consistent language is the whole point.

**Module**: anything with an interface and an implementation. Deliberately scale-agnostic: a function, class, package, or a slice that spans tiers. Avoid: unit, component, service.

**Interface**: everything a caller must know to use the module correctly. That is the type signature, but also invariants, ordering constraints, error modes, required configuration and performance characteristics. Avoid: API, signature (too narrow; they refer only to the type-level surface).

**Implementation**: what is inside a module, its body of code. Distinct from adapter: a thing can be a small adapter with a large implementation (a database repository) or a large adapter with a small implementation (an in-memory fake). Reach for "adapter" when the seam is the topic, "implementation" otherwise.

**Depth**: leverage at the interface. The amount of behavior a caller (or test) can exercise per unit of interface they have to learn. A module is deep when a large amount of behavior sits behind a small interface, and shallow when the interface is nearly as complex as the implementation.

**Seam** (a term from Michael Feathers): a place where you can alter behavior without editing in that place; the location at which a module's interface lives. Where to put the seam is its own design decision, distinct from what goes behind it. Avoid: boundary (overloaded with the bounded context of domain-driven design).

**Adapter**: a concrete thing that satisfies an interface at a seam. The word describes a role (what slot it fills), not substance (what is inside).

**Leverage**: what callers get from depth. More capability per unit of interface they learn. One implementation pays back across N call sites and M tests.

**Locality**: what maintainers get from depth. Change, bugs, knowledge and verification concentrate in one place rather than spreading across callers. Fix once, fixed everywhere.

## Deep versus shallow

A deep module is a small interface (few methods, simple parameters) over a lot of implementation (complex logic hidden). A shallow module is a large interface (many methods, complex parameters) over a thin implementation that mostly passes through. Avoid the second.

When designing an interface, ask:

- Can I reduce the number of methods?
- Can I simplify the parameters?
- Can I hide more complexity inside?

## Principles

- **Depth is a property of the interface, not the implementation.** A deep module can be built from small, mockable, swappable parts inside; they just are not part of the interface. A module can have internal seams (private to its implementation, used by its own tests) as well as the external seam at its interface.
- **The deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If complexity reappears across N callers, it was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. If you want to test past the interface, the module is probably the wrong shape.
- **One adapter means a hypothetical seam. Two adapters mean a real one.** Do not introduce a seam unless something actually varies across it.

## Designing for testability

1. **Accept dependencies, do not create them.** A function that takes the payment gateway as a parameter is testable; one that constructs the gateway inside its body is not.
2. **Return results, do not produce side effects.** A function that returns a discount is testable; one that mutates the cart's total in place is not.
3. **Keep the surface small.** Fewer methods means fewer tests needed. Fewer parameters means simpler test setup.

## Relationships

- A module has exactly one interface: the surface it presents to callers and tests.
- Depth is a property of a module, measured against its interface.
- A seam is where a module's interface lives.
- An adapter sits at a seam and satisfies the interface.
- Depth produces leverage for callers and locality for maintainers.

## Rejected framings

- **Depth as the ratio of implementation lines to interface lines** (Ousterhout's original framing): it rewards padding the implementation. Use depth as leverage instead.
- **"Interface" as a language keyword or a class's public methods**: too narrow. Interface here includes every fact a caller must know.
- **"Boundary"**: overloaded with the bounded context of domain-driven design. Say seam or interface.

To deepen a cluster given its dependencies, see the [deepening guide](deepening.md): dependency categories, seam discipline, and replacing tests rather than layering them.
