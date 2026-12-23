# Protocolo de documentación

Este proyecto sigue el protocolo de documentación que el autor aplica en todos sus proyectos. **La documentación es un activo de primera clase, no un añadido posterior.** Este showcase es una proyección curada de ese sistema, no el sistema completo.

---

## 5 capas documentales

### 1. arc42 — Marco de arquitectura

Marco de 12 secciones (objetivos, restricciones, contexto, estrategia de solución, vista de bloques, vista de ejecución, despliegue, conceptos transversales, decisiones, calidad, riesgos, glosario). El repositorio privado mantiene su documento arc42 propio.

**En este repo:**
- [`overview.md`](overview.md) — objetivos de calidad, restricciones, contexto y conceptos transversales (secciones 1 a 3 y 8).
- [`architecture.md`](architecture.md) — estrategia de solución, vista de bloques, vistas de ejecución y despliegue (secciones 4 a 7).
- [`metrics.md`](metrics.md) — medidas verificables, cada una con su comando.
- Riesgos, glosario y detalle operativo permanecen en el repositorio privado.

### 2. C4 — Modelo visual

Notación de Simon Brown: contexto, contenedores, componentes y código. Los diagramas son Mermaid para que GitHub los renderice sin dependencias externas.

**En este repo:**
- [`../assets/diagrams/c4-context.mmd`](../assets/diagrams/c4-context.mmd) — nivel 1.
- [`../assets/diagrams/c4-container.mmd`](../assets/diagrams/c4-container.mmd) — nivel 2.
- [`../assets/diagrams/flow-mensaje-a-informe.mmd`](../assets/diagrams/flow-mensaje-a-informe.mmd) — vista de ejecución de un mensaje.
- [`../assets/diagrams/flow-verificador-coach.mmd`](../assets/diagrams/flow-verificador-coach.mmd) — vista de ejecución del verificador de cifras.
- Los cuatro están embebidos en [`architecture.md`](architecture.md). Los niveles de componentes y código no se publican.

### 3. ADR — Registro de decisiones

Cada decisión estructural se documenta con una plantilla fija:

```
Contexto      → qué problema o qué tensión
Decisión      → qué se eligió
Consecuencias → qué se gana y qué se paga
Alternativas  → qué más se evaluó y por qué se descartó
Addenda       → correcciones fechadas; la decisión original no se reescribe
```

El repositorio privado mantiene 31 ADR (ADR-000 a ADR-030). Este showcase desarrolla seis en el [`README`](../README.md#decisiones-arquitectónicas-seleccionadas) con título, decisión y por qué importa. Los textos literales no se publican.

### 4. Runbooks operativos

Procedimientos paso a paso para degradaciones conocidas. El repositorio privado mantiene runbooks para: equipo apagado o suspendido, sincronización del dispositivo fallida, proveedor de LLM caído, fuente nutricional caída, informe no entregado, entorno dañado o base de datos caída con el servicio vivo, despliegue y vuelta atrás, y copias de seguridad. El contenido no se publica.

### 5. Retrospectivas y auditorías de uso

En lugar de postmortems solo ante incidentes, el proyecto mantiene dos series:

- **Auditorías de uso**: contrastan lo que dicen los documentos con lo que hay en la base de datos. 18 hasta la fecha.
- **Retrospectivas**: una por auditoría o incidente, con qué pasó, qué se aprendió y qué produjo. 22 hasta la fecha.

Sus patrones se proyectan en la sección [Retos técnicos resueltos](../README.md#retos-técnicos-resueltos) del README. Los originales contienen datos reales del autor y no se publican.

---

## Grafo documental

Cada cambio se puede seguir de extremo a extremo:

```
elemento del backlog → especificación de tarea → commits que la citan → ADR si hubo decisión → documentos tocados → retrospectiva
```

Un gate comprueba que todo documento nuevo esté registrado en el índice del proyecto. Los documentos de primera lectura llevan fecha de última verificación.

## Disciplina cross-proyecto

- **Engineering-playbook propio**, evolucionado desde incidentes reales y compartido por todos los proyectos del autor.
- **Verificación adversarial de hallazgos**: toda auditoría pasa por una segunda revisión independiente antes de cerrarse, con un objetivo de ruido inferior al 15 %.
- **Ninguna regla sin mecanismo**: una regla no entra al playbook sin un comando que la verifique y algo que la haga cumplir.
- **Índice vivo y retrospectivas formales** por proyecto.
- **Convenciones**: español en documentos, inglés en código, sin emojis, tono operativo, "lo que no aporta evidencia, fuera".

---

*Los detalles operativos completos del playbook se comparten bajo acuerdo de confidencialidad.*
