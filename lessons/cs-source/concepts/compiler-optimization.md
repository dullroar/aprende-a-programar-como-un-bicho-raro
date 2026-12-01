---
title: "Optimizadores"
chapter: 8
order: 40
---
Un compilador optimizador reescribe tu programa para que se ejecute más rápido o use menos memoria. Debe conservar el *comportamiento observable* que define el lenguaje (la regla "como si"). Así puedes escribir código claro y aun así obtener código rápido. La fuga está en que todo lo que el lenguaje no considera observable puede desaparecer. En [[entry:regex-pcre2]], los *callouts* (llamadas de salida) solo tienen efecto si el motor pasa por ellos. El optimizador puede saltárselos. Por eso el programa compila el patrón con `PCRE2_NO_AUTO_POSSESS`, `PCRE2_NO_START_OPTIMIZE` y `PCRE2_NO_DOTSTAR_ANCHOR`. No usa el JIT: usa el intérprete, que ejecuta cada *callout* en orden.

- **Úsalo cuando:** trabajes con código puro. Confía en el optimizador y mide antes de optimizar a mano.
- **Evítalo cuando:** la corrección dependa de efectos que el lenguaje puede descartar.

**Lee más:**

- [Compilador optimizador](https://es.wikipedia.org/wiki/Compilador_optimizador) (Wikipedia)
- [Regla "como si"](https://en.wikipedia.org/wiki/As-if_rule) (Wikipedia, en inglés)
- [Eliminación de código muerto](https://es.wikipedia.org/wiki/Eliminaci%C3%B3n_de_c%C3%B3digo_muerto) (Wikipedia)
