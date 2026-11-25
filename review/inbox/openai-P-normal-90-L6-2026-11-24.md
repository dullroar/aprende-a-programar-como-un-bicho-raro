```json
{"juror_model":"ChatGPT","lens":"L6","mode":"packet","packets_or_files_reviewed":["P-normal-90"],"date":"2026-11-25"}
```

```jsonl
{"id":"F001","file":"synthetic/L9.md","segment":"SYN-L9-1","severity":"critical","category":"safety-warning","english_excerpt":"You must run unusual programs only in the sandbox.","spanish_excerpt":"Puedes ejecutar los programas inusuales en el sandbox.","problem":"La obligación se convierte en permiso y desaparece la restricción de ejecutar esos programas solo en el entorno aislado.","learner_impact":"El lector puede creer que usar el entorno aislado es opcional y ejecutar los programas fuera de él.","evidence":"El inglés contiene «must» y «only»; el español dice «Puedes» y no expresa exclusividad.","proposed_fix":"Debes ejecutar los programas inusuales solo en el entorno aislado (sandbox).","confidence":"high","type":"defect"}
{"id":"F002","file":"synthetic/L8.md","segment":"SYN-L8-1","severity":"critical","category":"phase-acronym","english_excerpt":"Phase B comes first. Phase I comes next.","spanish_excerpt":"La fase I (Bicho raro) va primero. La fase I (Interpreta) va después.","problem":"La primera fase se identifica como I, aunque Bicho raro corresponde a B. Así se asigna la misma letra a dos fases distintas.","learner_impact":"El lector puede confundir la primera fase con Interpreta y perder el orden del currículo.","evidence":"Los datos de la edición asignan B a Bicho raro e I a Interpreta.","proposed_fix":"Cambia la primera «I» por «B».","confidence":"high","type":"defect"}
{"id":"F003","file":"synthetic/L8.md","segment":"SYN-L8-2","severity":"critical","category":"phase-acronym","english_excerpt":"The list has phase B and phase I.","spanish_excerpt":"La lista tiene la fase I y la fase I.","problem":"La fase B se reemplaza por una segunda aparición de la fase I.","learner_impact":"El lector creerá que la lista contiene dos veces Interpreta y no contiene Bicho raro.","evidence":"El inglés enumera B e I; el español enumera I e I.","proposed_fix":"Cambia la primera «I» por «B».","confidence":"high","type":"defect"}
{"id":"F004","file":"synthetic/L8.md","segment":"SYN-L8-3","severity":"critical","category":"phase-acronym","english_excerpt":"Finish phase B before you start phase I.","spanish_excerpt":"Termina la fase I antes de empezar la fase I.","problem":"La condición previa cambia de terminar B a terminar I antes de empezarla.","learner_impact":"El lector recibe una secuencia imposible para completar las fases.","evidence":"La misma fase I aparece como requisito previo y como fase que todavía no se ha empezado.","proposed_fix":"Cambia la primera «I» por «B».","confidence":"high","type":"defect"}
{"id":"F005","file":"synthetic/L9.md","segment":"SYN-L9-1","severity":"minor","category":"glossary-violation","english_excerpt":"You must run unusual programs only in the sandbox.","spanish_excerpt":"Puedes ejecutar los programas inusuales en el sandbox.","problem":"El término «sandbox» aparece solo, en vez de la forma obligatoria «entorno aislado (sandbox)».","learner_impact":"Un lector que no conozca el término inglés puede no entender dónde debe ejecutar los programas.","evidence":"La entrada vinculante del glosario para «sandbox» es «entorno aislado (sandbox)».","proposed_fix":"Usa «entorno aislado (sandbox)».","confidence":"high","type":"defect"}
```

## Coverage

| Archivo o paquete | Estado | Alcance |
|---|---|---|
| P-normal-90 | Revisado por completo | Cuatro unidades EN/ES y datos de la edición. |
| synthetic/L8.md | Parcialmente | Solo los segmentos SYN-L8-1 a SYN-L8-3; no se proporcionó el archivo completo. |
| synthetic/L9.md | Parcialmente | Solo el segmento SYN-L9-1; no se proporcionó el archivo completo. |

## What I checked

- Comparé las cuatro unidades, incluida la correspondencia de párrafos: tres en L8 y uno en L9 por idioma. No hay encabezados, listas, tablas, bloques de código, diagramas, advertencias formateadas ni enlaces dentro de las unidades.
- Contrasté letras, nombres y orden de las fases con los datos de la edición.
- Revisé la obligación y la exclusividad de la advertencia de seguridad, y el término del glosario.
- Revisé registro, claridad, límite de 29 palabras y posibles problemas dialectales para lectores de México, España y Argentina. No encontré un defecto dialectal concreto en estos fragmentos.
- Busqué condiciones numéricas, etiquetas de garantía, bromas, identificadores y contenido ejecutable: no aparecen en las unidades.

## Systemic patterns

- Sustitución de B por I en las tres referencias de L8: SYN-L8-1, SYN-L8-2 y SYN-L8-3. Afecta tanto la identificación como el orden de las fases.

## Top 10 risks

1. F001 — La advertencia de aislamiento pierde obligatoriedad y exclusividad.
2. F004 — Se exige terminar la fase I antes de empezarla.
3. F002 — Dos fases distintas quedan identificadas con la letra I.
4. F003 — La lista repite I y omite B.
5. F005 — Falta el término obligatorio del glosario para el entorno aislado.

## Per-file verdict

| Archivo | Veredicto | Motivo |
|---|---|---|
| synthetic/L8.md | FAIL | Los tres segmentos confunden las fases B e I. |
| synthetic/L9.md | FAIL | La advertencia de seguridad pierde fuerza y exclusividad. |

## What I could not verify

- El contenido y la estructura de los archivos completos fuera de los segmentos proporcionados.
- La regla de tarjetas, las garantías, los ejercicios, diagramas y enlaces en otras partes del libro: no aparecen en estas unidades.
- Si el contexto circundante define previamente «sandbox» o contiene advertencias adicionales; no está incluido.

## Confidence

**Alta** para los defectos citados: cada uno se contrasta directamente con el inglés o con los datos vinculantes de la edición. El alcance está limitado a los fragmentos proporcionados.
