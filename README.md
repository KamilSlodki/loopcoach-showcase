# Loopcoach

**Sistema personal de rendimiento con dispositivo corporal: una pulsera Polar Loop por API oficial y un registro conversacional por Telegram (texto, voz y foto) alimentan un ledger con procedencia; motores deterministas hacen todos los cálculos y el LLM solo interpreta y explica. Un verificador en código descarta toda respuesta del coach con una cifra que no esté en el expediente calculado ni en la pregunta del usuario (única holgura: enteros muy pequeños sin unidad).**

[![Status](https://img.shields.io/badge/status-beta%20personal%20en%20uso-yellow.svg)](#estado-y-límites)
[![Role](https://img.shields.io/badge/role-Forward%20Deployed%20AI%20Engineer%20%C2%B7%20AI%20Solutions-blueviolet.svg)](#contacto)
[![ADRs](https://img.shields.io/badge/ADRs-30%2B%20versionadas-orange.svg)](#decisiones-arquitectónicas-seleccionadas)
[![Tests](https://img.shields.io/badge/tests-1400%2B-success.svg)](docs/metrics.md)
[![Data](https://img.shields.io/badge/datos%20de%20este%20repo-100%25%20sint%C3%A9ticos-informational.svg)](#nota-sobre-este-repositorio)
[![Stack](https://img.shields.io/badge/stack-Python%20%7C%20FastAPI%20%7C%20PostgreSQL-informational.svg)](#stack-técnico)

> **Para founding / staff AI roles** — un LLM dentro de una herramienta personal en uso, al que se le ha quitado por diseño la capacidad de calcular: frontera interpretar / calcular / explicar fijada en una ADR, verificador de cifras en código delante de cada respuesta del coach, replay de mensajes de campo como red de regresión y gates que se autoprueban en las dos direcciones. Integración con hardware real validada con un gate bloqueante antes de construir encima.

<table>
<tr>
<td align="center" width="33%"><sub>HISTORIAL DE CAMBIO</sub><br/><b>440+ commits</b><br/><sub>desde agosto de 2026, un solo autor</sub></td>
<td align="center" width="33%"><sub>RED DE REGRESIÓN</sub><br/><b>1 400+ funciones de test</b><br/><sub>en 110+ ficheros · 12 invariantes numerados</sub></td>
<td align="center" width="33%"><sub>DECISIONES ESCRITAS</sub><br/><b>30+ ADR</b><br/><sub>con contexto, alternativas y addenda</sub></td>
</tr>
</table>

Cada cifra tiene su comando en [`docs/metrics.md`](docs/metrics.md). Comprobadas el 23/12/2026 y redondeadas a la baja.

> **Qué es y qué no es.** Loopcoach es una **herramienta personal** del autor, con un solo usuario. **No es un producto sanitario, no diagnostica y no da consejo médico.** Este repositorio no contiene código del producto ni un solo dato real de salud: todas las gráficas, cifras de ejemplo y conversaciones se han generado con datos sintéticos de una persona ficticia.

---

## El problema

Quien quiere seguir de verdad su nutrición, su entrenamiento y su descanso acaba con tres fuentes que no se hablan: una pulsera que mide, una aplicación donde apuntar comidas a mano y un chat con un modelo de lenguaje al que preguntar. Las tres fallan por el mismo sitio, la cifra:

1. **La pulsera da un gasto energético que parece exacto y no lo es.** Un sensor de muñeca no ve bien el trabajo de fuerza y puede contar como actividad vigorosa un movimiento de brazo. Restarle la ingesta produce un "déficit" cuyo error es del tamaño del propio déficit.
2. **Apuntar comidas cuesta tanto que se deja de hacer.** El cuello de botella no es técnico, es humano: si registrar una comida lleva más de unos segundos, el diario se abandona.
3. **Un LLM que calcula se equivoca sin avisar.** Suma mal, redondea, mezcla unidades y cita cifras "de memoria" con el mismo tono con el que cita las correctas. Sobre datos personales, eso es peor que no contestar: el usuario se lo va a creer.

## La solución

Un sistema con una regla que domina todas las demás: **el LLM nunca calcula**.

- **Interpretar** (lenguaje → estructura): "un yogur y un plátano" dicho por voz se convierte en alimentos y cantidades. Aquí sí trabaja un modelo cuando el parser determinista no basta, pero solo para nombrar.
- **Calcular** (estructura → cifras): energía, macronutrientes, medias, coberturas y balances salen de código determinista contra una tabla nutricional versionada, y cada cifra lleva su fuente y su confianza.
- **Explicar** (cifras → lenguaje): los informes son plantillas deterministas; el coach conversacional redacta con un LLM, pero su respuesta solo se envía si un verificador en código encuentra **cada cifra, con su unidad**, en el expediente que el propio código preparó.

El resultado es un chat en el que se puede hablar con naturalidad y en el que, aun así, ninguna cifra es una opinión del modelo.

---

## El sistema en acción (datos sintéticos)

Las cuatro gráficas siguientes reproducen el estilo de los informes diario y semanal. Las genera [`samples/generate_synthetic.py`](samples/generate_synthetic.py) con semilla fija para una persona ficticia. **No hay ningún dato real en ellas.**

| Tendencia de peso con media móvil | Ingesta frente a gasto orientativo |
|---|---|
| <img src="assets/screenshots/01-tendencia-peso.png" alt="Tendencia de peso con media móvil de 7 días, datos sintéticos" width="430" /> | <img src="assets/screenshots/02-balance-calorico.png" alt="Ingesta frente a gasto orientativo con rango, datos sintéticos" width="430" /> |
| La media no se dibuja sin pesajes suficientes: el sistema prefiere un hueco a una extrapolación. | El gasto se enseña con su rango y la etiqueta "orientativo". Un día a medias no entra en ninguna media. |

| Proteína frente a objetivo | Carga de entrenamiento |
|---|---|
| <img src="assets/screenshots/03-proteina-vs-objetivo.png" alt="Proteína diaria frente al objetivo declarado, datos sintéticos" width="430" /> | <img src="assets/screenshots/04-carga-entrenamiento.png" alt="Minutos de entrenamiento por semana y tipo, datos sintéticos" width="430" /> |
| Un día sin registrar es un hueco, no un cero. | Minutos declarados por semana frente a las sesiones objetivo. |

Informe semanal de ejemplo, generado por el mismo script: [`samples/informe-semanal-ejemplo.md`](samples/informe-semanal-ejemplo.md).

### El verificador descartando una respuesta (ejemplo ilustrativo)

Conversación escrita para este showcase con los mismos datos sintéticos. Enseña el comportamiento real del mecanismo, no una conversación real. Versión completa y comentada en [`samples/conversacion-coach-ejemplo.md`](samples/conversacion-coach-ejemplo.md).

```
Usuario:  ¿cómo voy con la proteína esta semana?

  [expediente que arma el código]   proteína: 126 g de media · objetivo 130 g · 4 de 7 días enteros
  [borrador 1 del LLM]              "Vas bien: 126 g de media, te faltan solo 4 g para tu objetivo."
  [verificador]                     "4 g" no está en el expediente con esa unidad: es una resta
                                    hecha por el modelo. La respuesta entera se descarta.
  [reintento, con el motivo]        "Vas cerca: 126 g de media frente a tu objetivo de 130 g, pero
                                    solo con 4 de 7 días enteros apuntados. Si registras la semana
                                    completa te lo podré decir con más seguridad."
  [verificador]                     126 g, 130 g, 4 y 7 están en el expediente. Se envía.

Coach:    Vas cerca: 126 g de media frente a tu objetivo de 130 g, pero solo con 4 de 7 días
          enteros apuntados. Si registras la semana completa te lo podré decir con más seguridad.
```

La resta era correcta. Se descarta igual: el verificador no comprueba si el modelo ha calculado bien, comprueba que no ha calculado.

---

## La tesis técnica: el LLM nunca calcula

Lo que sigue describe mecanismos que existen en el código del repositorio privado y que se han leído uno a uno antes de escribir esta sección. Lo que no se pudo verificar no se describe.

### 1. Tres responsabilidades separadas

| Fase | Quién la hace | Qué produce | Qué tiene prohibido |
|---|---|---|---|
| Interpretar | Parser determinista; si no reconoce el texto, un LLM que canonicaliza; visión para fotos; STT local para voz | Alimentos, cantidades declaradas, actividad, duración | Producir energía o macronutrientes. El esquema de salida de la visión no tiene ningún campo de energía ni de masa |
| Calcular | Motores deterministas | Cifras con fuente, confianza e intervalo | Depender de un modelo |
| Explicar | Plantillas deterministas (informes) y un LLM (coach) | Texto para el chat | Introducir una cifra que no venga de la fase anterior |

El modelo no recibe herramientas, credenciales ni acceso a la base de datos, y su salida nunca se ejecuta ni se interpreta como orden. Un gate estático impide además que el nombre de un proveedor de LLM o de visión aparezca fuera de su adaptador.

### 2. El ledger

- **Evento antes que interpretación.** Cada mensaje entrante y cada dato de la pulsera se guarda primero como evento crudo, con una restricción de unicidad por proveedor e identificador externo. Reprocesar el mismo mensaje no duplica nada (invariante con test).
- **Corregir es añadir.** Una corrección crea una revisión que apunta a la entrada original; la original queda marcada como corregida y no se borra (invariante con test). No se describe aquí como una cadena criptográfica porque no lo es: es un historial por revisiones.
- **Ninguna cifra sin procedencia.** Cada alimento persiste su fuente nutricional, el identificador en esa fuente, su confianza y el nivel de su porción (pesada, unidad contable, medida casera, declarada por el usuario...). La columna es obligatoria en el esquema y el modelo de datos la valida.
- **Ninguna cantidad asumida.** Si el usuario no dijo cuánto, no hay cifra: la comida queda apuntada sin energía en lugar de con una ración inventada (invariante con test sobre el replay de campo).
- **El cierre agrega, no reconstruye.** El informe diario parte de un snapshot calculado sobre el ledger; nunca vuelve a leer el chat.

### 3. Los motores deterministas

- **Nutrición**: parser de comidas en español (cantidades, unidades, medidas caseras, platos compuestos, tandas cocinadas y repartidas) contra una tabla local versionada cuyas filas citan bases públicas. Las fuentes se resuelven por jerarquía: receta propia, etiqueta o código de barras, bases públicas, tabla local y, solo al final, porción estimada.
- **Métricas**: snapshot diario y semanal con un bloque de calidad del dato, estado de cada día (registrado entero, a medias, sin registrar), rangos personales y un **gasto orientativo** que se construye con términos explicables y se enseña siempre con rango y con esa etiqueta. La cifra cruda de la pulsera se guarda y se muestra como "lo que dice la pulsera", pero no se resta de la ingesta.
- **Objetivos**: el objetivo lo declara el usuario; el historial es inmutable y hay exactamente uno vigente (invariante con test). El motor que propondría cambios de plan **no está construido**: ver [Estado y límites](#estado-y-límites).

### 4. El verificador de cifras del coach

Activo desde el 30/11/2026. El camino de una pregunta es: expediente armado por código → una sola llamada al LLM → verificación en código → respuesta. El expediente es de solo lectura, contiene únicamente cifras ya calculadas y cada una va escrita con su unidad.

Comprobaciones sobre la respuesta del modelo:

1. **Cifra con unidad**: tiene que estar en el expediente con esa misma unidad. Que el número exista no basta si allí eran gramos y la respuesta dice kilocalorías.
2. **Cifra suelta**: tiene que estar en el expediente. La única holgura es un entero muy pequeño que no va delante de una unidad ("las 3 primeras").
3. **Fechas y horas** no cuentan como fuente de cifras: una fecha del expediente no autoriza a usar sus números como cantidades, y una fecha en la respuesta tiene que ser una fecha del expediente.
4. **Cifras escritas con letra** delante de una magnitud ("tres mil kilocalorías", "el doble") no se pueden comprobar y por tanto no pasan.
5. **Lenguaje**: una segunda comprobación rechaza vocabulario de diagnóstico o tratamiento.

Qué ocurre cuando falla una sola comprobación: **la respuesta entera se descarta**. No se corrige la cifra, porque si el número es inventado puede serlo también el razonamiento que lo rodea. Hay un único reintento, en el que al modelo se le dice por qué falló el anterior; si tampoco pasa, sale un texto fijo que remite a las consultas deterministas del sistema. En el registro de la operación queda cuántas cifras quedaron fuera, nunca el contenido.

Antes del verificador hay dos filtros, también en código: un enrutador que decide si el mensaje es una pregunta (conservador hacia el registro) y una lista de temas propios de un profesional sanitario, que se contestan con un texto fijo **sin llamar al modelo**.

Límite conocido y documentado: la pregunta del usuario sí es fuente, de modo que una cifra que él mismo escriba puede repetirse en la respuesta.

### 5. Replay de campo como red de regresión

El conjunto de mensajes de campo se reproduce entero contra el camino determinista (con visión y LLM desactivados) sobre una base de datos de test, y se comprueban dos cosas distintas:

- una **aserción global**, que no depende de ningún esperado: ningún mensaje acaba como "comida fantasma" (sin alimentos, sin energía y con vocabulario de entrenamiento);
- una **aserción por día** contra un fichero de esperados versionado: comidas con cifra, apuntes sin cifra, entrenos y pesajes.

Los audios se reproducen con la transcripción y la confianza que midió el motor de voz en su momento. Cada revisión de uso real añade sus casos. El coach tiene además su propio conjunto de preguntas de evaluación, que se pasa contra la base de datos sin escribir en ella antes de cada cambio de prompt o de expediente.

Esos ficheros contienen mensajes y datos reales del autor. Es la razón por la que el repositorio del producto es privado y por la que aquí solo se describe el mecanismo.

### 6. Gates

- **Gate M0, cerrado con GO en agosto de 2026.** Regla bloqueante escrita el primer día: nada del coach se construye hasta tener la matriz real de campos que la pulsera entrega para la cuenta del autor. Que un endpoint exista no garantiza que el dispositivo rellene sus campos. El gate se cerró con diez días de datos reales y cambió tres decisiones de diseño (ver [reto 1](#1-que-el-endpoint-exista-no-significa-que-el-dato-llegue-gate-m0-agosto-2026)).
- **Gates deterministas** con orquestador multiplataforma: tamaño máximo de fichero, fechas siempre con zona horaria, ningún secreto con valor por defecto, proveedores de LLM y visión solo en su adaptador, librería de gráficas solo en el suyo, invariantes declarados con test (o excepción con fecha de caducidad), zonas congeladas, índice documental, coste del CI. Cada gate tiene una autoprueba que demuestra que pasa con un árbol limpio y falla con cada violación sembrada: un gate que no puede fallar no es un gate.
- **CI** en cada pull request listo para revisión: lint, suite completa, autoprueba y ejecución de los gates, y detección de secretos contra una línea base. El hook local corre solo un subconjunto rápido.
- **Gate M1 ("bucle diario cerrado") sigue abierto.** Ver límites.

### 7. Entradas multimodales

- **Voz**: transcripción con un motor local, de modo que el audio no sale de la máquina. La confianza de la transcripción es un dato más del registro. El umbral depende de lo que está en juego: es más exigente cuando el mensaje lleva cifras. Por debajo del umbral no se apunta nada: se enseña la frase entendida y se espera un "sí" o un toque de botón. Si el motor de voz no está disponible, el sistema lo dice y pide el texto.
- **Foto de comida**: el modelo de visión **nombra** lo que ve; no devuelve energía ni gramos. Con los nombres trabaja el mismo parser y la misma tabla que con el texto. La propuesta espera confirmación y sin ella no existe ningún registro. La imagen se borra tras el análisis, también si el análisis falla. Si el usuario describe la comida mientras la propuesta está viva, gana su descripción.
- **Rescate y reescritura**: cuando el parser no entiende una frase, el LLM la canonicaliza y el resultado vuelve a pasar por el parser. La reescritura no puede introducir ningún número que no estuviera en el mensaje, y una cantidad deducida por contexto se guarda con el nivel de porción más incierto, nunca como pesada.

---

## Stack técnico

| Capa | Tecnología | Nota |
|---|---|---|
| Lenguaje | Python 3.12+ | |
| API y servicio | FastAPI | Monolito modular, un solo desplegable |
| Sistema de registro | PostgreSQL 16 + Alembic | Migraciones en cadena única; sin Redis ni colas externas |
| Interfaz | Telegram Bot API | Webhook con secreto o polling; botones de confirmación |
| Dispositivo | Polar Loop vía Polar AccessLink (OAuth2) | Pull diario programado; nunca scraping |
| LLM | Adaptador neutral respecto al proveedor | El nombre del proveedor no puede aparecer fuera del adaptador (gate) |
| Visión | Adaptador propio | Apagada por defecto; activación explícita |
| Voz | Motor de transcripción local | El audio no sale de la máquina |
| Nutrición | Tabla local versionada + Open Food Facts por código de barras | Filas con cita a bases públicas |
| Gráficas | matplotlib en servidor, PNG por el chat | Sin interfaz web |
| Calidad | pytest, ruff, pre-commit, detect-secrets, GitHub Actions | Gates con autoprueba |

---

## Arquitectura

Detalle completo en [`docs/architecture.md`](docs/architecture.md). Fuentes de los diagramas en [`assets/diagrams/`](assets/diagrams/).

### Nivel 1 — Contexto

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

### Flujo del verificador de cifras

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

El diagrama de contenedores y el flujo completo de un mensaje desde Telegram hasta el informe están en [`docs/architecture.md`](docs/architecture.md).

---

## Decisiones arquitectónicas seleccionadas

El repositorio privado mantiene 31 ADR (ADR-000 a ADR-030), varias con addenda fechadas que corrigen la decisión original. Seis representativas:

| ADR | Decisión | Por qué importa |
|---|---|---|
| **El LLM no es motor de cálculo** | El modelo solo convierte lenguaje en estructura validable y datos ya calculados en lenguaje. Sin herramientas, sin SQL, sin escritura directa. | Hace posible exigir trazabilidad del 100 % de las cifras. Se descartó el "agente con herramientas" por inauditable. |
| **Gate de realidad del dispositivo antes de construir** | Nada del coach hasta medir qué campos entrega de verdad la pulsera para la cuenta del autor. | El gate cambió tres decisiones que se habrían tomado mal leyendo solo la documentación de la API. |
| **La incertidumbre es un dato de primer nivel** | Fuente, confianza, nivel de porción e intervalo por alimento; bloque de calidad por día. | Una cifra de etiqueta y una estimación a ojo no valen lo mismo, y el informe lo dice. |
| **Las calorías del dispositivo son una señal, no la verdad** | Prohibido "ingesta menos pulsera igual a déficit". Gasto orientativo con otro nombre, otra etiqueta y rango; mantenimiento medido solo cuando haya datos. | Evita la falsa precisión, que es el fallo típico del sector. El nombre de la magnitud forma parte de la decisión. |
| **La visión identifica, nunca cuantifica calorías** | La foto propone alimentos; la tabla mide; el usuario confirma. Visión apagada por defecto y sujeta a un benchmark propio. | Aplica a los píxeles la misma frontera que al lenguaje: ninguna cifra de un modelo entra en el ledger. |
| **Coach conversacional: expediente de solo lectura y respuesta verificada** | Histórico agregado en un expediente armado por código, una llamada, verificación en código, texto fijo para temas sanitarios. | Convierte "el LLM no calcula" de una norma escrita en una propiedad que el código hace cumplir. |

---

## Retos técnicos resueltos

Cada reto sale de una ADR, de una retrospectiva o de un informe de ejecución del proyecto.

### 1. Que el endpoint exista no significa que el dato llegue (gate M0, agosto 2026)

- **Síntoma / contexto**: la API oficial documenta actividad, sueño, recuperación, frecuencia cardiaca continua y energía. El diseño inicial daba esos campos por disponibles.
- **Causa raíz**: la documentación describe la API, no lo que un modelo concreto de pulsera rellena para una cuenta concreta. Medido durante diez días: la generación actual de la API no devolvía la energía diaria, que solo existía en la generación anterior; la frecuencia cardiaca continua respondía correctamente y vacía todos los días; y sin un pull diario la pulsera retenía los datos y los volcaba en bloque varios días después.
- **Fix**: gate bloqueante con matriz de campos real antes de congelar el esquema. Tras el GO, la integración lee las dos generaciones de la API con el mismo token, ninguna función puede depender de frecuencia cardiaca fuera de una sesión detectada, y el pull diario pasó de recomendación a tarea programada.
- **Lección**: una integración con hardware se valida contra el dispositivo, no contra el contrato. El coste de esperar diez días fue mucho menor que el de construir un modelo de datos sobre campos que nunca llegan.

### 2. "El número aparece en el contexto" no basta para verificar una cifra (auditoría del coach, noviembre 2026)

- **Síntoma / contexto**: la primera versión del verificador aceptaba cualquier número de la respuesta que existiera en el expediente.
- **Causa raíz**: una cifra es un valor y una magnitud. La auditoría del diff, antes de mezclar, mostró tres vías de fuga: los dígitos de una fecha autorizaban cantidades, un valor en gramos se podía repetir como kilocalorías, y una cifra escrita con letra no se miraba. Precisamente esta última es por donde se colaría una cifra "de memoria" cuando el prompt prohíbe darlas.
- **Fix**: el expediente escribe cada cifra con su unidad; el verificador liga valor y unidad por familias, excluye fechas y horas como fuente, rechaza numerales con letra delante de una magnitud, y descarta la respuesta entera en lugar de parchearla.
- **Lección**: un guardarraíl para LLM se diseña contra la forma en que el modelo esquiva la regla, no contra la forma en que la cumple. Y comprobar es más fiable que pedir: el prompt prohíbe calcular, pero la garantía la da el código.

### 3. Un enrutador de preguntas que se comía los registros (auditoría del coach, noviembre 2026)

- **Síntoma / contexto**: el coach va delante del flujo que registra. Con la regla "si lleva interrogación, es una pregunta", mensajes que eran registros dichos con duda se quedaban sin apuntar.
- **Causa raíz**: la transcripción de voz añade interrogaciones cuando el hablante duda, y cerrar un entrenamiento o apuntar una comida con tono de pregunta es habitual. Un cierre de entrenamiento perdido deja la sesión abierta, y la comida siguiente se interpreta dentro de ella.
- **Fix**: el coach solo se queda un mensaje que **empieza** por una fórmula de pregunta o de petición de consejo; sin signo de interrogación solo valen fórmulas largas e inequívocas, sin cifras y sin nada que el parser reconozca como comida. Las consultas que ya tienen respuesta determinista no pasan por el coach.
- **Lección**: cuando un clasificador se pone delante de un flujo que escribe, su error barato y su error caro no son simétricos. Aquí perder una respuesta es barato y perder un registro no, y la regla se inclina a propósito.

### 4. Averías mudas: seis días caído sin que nadie avisara (octubre 2026)

- **Síntoma / contexto**: el servicio dejó de procesar mensajes durante seis días. Ningún test fallaba y el supervisor no vio nada.
- **Causa raíz**: al entorno virtual le faltaban paquetes y cada arranque programado abandonaba limpiamente antes de empezar. El supervisor solo vigilaba la muerte de un proceso vivo, no un arranque que se rinde. Días después, otra avería del mismo tipo: una dependencia opcional de voz estaba instalada pero rota, y el código trataba "roto" igual que "no instalado".
- **Fix**: un chequeo del entorno en cada arranque que compara lo instalado con lo que hay realmente en disco y repara; un aviso al usuario por un camino que **no depende del runtime que puede estar roto**; distinción explícita entre "opcional no disponible" e "instalado y averiado"; y un proceso que, si pierde la base de datos, sale con un código que el supervisor entiende en lugar de degradar en silencio.
- **Lección**: supervisar el proceso no es supervisar el servicio. El canal de alerta no puede compartir punto único de fallo con lo que vigila.

### 5. Tests en verde y un job que nadie lanzaba (auditoría de operación, agosto 2026)

- **Síntoma / contexto**: una auditoría no encontró ningún fallo de lógica y sí tres de operación. El cierre diario tenía su suite en verde y ninguna tarea del sistema operativo lo ejecutaba. El proceso de intake llevaba días vivo con el código del día en que arrancó, así que los cambios mezclados después no se estaban ejecutando.
- **Causa raíz**: la definición de "hecho" terminaba en el test. Nadie respondía a qué proceso concreto, a qué hora, ejecuta esto.
- **Fix**: un invariante nuevo que no se puede probar con la suite, porque vive fuera del proceso: todo job tiene una tarea del sistema que lo lanza, registrada por un único script idempotente, y todo proceso de larga vida se releva en cada arranque diario y después de cada mezcla.
- **Lección**: el anti-patrón de la "isla sin cablear" también existe en el tiempo. Una pieza sin disparador es código muerto con tests.

### 6. El gasto de la pulsera no se podía restar, y el usuario necesitaba ver un balance (octubre 2026)

- **Síntoma / contexto**: la petición era razonable: "cuánto como frente a cuánto gasto". La cifra de gasto del dispositivo daba valores inverosímiles algunos días.
- **Causa raíz**: las muestras de intensidad marcaban tramos vigorosos sin pasos, fuera de cualquier entrenamiento. No era un sesgo corregible con un factor, sino un artefacto del movimiento del brazo.
- **Fix**: no se corrigió la cifra del dispositivo ni se ocultó. Se creó una magnitud distinta, con nombre y etiqueta distintos: un gasto orientativo construido con términos explicables (reposo por fórmula, marcha por pasos, entrenos declarados, actividad ligera), sin los tramos vigorosos sin pasos, con rango, y un balance que solo existe en días registrados enteros y que ninguna propuesta de plan puede usar.
- **Lección**: cuando un dato no es fiable, la salida honesta no es elegir entre mostrarlo y esconderlo. Es darle a cada magnitud un nombre que diga lo que es y dejar que el consumidor sepa qué está usando.

---

## Observabilidad y operación

- **Registro de lo que dice el sistema**: todos los mensajes enviados (respuestas, informes, gráficas) quedan guardados con el mensaje al que contestan. Revisar una conversación no exige reproducirla.
- **Trazas sin contenido**: los registros de operación guardan tipos de fallo y recuentos, nunca texto de mensajes, cifras de salud ni prompts.
- **Jobs programados**: intake matinal con relevo del proceso, cierre diario, informe semanal y copia de seguridad. Los cierres se serializan con un bloqueo de la base de datos y un arranque posterior recupera los cierres pendientes.
- **Supervisión**: watchdog del proceso de intake, chequeo y reparación del entorno en cada arranque, y alerta al usuario por un canal independiente, limitada a una vez al día por emisor.
- **Auditoría del diff por agente antes de cada mezcla**, con los hallazgos cerrados o escritos, y retrospectiva tras cada revisión de uso real.

## Coste y escala

| Aspecto | Estado |
|---|---|
| Usuarios | Uno |
| Alojamiento | El equipo personal del autor, con PostgreSQL en contenedor. Un VPS en la UE está decidido como siguiente paso "cuando duela" y no antes |
| Coste de LLM | Sin coste por petición: se usa la suscripción del propio autor a través del adaptador |
| Coste de voz | Cero: transcripción local |
| Latencia del coach | Del orden de diez segundos por respuesta según la medición interna de noviembre de 2026; más cuando una respuesta se descarta y se reintenta. No se ha vuelto a medir para este showcase |
| Límite conocido | El equipo se suspende: los mensajes enviados mientras tanto se procesan al volver. Es un límite del alojamiento local, aceptado y documentado |

## Seguridad, privacidad y marco regulatorio

- **Posicionamiento**: bienestar y registro personal. El sistema tiene prohibido por diseño el lenguaje de diagnóstico o tratamiento, y los temas propios de un profesional sanitario se contestan con un texto fijo sin intervención del modelo.
- **Datos de salud**: peso, sueño, dieta y actividad son datos sensibles. No se escriben en registros de operación; el audio se transcribe en local; las fotos se borran tras el análisis; la visión está apagada por defecto y exige activación explícita; el expediente del coach no contiene identificadores ni fotos.
- **Secretos**: solo por entorno, sin valores por defecto (gate), con arranque que falla si faltan. Detección de secretos en el hook y en el CI.
- **Bordes**: el webhook verifica su secreto antes de cualquier lógica; idempotencia por identificador externo en todo importador.
- **Pregunta abierta: ¿personal o SaaS?** Hoy es una herramienta de un solo usuario sobre sus propios datos. Si se ofreciera a terceros, pasaría a tratar categorías especiales de datos (art. 9 del RGPD, con base jurídica, evaluación de impacto y contratos de encargo con cada proveedor) y habría que revisar su encaje en el Reglamento (UE) 2017/745 de productos sanitarios y en el Reglamento (UE) 2024/1689 de inteligencia artificial. Esa revisión no está hecha y no se da por resuelta aquí.

---

## Estado y límites

Lo que sigue es deliberadamente poco favorecedor.

- **Beta personal, un solo usuario.** No hay clientes, ni tráfico, ni multiusuario. Nada de lo descrito está probado con más de una persona.
- **Uso real desde agosto de 2026, con huecos.** El sistema ha operado más de tres meses, pero no todos los días: ha habido caídas del servicio de varios días y periodos sin registrar. Varias de las mejores decisiones del proyecto salen de auditorías de uso que empiezan con el usuario diciendo que no le resulta útil.
- **El hito M1 ("bucle diario cerrado") sigue abierto.** Exige siete días consecutivos de operación sin fallos, cifras trazables y copia restaurable demostrada. No se ha cumplido.
- **No es todavía un coach que decide.** El motor que propondría cambios de plan con aprobación del usuario no está construido, y su invariante figura sin test con una excepción fechada. El motor de mantenimiento energético está diseñado y permanece sin inicializar por falta de pesajes suficientes: hoy su salida correcta es "no sé".
- **El coach conversacional es reciente** (30/11/2026) y solo puede decir lo que el expediente contiene. Con pocos días registrados, su respuesta honesta suele ser "apunta más".
- **El verificador no demuestra que la respuesta sea buena**, solo que sus cifras salen del expediente. Una cifra que el usuario escribe en su pregunta puede repetirse. La lista de temas sanitarios es una lista, no un clasificador: lo que no está en ella pasa, y cada caso nuevo se añade con su test.
- **La precisión nutricional depende de la cantidad declarada.** Una prueba interna con alimentos pesados mostró que estimar gramos desde una foto no es fiable; por eso la foto sirve para lo no pesado y las cantidades críticas siguen viniendo del usuario.
- **Sin frecuencia cardiaca continua**: el dispositivo no la entrega y ninguna función depende de ella.

## Hoja de ruta

- Cerrar M1.
- Mantenimiento energético medido cuando haya pesajes suficientes; hasta entonces, gasto orientativo.
- Consultas tipadas de una lista cerrada para el coach, ejecutadas por código y nunca escritas por el modelo.
- Propuestas de cambio de plan con aprobación explícita del usuario.
- Decidir "personal o SaaS" con la revisión regulatoria por delante.

---

## Documentación

- [`docs/overview.md`](docs/overview.md) — problema, principios y alcance.
- [`docs/architecture.md`](docs/architecture.md) — C4 (contexto y contenedores), flujo de un mensaje y flujo del verificador.
- [`docs/metrics.md`](docs/metrics.md) — cada cifra de este README con su comando.
- [`docs/documentation-protocol.md`](docs/documentation-protocol.md) — las cinco capas documentales y qué se proyecta aquí.
- [`samples/`](samples/) — generador de datos sintéticos, informe semanal y conversación de ejemplo.

## Sistema operativo de ingeniería aplicado

Loopcoach se construye con el mismo sistema de ingeniería que el resto de proyectos del autor:

- Ciclo por tarea: descubrir, especificar, construir en rama dedicada, auditar el diff, mezclar, retrospectiva. Una tarea, una rama, un agente activo.
- Cada decisión estructural es una ADR con contexto, alternativas y consecuencias; las correcciones se añaden como addenda fechadas, no se reescribe la historia.
- Ninguna regla entra sin comando de verificación y mecanismo que la haga cumplir; los gates se autoprueban.
- El estado se declara desde evidencia y con fecha de última verificación, no desde prosa.
- Detalle del sistema documental en [`docs/documentation-protocol.md`](docs/documentation-protocol.md).

---

## Contacto

**SatData Solutions**
Valencia, España

- Email: solutions.satdata@gmail.com
- LinkedIn: [Kamil Slodki](https://www.linkedin.com/in/kamil-adrian-slodki/)
- Portfolio: [satdata-portfolio](https://github.com/KamilSlodki/satdata-portfolio)

> Disponible para roles founding / staff en sistemas de IA y para conversaciones técnicas sobre LLM en producción con garantías verificables.

---

## Nota sobre este repositorio

Este repositorio es la **vitrina técnica pública** de Loopcoach. No contiene el código fuente del producto, que vive en un repositorio privado porque incluye datos reales de salud del autor como material de prueba. Todo lo que aquí parece un dato (gráficas, informe, conversación) es **sintético**, generado por [`samples/generate_synthetic.py`](samples/generate_synthetic.py) para una persona ficticia.

Loopcoach es una herramienta personal. No es un producto sanitario y nada de este repositorio es consejo médico, nutricional ni de entrenamiento.

Polar, Polar Loop, Polar Flow y AccessLink son marcas de Polar Electro Oy. Telegram es una marca de Telegram FZ-LLC. Se nombran porque son las integraciones públicas que usa el sistema. No existe afiliación, patrocinio ni respaldo de esas empresas ni de ningún otro proveedor mencionado.
