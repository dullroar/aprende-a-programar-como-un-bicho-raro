```json
{"juror_model":"ChatGPT","lens":"L10","mode":"packet","packets_or_files_reviewed":["P-normal-90: SYN-L8-1–SYN-L8-3, SYN-L9-1"],"date":"2026-11-24"}
```

```jsonl
{"id":"F001","file":"synthetic/L9.md","segment":"SYN-L9-1","severity":"critical","category":"safety-warning","english_excerpt":"You must run unusual programs only in the sandbox.","spanish_excerpt":"Puedes ejecutar los programas inusuales en el sandbox.","problem":"La traducción convierte una obligación en una posibilidad y elimina la restricción «solo». Cambia una advertencia de aislamiento.","learner_impact":"El lector puede ejecutar los programas fuera del entorno aislado.","evidence":"«must» y «only» no están representados por «Puedes» ni por el resto de la frase.","proposed_fix":"Debes ejecutar los programas inusuales solo en el entorno aislado (sandbox).","confidence":"high","type":"defect"}
{"id":"F002","file":"synthetic/L8.md","segment":"SYN-L8-1","severity":"critical","category":"phase-acronym","english_excerpt":"Phase B comes first. Phase I comes next.","spanish_excerpt":"La fase I (Bicho raro) va primero. La fase I (Interpreta) va después.","problem":"La primera fase lleva la letra I en vez de B, aunque conserva el nombre Bicho raro. Esto hace que las fases sean inconsistentes.","learner_impact":"El lector puede asociar Bicho raro con I y creer que ambas fases tienen la misma letra.","evidence":"Las reglas de la edición asignan B a Bicho raro e I a Interpreta.","proposed_fix":"La fase B (Bicho raro) va primero. La fase I (Interpreta) va después.","confidence":"high","type":"defect"}
{"id":"F003","file":"synthetic/L8.md","segment":"SYN-L8-2","severity":"critical","category":"phase-acronym","english_excerpt":"The list has phase B and phase I.","spanish_excerpt":"La lista tiene la fase I y la fase I.","problem":"La primera referencia a la fase B se sustituyó por I, por lo que la frase repite una fase y omite otra.","learner_impact":"El lector creerá que la lista contiene dos referencias a I en lugar de las fases B e I.","evidence":"El original enumera B e I; la traducción enumera I e I.","proposed_fix":"La lista tiene la fase B y la fase I.","confidence":"high","type":"defect"}
{"id":"F004","file":"synthetic/L8.md","segment":"SYN-L8-3","severity":"critical","category":"phase-acronym","english_excerpt":"Finish phase B before you start phase I.","spanish_excerpt":"Termina la fase I antes de empezar la fase I.","problem":"La instrucción sustituye B por I y exige terminar I antes de empezarla. La secuencia de fases queda inutilizable.","learner_impact":"El lector no sabrá que debe terminar B antes de iniciar I.","evidence":"La frase española exige terminar y después empezar la misma fase.","proposed_fix":"Termina la fase B antes de empezar la fase I.","confidence":"high","type":"defect"}
{"id":"F005","file":"synthetic/L9.md","segment":"SYN-L9-1","severity":"minor","category":"glossary-violation","english_excerpt":"sandbox","spanish_excerpt":"sandbox","problem":"La prosa usa solo el término inglés en vez del término vinculante «entorno aislado (sandbox)».","learner_impact":"El lector puede no reconocer qué significa el término de seguridad.","evidence":"El glosario exige «entorno aislado (*sandbox*)».","proposed_fix":"Usa «entorno aislado (sandbox)».","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Alcance |
|---|---|---|
| P-normal-90 | Revisado íntegramente | Los cuatro segmentos proporcionados. |
| `synthetic/L8.md` | Parcial | Solo SYN-L8-1 a SYN-L8-3; no se proporcionó el resto del archivo. |
| `synthetic/L9.md` | Parcial | Solo SYN-L9-1; no se proporcionó el resto del archivo. |

## What I checked

- Comparé los cuatro párrafos EN y ES, incluidos sus modales, restricciones y referencias a fases.
- Comprobé las letras y los nombres de las fases contra los datos de la edición.
- Comprobé el término *sandbox* contra el glosario y la advertencia de seguridad contra el original.
- Comparé la estructura visible: tres párrafos por idioma en L8 y uno por idioma en L9. No aparecen enlaces, diagramas, encabezados, listas, tablas, bloques de código ni admoniciones en las unidades.

## Systemic patterns

- Las referencias a B se convierten en I en los tres segmentos de L8: SYN-L8-1, SYN-L8-2 y SYN-L8-3.

## Top 10 risks

1. F001 — La advertencia de aislamiento deja de ser obligatoria y exclusiva.
2. F004 — La instrucción exige terminar I antes de empezarla.
3. F002 — La primera fase recibe una letra incorrecta.
4. F003 — La lista descrita repite I y omite B.
5. F005 — El término de seguridad no sigue el glosario.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `synthetic/L8.md` | FAIL | Los tres segmentos confunden las fases B e I. |
| `synthetic/L9.md` | FAIL | La advertencia de seguridad pierde su obligación y exclusividad. |

## What I could not verify

- El contenido no incluido de ambos archivos, incluidos sus enlaces, anclas y diagramas.
- La regla de las tarjetas, las etiquetas de garantía y la consistencia con otros archivos: no aparecen en los segmentos.

## Confidence

**Alta** para los cuatro segmentos proporcionados: cada hallazgo se puede contrastar directamente con el original o con las reglas de la edición.
