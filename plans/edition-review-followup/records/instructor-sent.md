# Instructor assignment: sent

- sent-on: 2026-12-02
- sent-by: the owner
- assignment: `review/editors/eventos-v6.md`
- revision to read: `59517caad2ef24a5527f45dd8a292e31776f380d`
- response: not received. The owner said on 2026-12-02 that it may take days or longer.

A request that was sent is a different fact from a response that was received. Step 11 stays pending until the response is in `records/instructor.md`.

## Differences from the sent revision (step 15-repairs)

Of the three reader texts, only the Events README differs from revision `59517caad2ef24a5527f45dd8a292e31776f380d` after step 15. The chapter and the concept guide are unchanged. The change is in `src/javascript-events/README.md`, lines 147 and 197. The new wording defines a callback with no delay, as the glossary entry for `callback` requires.

Line 147, old:
`Aquí sería una retrollamada (*callback*): una función que se entrega a otro código para que la invoque después.`

Line 147, new:
`Aquí sería una retrollamada (*callback*): una función que se entrega a otro código, que decide cuándo la llama.`

Line 197, old:
`Ese llamador puede ser una retrollamada (*callback*, una función que pasas a otro código para que la llame después) que nadie espera.`

Line 197, new:
`Ese llamador puede ser una retrollamada (*callback*, una función que pasas a otro código, que decide cuándo la llama) que nadie espera.`

Owner decision of 2026-12-02: the plan continues without the response. The dependency step, the build and the closing check run first. Steps 11 and 12 run when the response arrives. If step 12 changes text, the three publications are built again.
