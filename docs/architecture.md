# Arquitectura

> Vista pública de la arquitectura de Loopcoach. Describe solo mecanismos comprobados en el código del repositorio privado. Las fuentes de los diagramas están en [`../assets/diagrams/`](../assets/diagrams/).

## 1. Estrategia de solución

Un monolito modular con un solo desplegable y PostgreSQL como sistema de registro. Cinco capas con dependencias en un solo sentido: API (solo HTTP), adaptadores (Telegram, Polar, LLM, visión, voz, gráficas), aplicación (casos de uso de intake, confirmaciones, coach), dominio (parsers, motores, informes) e infraestructura (modelos y migraciones).

La decisión que ordena todo lo demás es la frontera entre tres fases:

| Fase | Entrada | Salida | Puede usar un modelo |
|---|---|---|---|
| Interpretar | Texto, voz, foto | Estructura: alimentos, cantidades declaradas, actividad | Sí, solo para nombrar |
| Calcular | Estructura | Cifras con fuente, confianza e intervalo | No |
| Explicar | Cifras | Texto para el chat | Sí en el coach, con verificación en código |

## 2. C4 nivel 1 — Contexto

```mermaid
flowchart TB
    persona(["Usuario único<br/>(el autor)"])
    pulsera["Polar Loop<br/>pulsera de actividad"]
    flow["Polar Flow + AccessLink<br/>API oficial, OAuth2"]
    telegram["Telegram Bot API<br/>texto, voz, foto, botones"]
    sistema["LOOPCOACH<br/>ledger personal + motores deterministas<br/>+ LLM acotado a interpretar y explicar"]
    llm["Proveedor LLM y de visión<br/>tras un adaptador intercambiable"]
    bases["Bases nutricionales públicas<br/>con procedencia"]

    persona -- "lleva puesta" --> pulsera
    pulsera -- "sincroniza" --> flow
    persona -- "registra comidas, peso y entrenos;<br/>pregunta al coach" --> telegram
    telegram -- "updates idempotentes" --> sistema
    flow -- "pull diario programado" --> sistema
    sistema -- "confirmaciones, informes y gráficas PNG" --> telegram
    sistema -- "solo lenguaje: texto a estructura,<br/>datos ya calculados a texto" --> llm
    sistema -- "consulta por código de barras" --> bases
```

Notas:

- La integración con la pulsera es siempre por la API oficial, con un pull diario programado. Sin él, el dispositivo retiene los datos y los entrega en bloque; por eso la frescura se trata como un requisito de operación y no como una propiedad de la API.
- Al proveedor de LLM sale lenguaje: un mensaje que interpretar o un expediente de cifras ya calculadas. No sale el histórico crudo, ni identificadores, ni fotos almacenadas.

## 3. C4 nivel 2 — Contenedores

```mermaid
flowchart TB
    subgraph canales["Canales"]
        tg["Adaptador Telegram<br/>webhook o polling"]
        pol["Adaptador Polar<br/>cliente + normalizador + ingesta"]
    end

    subgraph interpretar["INTERPRETAR  ·  lenguaje a estructura"]
        stt["STT local<br/>el audio no sale de la máquina"]
        parser["Parser determinista<br/>comidas, peso, entrenos, fuerza"]
        rescate["Rescate y reescritura LLM<br/>solo nombra; vuelve a pasar por el parser"]
        vision["Visión<br/>nombra alimentos, sin campos de energía ni masa"]
        pend["Confirmaciones pendientes<br/>la propuesta espera un sí"]
    end

    subgraph calcular["CALCULAR  ·  código determinista"]
        nutri["Motor de nutrición<br/>tabla versionada, fuente y confianza por ítem"]
        metricas["Motor de métricas<br/>snapshot diario y semanal, gasto orientativo"]
        objetivos["Objetivos declarados<br/>historial inmutable, uno vigente"]
    end

    subgraph ledger["LEDGER  ·  PostgreSQL"]
        raw[("Eventos crudos<br/>único por proveedor + id externo")]
        hechos[("Comidas, pesajes, entrenos, datos Polar<br/>corregir = revisión nueva")]
        salida[("Mensajes enviados")]
    end

    subgraph explicar["EXPLICAR  ·  datos ya calculados a texto"]
        informes["Informes deterministas<br/>matinal, diario, semanal"]
        graficas["Gráficas PNG<br/>renderizadas en servidor"]
        coach["Coach conversacional<br/>expediente de solo lectura + una llamada LLM"]
        guard["Verificador de cifras y de lenguaje<br/>código, no modelo"]
    end

    jobs["Jobs programados<br/>intake matinal, cierre diario, semanal, copia"]
    superv["Supervisor y avisos<br/>watchdog, chequeo del entorno, alerta al usuario"]

    tg --> raw
    pol --> raw
    tg --> stt --> parser
    tg --> vision --> pend
    tg --> parser
    parser -- "no reconocido" --> rescate --> parser
    rescate --> pend
    pend -- "sí" --> parser
    parser --> nutri --> hechos
    pol --> hechos
    hechos --> metricas
    objetivos --> metricas
    metricas --> informes
    metricas --> graficas
    metricas --> coach --> guard
    informes --> salida
    guard --> salida
    graficas --> salida
    jobs --> metricas
    jobs --> pol
    superv -.-> jobs
    superv -.-> tg
```

### Piezas

| Pieza | Responsabilidad | Garantía |
|---|---|---|
| Adaptador Telegram | Convierte el update en un mensaje neutral respecto al canal | El intake no sabe nada de Telegram |
| Adaptador Polar | Cliente, normalizador e ingesta | Una fila que solo trae su fecha se descarta y se cuenta, no se persiste |
| Eventos crudos | Primera escritura de todo lo que entra | Único por proveedor e identificador externo: el replay no duplica |
| Parser determinista | Comidas, peso, entrenos y fuerza en español | Toda cifra sale de la tabla o de lo que el usuario declaró |
| Rescate y reescritura | Canonicaliza lo que el parser no reconoció | El resultado vuelve a pasar por el parser; ninguna cifra nueva |
| Visión | Nombra los alimentos de una foto | Su esquema de salida no tiene campos de energía ni de masa; la imagen se borra |
| Confirmaciones pendientes | Guarda propuestas a la espera de un "sí" | Sin confirmación no existe ningún registro |
| Motor de nutrición | Alimentos y cantidades a energía y macronutrientes | Fuente obligatoria por alimento; nivel de porción e intervalo |
| Motor de métricas | Snapshot diario y semanal, calidad, gasto orientativo | Medias solo con días enteros; "sin datos suficientes" es salida válida |
| Objetivos declarados | Objetivo vigente y su historial | Historial inmutable, exactamente uno vigente |
| Informes | Matinal, diario y semanal como plantillas | Toda cifra trazable al snapshot |
| Gráficas | PNG renderizado en servidor | La librería de gráficas solo vive en su adaptador |
| Coach | Contesta preguntas sobre un expediente de solo lectura | No registra, no decide, no cambia el plan |
| Verificador | Comprueba cifras y lenguaje de cada respuesta | Una comprobación fallida descarta la respuesta entera |
| Jobs y supervisor | Cierres, pull, copia, relevo de procesos, alertas | Todo job tiene una tarea del sistema que lo lanza |

## 4. Vista de ejecución — de un mensaje al informe

```mermaid
sequenceDiagram
    autonumber
    actor U as Usuario
    participant T as Telegram
    participant I as Intake
    participant L as Ledger (PostgreSQL)
    participant P as Parser determinista
    participant M as LLM / visión / STT
    participant N as Motor de nutrición
    participant J as Cierre diario (job)
    participant R as Informe

    U->>T: mensaje (texto, voz o foto)
    T->>I: update
    I->>L: registra el evento crudo (único por proveedor + id)
    alt el update ya existía
        L-->>I: duplicado
        I-->>T: sin efecto (el replay no duplica)
    else evento nuevo
        opt voz
            I->>M: transcripción local
            M-->>I: texto + confianza
            Note over I: bajo el umbral no se apunta nada:<br/>se propone la frase y espera un sí
        end
        opt foto
            I->>M: nombra lo que ve (sin cifras)
            M-->>I: lista de alimentos
            Note over I: la propuesta queda pendiente de un sí
        end
        I->>P: texto
        alt el parser lo reconoce
            P->>N: alimentos + cantidades declaradas
        else no lo reconoce
            P->>M: canonicaliza el lenguaje
            M-->>P: estructura sin cifras nuevas
            P->>N: se vuelve a pasar por el parser
        end
        N->>L: comida con fuente, confianza e intervalo por ítem
        I-->>T: confirmación breve
    end
    J->>L: agrega el día (no relee el chat)
    J->>R: snapshot diario
    R-->>T: informe y gráfica, cifra a cifra desde el snapshot
```

Puntos que el diagrama resume:

1. **El evento crudo se guarda siempre**, también cuando la voz no se entiende o la foto no se puede analizar. Lo que no se crea en esos casos es el registro de comida.
2. **Ambigüedad crítica en caliente, el resto al cierre.** El sistema interrumpe solo cuando la duda cambia mucho la cifra. Las demás dudas se registran con su intervalo y, al cerrar el día, se preguntan como mucho unas pocas, elegidas por la energía que está en juego. La pregunta nunca bloquea el informe.
3. **Una corrección es una revisión.** "El arroz era en crudo" crea una entrada nueva que apunta a la anterior; la anterior queda marcada y fuera de los cálculos.
4. **El cierre es determinista y serializado.** Un bloqueo de la base de datos evita dos cierres simultáneos, y un arranque posterior recupera los días que quedaron sin cerrar.

## 5. Vista de ejecución — el verificador de cifras del coach

```mermaid
flowchart TD
    q["Mensaje del usuario"] --> r{"¿Empieza como<br/>una pregunta al coach?"}
    r -- "no" --> reg["Sigue el flujo de registro<br/>(perder una respuesta es barato;<br/>perder un registro no)"]
    r -- "sí" --> s{"¿Tema de un<br/>profesional sanitario?"}
    s -- "sí" --> fijo["Texto fijo de derivación<br/>SIN llamar al LLM"]
    s -- "no" --> exp["El código arma el expediente<br/>solo lectura, cifras ya calculadas,<br/>cada una con su unidad"]
    exp --> llm["Una llamada al LLM<br/>sin herramientas, sin SQL, sin credenciales"]
    llm --> v{"Verificador en código"}
    v -- "cifra con unidad que no está<br/>en el expediente con esa unidad" --> x
    v -- "cifra suelta que no está<br/>en el expediente" --> x
    v -- "fecha u hora que no es<br/>del expediente" --> x
    v -- "cifra escrita con letra<br/>delante de una magnitud" --> x
    v -- "lenguaje de diagnóstico" --> x
    v -- "todo comprobado" --> ok["Se envía la respuesta"]
    x["La respuesta ENTERA se descarta<br/>(no se parchea la cifra)"] --> n{"¿Quedan intentos?"}
    n -- "sí: un reintento que dice<br/>por qué falló el anterior" --> llm
    n -- "no" --> caida["Texto fijo:<br/>ahora no puedo contestar bien a eso<br/>+ consultas deterministas disponibles"]
```

### Qué contiene el expediente

Lo arma el código en cada pregunta y es lo único que el modelo ve del usuario: el objetivo declarado, el último pesaje, el día de hoy hasta el momento, el cierre del día anterior, el resumen de las últimas semanas, los entrenos recientes, los alimentos más habituales y los últimos turnos de la conversación.

Dos decisiones de diseño:

- **Se reutilizan los textos que el sistema ya enseña**, en lugar de volcar tablas. Sus cifras ya pasaron por el código que sabe cuándo un día está a medias, y sus frases ya dicen la calidad del dato. El modelo no puede leer mal una columna.
- **Cada cifra va escrita con su unidad.** Es lo que permite al verificador ligar valor y magnitud.

La conversación reciente es contexto, no fuente: una cifra que aparezca en un mensaje anterior no autoriza a usarla.

### Qué comprueba el verificador

| Comprobación | Ejemplo que no pasa |
|---|---|
| Cifra con unidad presente en el expediente con esa unidad | Un valor que en el expediente está en gramos, dicho en kilocalorías |
| Cifra suelta presente en el expediente | Una media o una resta hecha por el modelo |
| Fecha u hora presente en el expediente | Una fecha que el modelo deduce |
| Sin numerales con letra delante de una magnitud | "Tres mil kilocalorías", "el doble" |
| Sin lenguaje de diagnóstico o tratamiento | Cualquier término de esa lista |

### Qué pasa cuando falla

1. La respuesta entera se descarta. No se edita.
2. Queda una traza sin contenido: cuántas cifras quedaron fuera y si hubo lenguaje prohibido.
3. Hay un único reintento, en el que el modelo recibe el motivo genérico del descarte.
4. Si el reintento tampoco pasa, sale un texto fijo. Si lo que falló fue el lenguaje, el texto fijo es el de derivación a un profesional.

### Por qué una sola llamada y sin herramientas

Se descartó un agente con herramientas o con consultas generadas por el modelo: es más lento, y sus cifras no se pueden auditar. La evidencia publicada sobre agentes que razonan con datos personales de salud apunta en la misma dirección: los modelos fallan mucho más cuando calculan ellos que cuando las cifras las pone el código. Lo previsto como ampliación son consultas tipadas de una lista cerrada, ejecutadas por código.

## 6. Red de regresión

| Capa | Qué protege |
|---|---|
| Tests unitarios y de integración | Parsers, motores, informes, adaptadores, jobs |
| Invariantes numerados con test | Idempotencia, trazabilidad de cifras, procedencia obligatoria, revisiones, arranque que falla sin configuración, historial de objetivos, descarte de filas vacías del dispositivo, ninguna porción asumida, pausas |
| Replay de campo | El conjunto de mensajes de uso real se reproduce por el camino determinista y se compara con un esperado versionado; además, ninguno puede acabar como "comida fantasma" |
| Evaluación del coach | Conjunto de preguntas contra la base de datos, sin escribir; mide respuestas contestadas, degradadas, derivadas y latencia |
| Gates deterministas con autoprueba | Reglas estructurales que no dependen de la suite |
| CI | Lint, suite, gates y secretos en cada pull request listo para revisión |

Un invariante vive fuera de la suite a propósito: que todo job tenga una tarea del sistema que lo lance. No se puede probar dentro del proceso, y se verifica con el script que registra las tareas.

## 7. Despliegue

Un equipo personal con PostgreSQL en contenedor. Dos arranques programados al día (intake matinal con relevo del proceso de larga vida, y cierre nocturno), el informe semanal y la copia. El proceso de intake se releva también después de cada mezcla de código, porque un proceso vivo sigue ejecutando el código con el que arrancó.

No hay entorno de producción multiusuario. El paso a un servidor en la UE está decidido como siguiente movimiento cuando el alojamiento local sea el límite.

## 8. Lo que no se publica

Componentes y código (C4 niveles 3 y 4), el modelo de datos completo, los prompts, los umbrales y las constantes de los motores, la tabla nutricional, los runbooks y los conjuntos de mensajes de prueba, que contienen datos reales del autor.
