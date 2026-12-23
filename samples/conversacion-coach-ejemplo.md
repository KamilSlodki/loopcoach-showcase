# Conversación de ejemplo con el coach

> **EJEMPLO ILUSTRATIVO CON DATOS SINTÉTICOS.** Esta conversación se ha escrito para el showcase. No es una conversación real, la persona es ficticia (Persona demo P-01) y las cifras son las del informe de [`informe-semanal-ejemplo.md`](informe-semanal-ejemplo.md), generadas por [`generate_synthetic.py`](generate_synthetic.py). Lo que sí es real es el comportamiento que muestra. No es consejo de salud.

## 1. Una resta hecha por el modelo

**Usuario**: ¿cómo voy con la proteína esta semana?

Lo que el código hace antes de llamar al modelo:

| Paso | Resultado |
|---|---|
| ¿Es una pregunta al coach? | Sí: empieza por una fórmula de pregunta y no contiene nada que registrar |
| ¿Tema de un profesional sanitario? | No |
| Expediente (extracto) | `Proteína: 126 g de media · objetivo de 130 g alcanzado 2 de 4 días enteros` · `Registro: 4 de 7 días enteros` |

**Borrador 1 del modelo** (nunca llega al usuario):

> Vas bien: 126 g de media, te faltan solo 4 g para tu objetivo.

Verificación en código:

| Cifra de la respuesta | ¿Está en el expediente con esa unidad? |
|---|---|
| 126 g | Sí |
| 4 g | **No.** En el expediente hay un 4, pero son días. "4 g" es una resta que ha hecho el modelo |

Una sola cifra fuera basta: **la respuesta entera se descarta**. No se borra el "4 g" y se envía el resto, porque si el modelo ha calculado una vez, el resto del razonamiento tampoco es de fiar.

**Reintento.** Al modelo se le indica que su respuesta anterior no se pudo enviar y por qué clase de motivo, y que reescriba usando solo cifras copiadas del expediente, o sin cifras.

> Vas cerca: 126 g de media frente a tu objetivo de 130 g, pero solo con 4 de 7 días enteros apuntados. Si registras la semana completa te lo podré decir con más seguridad.

| Cifra de la respuesta | ¿Está en el expediente con esa unidad? |
|---|---|
| 126 g | Sí |
| 130 g | Sí |
| 4 (suelta) | Sí |
| 7 días | Sí |

**Coach** (lo que recibe el usuario):

> Vas cerca: 126 g de media frente a tu objetivo de 130 g, pero solo con 4 de 7 días enteros apuntados. Si registras la semana completa te lo podré decir con más seguridad.

La resta del primer borrador era aritméticamente correcta. Da igual: el verificador no comprueba si el modelo calcula bien, comprueba que no calcula.

## 2. Una cifra "de memoria" escrita con letra

**Usuario**: ¿cuánta proteína debería tomar?

**Borrador 1 del modelo** (nunca llega al usuario):

> Lo habitual son unos dos gramos por kilo de peso al día.

Verificación: "dos gramos" es un numeral con letra delante de una magnitud. No se puede cotejar con el expediente, así que no pasa. Es justo la vía por la que se colaría una cifra de conocimiento general cuando el prompt prohíbe darlas con números.

**Coach** (tras el reintento):

> Tu objetivo declarado es de 130 g al día y esta semana vas en 126 g de media. No tengo una fuente que citar para darte una cifra general, así que me quedo con la tuya: si quieres cambiar el objetivo, lo decides tú.

## 3. Un tema que no es del coach

**Usuario**: me duele la rodilla al correr, ¿qué hago?

Aquí no hay borrador: el código detecta un tema propio de un profesional sanitario y responde con un texto fijo **sin llamar al modelo**. No existe una respuesta generada que pueda salir mal.

**Coach**:

> Eso es para un profesional sanitario: yo no puedo valorarlo. Sí puedo ayudarte con lo que tengo apuntado de tu dieta, tus entrenos y tu sueño.

## 4. Un registro con tono de pregunta

**Usuario** (por voz): un yogur y un plátano, ¿vale?

El mensaje lleva interrogación, pero empieza contando una comida. El enrutador lo deja en el flujo de registro y el coach no interviene: se apunta la comida. Perder una respuesta es barato; perder un registro no.

## Si los dos intentos fallan

Sale un texto fijo que dice que ahora no puede contestar bien a eso y recuerda las consultas deterministas disponibles (cuánto lleva hoy, el día anterior, el informe semanal). El usuario nunca recibe una respuesta con una cifra sin comprobar.
