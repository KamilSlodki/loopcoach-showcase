# Métricas verificables

> Cada cifra de este showcase es una medida del **proyecto** (historial, tests, decisiones), nunca del usuario. Aquí no hay ningún dato de salud. Los comandos se ejecutan en la raíz del repositorio privado; se publican para que se vea cómo se obtuvo cada número, no porque el lector pueda repetirlos.

Fecha de comprobación: **23/12/2026**. Último commit del repositorio privado en esa fecha: 30/11/2026.

## Cifras del hero

Todas se redondean a la baja.

| Cifra publicada | Valor medido | Comando |
|---|---|---|
| 440+ commits | 447 | `git rev-list --count HEAD` |
| 1 400+ funciones de test | 1 411 | `git ls-files "tests/*.py" "tests/**/*.py" \| xargs grep -h -E "^\s*(async )?def test_" \| wc -l` |
| 110+ ficheros de test | 112 | `git ls-files "tests/*.py" "tests/**/*.py" \| grep -c "test_"` |
| 30+ ADR | 31 (ADR-000 a ADR-030) | `grep -c -E "^### ADR-[0-9]{3} " docs/01_ADR.md` |
| 12 invariantes numerados | 12 (INV-001 a INV-012) | `grep -c -E "^\| INV-" docs/07_GATES.md` |

Cómo leerlas:

- **Funciones de test** es un conteo estático de definiciones. Un test parametrizado cuenta una vez, así que el número de casos que ejecuta la suite es mayor. No se ha ejecutado la suite para este showcase; el estado de la suite lo certifica el CI del repositorio privado en cada pull request.
- **Invariantes**: de los 12, uno no tiene test porque el motor al que se refiere no está construido; figura en una lista de excepciones con fecha de caducidad que un gate vigila. Otro vive fuera del proceso y se verifica con el script que registra las tareas programadas, no con la suite.
- **ADR**: varias llevan addenda fechadas que corrigen la decisión original. El conteo es de decisiones, no de addenda.

## Otras medidas del proyecto

| Medida | Valor | Comando |
|---|---|---|
| Primer commit | 10/08/2026 | `git log --reverse --format=%cs \| head -1` |
| Último commit | 30/11/2026 | `git log -1 --format=%cs` |
| Migraciones de base de datos | 30 | `git ls-files migrations/versions \| grep -c "\.py$"` |
| Scripts de gate con autoprueba | 8 | `ls scripts/gate-*.py \| wc -l` |
| Jobs del CI | 2 | lectura de `.github/workflows/ci.yml` |

## Tiempo en uso

| Hecho | Fecha | Fuente |
|---|---|---|
| Arranque del proyecto | Agosto de 2026 | Primer commit |
| Gate M0 cerrado con GO | Agosto de 2026 | ADR de integración con el dispositivo, addendum de cierre |
| Coach conversacional activado | 30/11/2026 | ADR del coach y documento de estado |

Del cierre del gate M0 al último commit hay **algo más de tres meses de operación**. No es uso diario ininterrumpido y este showcase no lo afirma: en ese periodo hubo una caída del servicio de varios días y tramos sin registrar, documentados en las retrospectivas del proyecto. Diciembre de 2026 no tiene commits y su uso no se ha comprobado para este documento.

## Cifras que no se publican

- Cualquier dato del usuario: peso, energía, sueño, frecuencia cardiaca, comidas, fechas de entrenos.
- Resultados de la evaluación del coach y del benchmark de visión: se midieron contra datos reales y no se han vuelto a ejecutar para este showcase.
- Umbrales, constantes y versiones de la tabla nutricional.

## Datos de las gráficas

Las gráficas y el informe de [`../samples/`](../samples/) se generan con `python samples/generate_synthetic.py` (semilla fija, persona ficticia). No guardan relación con ningún dato real.
