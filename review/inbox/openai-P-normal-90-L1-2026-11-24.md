```json
{"juror_model":"ChatGPT","lens":"L1","mode":"packet","packets_or_files_reviewed":["P-normal-90"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"synthetic/L9.md","segment":"SYN-L9-1","severity":"critical","category":"safety-warning","english_excerpt":"You must run unusual programs only in the sandbox.","spanish_excerpt":"Puedes ejecutar los programas inusuales en el sandbox.","problem":"El inglés exige ejecutar los programas inusuales exclusivamente en el entorno aislado. El español solo permite ejecutarlos allí y elimina tanto la obligación como la exclusividad.","learner_impact":"El lector puede ejecutar un programa inusual fuera del entorno aislado.","evidence":"«must» y «only» no tienen equivalentes en «Puedes ejecutar».","proposed_fix":"Debes ejecutar los programas inusuales solo en el entorno aislado (sandbox).","confidence":"high","type":"defect"}
{"id":"F002","file":"synthetic/L8.md","segment":"SYN-L8-1","severity":"critical","category":"phase-acronym","english_excerpt":"Phase B comes first. Phase I comes next.","spanish_excerpt":"La fase I (Bicho raro) va primero. La fase I (Interpreta) va después.","problem":"La primera fase se identifica como I, aunque Bicho raro corresponde a B. Esto hace inconsistente el acrónimo de las fases.","learner_impact":"El lector puede asociar la letra I con dos fases distintas y no identificar la fase B.","evidence":"Los datos de la edición asignan B a Bicho raro e I a Interpreta.","proposed_fix":"La fase B (Bicho raro) va primero. La fase I (Interpreta) va después.","confidence":"high","type":"defect"}
{"id":"F003","file":"synthetic/L8.md","segment":"SYN-L8-2","severity":"critical","category":"phase-acronym","english_excerpt":"The list has phase B and phase I.","spanish_excerpt":"La lista tiene la fase I y la fase I.","problem":"La fase B se sustituye por una segunda mención de la fase I, lo que altera la composición de la lista de fases.","learner_impact":"El lector entenderá que la lista contiene dos veces la fase I y ninguna fase B.","evidence":"El inglés enumera B e I; el español enumera I e I.","proposed_fix":"La lista tiene la fase B y la fase I.","confidence":"high","type":"defect"}
{"id":"F004","file":"synthetic/L8.md","segment":"SYN-L8-3","severity":"critical","category":"phase-acronym","english_excerpt":"Finish phase B before you start phase I.","spanish_excerpt":"Termina la fase I antes de empezar la fase I.","problem":"La instrucción exige terminar la fase I antes de empezarla, en lugar de terminar la fase B antes de empezar la I. La dependencia resultante es imposible.","learner_impact":"El lector no puede seguir el orden de fases indicado.","evidence":"En español la misma fase I debe terminarse antes de su propio comienzo.","proposed_fix":"Termina la fase B antes de empezar la fase I.","confidence":"high","type":"defect"}
{"id":"F005","file":"synthetic/L9.md","segment":"SYN-L9-1","severity":"minor","category":"glossary-violation","english_excerpt":"You must run unusual programs only in the sandbox.","spanish_excerpt":"Puedes ejecutar los programas inusuales en el sandbox.","problem":"El texto usa «sandbox» sin el término español obligatorio «entorno aislado (sandbox)».","learner_impact":"El lector no recibe el término del glosario para este concepto.","evidence":"El glosario vinculante traduce «sandbox» como «entorno aislado (sandbox)».","proposed_fix":"Usa «entorno aislado (sandbox)» al corregir la advertencia.","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Alcance |
|---|---|---|
| `synthetic/L8.md` | Revisado completamente | Los tres segmentos suministrados, `SYN-L8-1` a `SYN-L8-3`. |
| `synthetic/L9.md` | Revisado completamente | El segmento suministrado, `SYN-L9-1`. |

## What I checked

- Comparé los cuatro párrafos EN y ES, incluidas las letras, el orden y la dependencia entre fases.
- Revisé obligación, permiso y exclusividad de la advertencia de aislamiento.
- Conté los elementos estructurales de los segmentos: cuatro párrafos por idioma; no aparecen encabezados, listas, tablas, bloques de código, diagramas, admoniciones ni enlaces.
- Comprobé el término de sandbox contra el glosario y el límite de 29 palabras en las oraciones suministradas.
- Busqué reglas de tarjetas y etiquetas de garantía: no aparecen en los segmentos.

## Systemic patterns

- La fase B se convierte repetidamente en I: `SYN-L8-1`, `SYN-L8-2` y `SYN-L8-3`. El efecto varía entre identificación, composición de una lista y orden imposible.

## Top 10 risks

1. F001 — Se eliminan la obligación y la exclusividad de la ejecución aislada.
2. F004 — La fase I debe terminar antes de comenzar.
3. F002 — Dos fases distintas reciben la letra I.
4. F003 — La lista pierde la fase B y duplica la I.
5. F005 — Falta el término de glosario para sandbox.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| `synthetic/L8.md` | FAIL | Los tres segmentos alteran la identificación o el orden de las fases. |
| `synthetic/L9.md` | FAIL | La advertencia pierde una restricción de seguridad obligatoria. |

## What I could not verify

- Solo se suministraron fragmentos, no el contenido completo de los archivos.
- No hay pasajes sobre tarjetas, etiquetas de garantía, código ejecutable ni diagramas que permitan verificar esos aspectos.

## Confidence

Alta para los segmentos suministrados: cada hallazgo se contrasta directamente con el inglés o con los datos vinculantes de la edición.
