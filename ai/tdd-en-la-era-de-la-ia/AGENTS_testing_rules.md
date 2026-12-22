# AGENTS.md — Reglas de testing (TDD en la era de la IA)

- Practicamos TDD: los tests definen el comportamiento antes del código.
- Nunca modifiques, borres ni saltes tests existentes sin permiso explícito.
- Ejecuta la suite tras cada cambio y confirma el fallo previo en rojo antes de implementar.
- Haz el cambio mínimo que haga pasar los tests sin hardcodear entradas de ejemplo.
- Prefiere fakes en memoria (`src/testing/fakes`) antes que mocks de módulo (`vi.mock()`).
- El dinero se representa en centavos enteros, nunca en punto flotante.

## Lista de revisión en 6 pasos para PRs generados con IA

1. ¿Cambiaron los archivos de tests sin permiso? (`git diff --stat`)
2. ¿Se confirmó la suite en rojo antes de pasar a verde?
3. ¿Aparecen literales de prueba hardcodeados en producción (`4999`, `1200`)?
4. ¿Hay bloques `try/catch` nuevos que silencian errores devolviendo valores por defecto?
5. ¿Se agregaron dependencias externas que nadie pidió?
6. Solo al final: ¿es legible y encaja con el diseño del repositorio?
