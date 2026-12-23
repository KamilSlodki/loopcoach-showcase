# Visión general

> Loopcoach es una herramienta personal de un solo usuario. No es un producto sanitario y no da consejo médico. Este documento no contiene datos reales de salud.

## 1. Qué es

Un sistema personal de rendimiento que une tres cosas que normalmente viven separadas:

- una **pulsera de actividad** (Polar Loop) leída por la API oficial del fabricante;
- un **diario conversacional** por Telegram donde las comidas, el peso y los entrenos se registran escribiendo, hablando o mandando una foto;
- un **coach conversacional** que contesta preguntas sobre esos datos.

Todo cae en un ledger personal con procedencia. Los cálculos los hace código determinista. El modelo de lenguaje solo interpreta lo que el usuario dice y explica lo que el código ya calculó.

Es el único proyecto del portfolio del autor que integra un dispositivo que se lleva puesto.

## 2. Objetivos de calidad

| Prioridad | Objetivo | Cómo se sostiene |
|---|---|---|
| 1 | **Ninguna cifra inventada** | Frontera interpretar / calcular / explicar; verificador de cifras en código; invariante de trazabilidad con tests |
| 2 | **Ninguna falsa precisión** | Fuente, confianza e intervalo por alimento; calidad del dato por día; "no sé" es una salida legítima |
| 3 | **Registrar cuesta segundos** | Voz y foto; preguntas solo ante ambigüedad crítica; el resto de dudas se agrupan al cierre del día |
| 4 | **Nada se pierde ni se duplica** | Evento crudo antes que interpretación; idempotencia por identificador externo; correcciones como revisiones |
| 5 | **Las averías avisan** | Supervisor, chequeo del entorno en cada arranque, alerta por canal independiente |

## 3. Principios que no se rompen sin una ADR nueva

1. El LLM interpreta y explica; nunca calcula ni decide.
2. La energía que da el dispositivo es una señal, no la verdad.
3. Toda cifra lleva procedencia y confianza.
4. El informe diario observa; el semanal compara con el objetivo. Ninguna decisión reacciona a un solo día.
5. Un cambio de plan se propone y lo acepta o rechaza el usuario. Nunca lo aplica el sistema por su cuenta.
6. Eventos, no relectura del chat: cada registro se persiste en el momento.
7. Bienestar, no medicina: prohibido el lenguaje de diagnóstico o tratamiento en las salidas.
8. Idempotencia en todos los bordes.
9. Los datos de salud no se escriben en registros de operación.
10. La zona horaria es un dato explícito; nunca fechas sin zona.

## 4. Restricciones

- **Un solo usuario.** No hay multiusuario ni está en el plan inmediato.
- **Alojamiento local.** El sistema corre en el equipo del autor. Si el equipo se suspende, los mensajes se procesan al volver.
- **Lo que el dispositivo no da, no se usa.** La pulsera no entrega frecuencia cardiaca continua; ninguna función depende de ella.
- **Sin interfaz web.** Las gráficas se renderizan en el servidor y viajan como imagen por el chat.
- **Descartado a propósito**: aplicación móvil propia, base vectorial, ajuste fino de modelos, microservicios, pagos y cualquier ajuste autónomo del plan por parte del modelo. Reabrir cualquiera exige una ADR con evidencia.

## 5. Contexto

Ver el diagrama de contexto en [`architecture.md`](architecture.md). Actores y sistemas externos:

| Elemento | Papel |
|---|---|
| Usuario | Registra, confirma propuestas y pregunta |
| Polar Loop + API oficial | Actividad, sueño, recuperación y sesiones. Se lee con un pull diario programado |
| Telegram | Única interfaz: entrada de texto, voz y foto; salida de confirmaciones, informes y gráficas |
| Proveedor de LLM y de visión | Solo lenguaje. Tras un adaptador intercambiable |
| Bases nutricionales públicas | Origen citado de las filas de la tabla nutricional y consulta por código de barras |

## 6. Conceptos transversales

- **Procedencia e incertidumbre.** Dos alimentos con la misma energía no son el mismo dato si uno viene de una etiqueta y otro de una estimación. El sistema guarda la diferencia y los informes la enseñan.
- **Cobertura distinta de confianza.** Un día registrado a la perfección dentro de una semana con huecos tiene buena confianza y mala cobertura. Son dos métricas, y las medias solo usan días registrados enteros.
- **Una pausa no es un hueco.** Si el usuario declara una pausa, esos días no entran en ningún denominador ni generan preguntas.
- **Proponer antes que registrar.** Todo lo que viene de un modelo (foto, voz dudosa, frase reescrita) es una propuesta que espera confirmación.
- **Estado desde evidencia.** Los documentos de estado llevan fecha de última verificación y las auditorías de uso contrastan lo que dicen los documentos con lo que hay en la base de datos.

## 7. Estado

Beta personal en uso desde agosto de 2026. Gate M0 cerrado con GO; hito M1 abierto. Detalle honesto en la sección "Estado y límites" del [`README`](../README.md#estado-y-límites).

## 8. Pregunta abierta

¿Herramienta personal o producto para terceros? No está decidido. Como herramienta personal, el autor trata sus propios datos. Como servicio, trataría categorías especiales de datos de otras personas (art. 9 del RGPD) y habría que revisar el encaje en la normativa europea de productos sanitarios y de inteligencia artificial antes de escribir una línea de multiusuario. Esa revisión no está hecha.
