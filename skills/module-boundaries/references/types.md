# Type system discipline

The type checker is a proof assistant. Use it to eliminate impossible states, mismatched primitives and unhandled variants at compile time. A case the types let you ignore becomes a runtime failure the compiler could have stopped. Prefer defining errors and special cases out of existence over multiplying handlers; unrepresentable states, total functions and interface redesign (the patterns below) are the tools. This applies to any typed language.

## The patterns

- **Make illegal states unrepresentable.** Model variants as sum types: discriminated unions in TypeScript, enums with payloads in Rust, Swift or Kotlin, sealed classes in Scala, algebraic data types in Haskell or OCaml. Do not model state as a bag of optional fields where contradictory combinations compile. A subtle anti-pattern: `{ completed: boolean; completedAt?: Date }` admits `completed: true` with no `completedAt`, which is meaningless. Derive the boolean from a single source such as `completedAt !== null`, or model the variants explicitly as `{ kind: 'open' } | { kind: 'done'; at: Date }`. If a bug forces the question "wait, can this combination actually happen?", the type is too loose.
- **Types are constructions, not restrictions.** Build the type up from the values you want instead of carving them out of a looser type with checks. The invariant that seems to need a refinement type is usually a construction away. A non-empty list is a head plus a rest, not a list with a length check. A valid time range is a start plus a duration, not two timestamps you must keep ordered. No representation is privileged: a list of pairs is an even-length list if you read it that way, so choose the shape that cannot build the illegal value and expose the interface callers need on top.
- **Brand semantic primitives.** `UserId` and `OrderId` are strings underneath but should not be interchangeable. Use newtypes in Rust, opaque types in Swift, value classes in Kotlin, phantom types in Haskell, branded intersections in TypeScript. Validate once at creation and trust the type downstream.
- **External data is untyped until parsed.** RPC payloads, JSON, IPC messages, command-line arguments, config files, environment variables, database rows. Put a parse function at every boundary that turns unstructured input into the typed model.
- **Do not lie to the type system.** Casts, unsafe coercions and assertion functions that bypass the compiler are latent runtime crashes. If the compiler cannot prove a fact, prove it (validate, narrow, refine the model) or accept that the cast is a hazard.
- **Exhaustive matching is the compiler's job.** When you match on a sum type, compilation must fail if a new variant is added without handling. Use your language's idiom: a `never`-typed binding in TypeScript, an unannotated `match` in Rust, `-Wincomplete-patterns` in Haskell, sealed-class exhaustiveness in Kotlin.
- **Derive types from authoritative schemas.** When a protocol buffer, OpenAPI spec, GraphQL schema, database migration or design-token file defines a shape, derive from it instead of hand-rolling a parallel type.
- **Strengthen a type only where partiality appears.** A runtime assertion, a null check or a "this should never happen" throw marks the place a type is too weak. Push that check up into the type, then stop. The type system's job is to track the cases each use site must handle, not to describe the data as precisely as possible. Prefer total functions: `sum` of an empty list is 0, so it takes the plain list; `head` of an empty list has no answer, so it demands the non-empty one.

## The tests

- "Can I write a comment explaining when this combination of fields is valid?" If yes, the type is too loose. Split it into a sum type.
- "Do two of my function arguments share a primitive type but mean different things?" Brand them.
- "Where did this `any`, this `as`, this `assertNotNull` come from?" Trace it to the boundary and validate there instead.
- "If a new variant is added next month, will the compiler tell the next person where to add a case?" If not, the match is not exhaustive.
- "Is this type duplicating a shape another file owns?" Derive it instead.
- "Am I strengthening this type to keep an operation total, or just to be more precise?" If nothing would otherwise fail, keep the plain type.

## TypeScript rules

| Rule | Summary |
| --- | --- |
| Discriminated unions | Model variants with a `kind` literal discriminant so impossible states cannot be represented. No optional-field bags. |
| Simplest total type | Keep `T[]` while every operation on it stays total. Strengthen to `NonEmpty<T>` only where the loose type forces `!`, a cast, or a "should never happen" throw. |
| `unknown` over `any` | External data is `unknown`. |
| Schemas before guards | Before hand-writing a property-by-property type guard, use the project's runtime schema library and infer the type from the schema, such as `z.infer`. |
| No `as` casts | Every `as` is a runtime crash waiting to happen. Cast only after validation. |
| Exhaustiveness | Put `const _exhaustive: never = x;` in default arms so the compiler errors when a new variant is added. |
| `satisfies` over `as` | It validates the value without widening literal types. |
| Boundary validation | Parse where data crosses in, into a named domain type. `Record<string, unknown>`, however spelled, stops at that parse. Trust types inside. |
| Schema-derived types | Reach for `Pick`, `Omit`, `Parameters`, `ReturnType`, `Awaited` and `typeof` before declaring a new interface. |
| Object arguments | Pass objects, not positional arguments, so argument order documents itself. Skip this on hot paths such as per-frame rendering, tokenizers and parsers. |

Python equivalents: dataclasses (frozen, with a `kind` `Literal` for variants), `Enum`, `TypedDict`, and pydantic or a similar parser at the boundary; `typing.assert_never` in the final `match` arm for exhaustiveness.
