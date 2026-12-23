"""Genera el material visual del showcase con DATOS 100 % SINTETICOS.

Nada de lo que produce este script sale de una persona real: la serie se inventa aqui, con una
semilla fija, para una persona ficticia ("Persona demo P-01"). El script es autocontenido: solo
necesita Python 3.11+ y matplotlib.

    python samples/generate_synthetic.py

Salida:
    assets/screenshots/01-tendencia-peso.png
    assets/screenshots/02-balance-calorico.png
    assets/screenshots/03-proteina-vs-objetivo.png
    assets/screenshots/04-carga-entrenamiento.png
    samples/informe-semanal-ejemplo.md

El informe semanal reproduce la regla del sistema real a escala de juguete: todas sus cifras las
calcula este codigo a partir de la serie; ningun texto del informe contiene una cifra escrita a
mano.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

SEED = 20301
DAYS = 28
PERSONA = "Persona demo P-01 (ficticia)"
ETIQUETA = "DATOS SINTÉTICOS · " + PERSONA + " · semilla " + str(SEED)

OBJETIVO_KCAL = 2200
OBJETIVO_PROTEINA_G = 130
OBJETIVO_ENTRENOS_SEMANA = 4
RANGO_GASTO = 0.15  # el gasto orientativo se dibuja con su rango

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "screenshots"

FONDO = "#0f1720"
PANEL = "#16212e"
TEXTO = "#e6edf3"
TENUE = "#8b9bb0"
AZUL = "#4aa3ff"
VERDE = "#3ddc97"
AMBAR = "#ffb454"
ROJO = "#ff6b6b"
GRIS = "#5b6b80"


@dataclass
class Dia:
    n: int  # 1..28
    estado: str  # LOGGED | PARTIAL | UNLOGGED
    kcal: int | None
    proteina_g: int | None
    gasto_orientativo: int
    peso_kg: float | None
    entreno: str | None
    entreno_min: int


def serie() -> list[Dia]:
    rng = random.Random(SEED)
    dias: list[Dia] = []
    peso = 71.8
    plan = {1: ("fuerza", 55), 3: ("carrera", 40), 5: ("fuerza", 60), 6: ("bici", 75)}
    for n in range(1, DAYS + 1):
        dow = (n - 1) % 7  # 0 = lunes
        entreno, minutos = plan.get(dow, (None, 0))
        if entreno and rng.random() < 0.18:  # algun entreno se salta
            entreno, minutos = None, 0
        if entreno:
            minutos += rng.randint(-8, 10)
        r = rng.random()
        estado = "LOGGED" if r < 0.75 else ("PARTIAL" if r < 0.92 else "UNLOGGED")
        gasto = 1950 + (minutos * 7 if entreno else 0) + rng.randint(-90, 140)
        kcal = proteina = None
        if estado == "LOGGED":
            kcal = OBJETIVO_KCAL + rng.randint(-330, 280)
            proteina = OBJETIVO_PROTEINA_G + rng.randint(-34, 22)
        elif estado == "PARTIAL":
            kcal = rng.randint(700, 1300)
            proteina = rng.randint(35, 70)
        peso += -0.035 + rng.uniform(-0.05, 0.05)
        pesado = rng.random() < 0.6
        medido = round(peso + rng.uniform(-0.45, 0.45), 1) if pesado else None
        dias.append(Dia(n, estado, kcal, proteina, gasto, medido, entreno, minutos))
    return dias


def media_movil(valores: list[float | None], ventana: int = 7, minimo: int = 3):
    """Media de los pesajes de la ventana; sin el minimo de pesajes NO se dibuja (no se inventa)."""
    out: list[float | None] = []
    for i in range(len(valores)):
        tramo = [v for v in valores[max(0, i - ventana + 1) : i + 1] if v is not None]
        out.append(round(mean(tramo), 2) if len(tramo) >= minimo else None)
    return out


def _lienzo(titulo: str, subtitulo: str):
    fig, ax = plt.subplots(figsize=(11, 5.6), dpi=140)
    fig.patch.set_facecolor(FONDO)
    ax.set_facecolor(PANEL)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color(GRIS)
    ax.tick_params(colors=TENUE, labelsize=10)
    ax.grid(axis="y", color=GRIS, alpha=0.25, linewidth=0.8)
    fig.text(0.06, 0.94, titulo, color=TEXTO, fontsize=16, fontweight="bold", ha="left")
    fig.text(0.06, 0.895, subtitulo, color=TENUE, fontsize=10.5, ha="left")
    fig.text(
        0.5, 0.025, ETIQUETA, color=AMBAR, fontsize=10.5, fontweight="bold", ha="center"
    )
    fig.subplots_adjust(left=0.07, right=0.97, top=0.84, bottom=0.17)
    return fig, ax


def _leyenda(ax, **kw):
    leg = ax.legend(frameon=False, fontsize=10, **kw)
    for t in leg.get_texts():
        t.set_color(TEXTO)


def _guardar(fig, nombre: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / nombre, facecolor=fig.get_facecolor())
    plt.close(fig)


def grafica_peso(dias: list[Dia]) -> None:
    fig, ax = _lienzo(
        "Tendencia de peso · 28 días",
        "Pesajes sueltos y media móvil de 7 días. La media solo se dibuja con 3 o más pesajes "
        "en la ventana.",
    )
    xs = [d.n for d in dias]
    pesos = [d.peso_kg for d in dias]
    ax.scatter(
        [x for x, p in zip(xs, pesos) if p is not None],
        [p for p in pesos if p is not None],
        color=TENUE, s=34, zorder=3, label="pesaje (kg)",
    )
    mm = media_movil(pesos)
    ax.plot(
        xs, [m if m is not None else float("nan") for m in mm],
        color=AZUL, linewidth=2.6, zorder=4, label="media móvil 7 días",
    )
    ax.set_xlabel("día de la ventana", color=TENUE)
    ax.set_ylabel("kg", color=TENUE)
    ax.set_xlim(0.5, DAYS + 0.5)
    _leyenda(ax, loc="upper right")
    _guardar(fig, "01-tendencia-peso.png")


def grafica_balance(dias: list[Dia]) -> None:
    fig, ax = _lienzo(
        "Ingesta frente a gasto orientativo · 28 días",
        "El balance solo existe en días registrados enteros. Un día a medias se dibuja tenue "
        "y no entra en ninguna media.",
    )
    for d in dias:
        if d.estado == "LOGGED":
            ax.bar(d.n, d.kcal, color=VERDE, width=0.7, zorder=3)
        elif d.estado == "PARTIAL":
            ax.bar(d.n, d.kcal, color=GRIS, width=0.7, zorder=3, hatch="//", edgecolor=PANEL)
        else:
            ax.text(d.n, 120, "sin\ndatos", color=TENUE, fontsize=7, ha="center")
    xs = [d.n for d in dias]
    gasto = [d.gasto_orientativo for d in dias]
    ax.plot(xs, gasto, color=AMBAR, linewidth=2.2, zorder=4)
    ax.fill_between(
        xs, [g * (1 - RANGO_GASTO) for g in gasto], [g * (1 + RANGO_GASTO) for g in gasto],
        color=AMBAR, alpha=0.13, zorder=2,
    )
    ax.axhline(OBJETIVO_KCAL, color=AZUL, linestyle="--", linewidth=1.6, zorder=4)
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    ax.legend(
        handles=[
            Patch(color=VERDE, label="ingesta · día registrado"),
            Patch(facecolor=GRIS, hatch="//", edgecolor=PANEL, label="ingesta · día a medias"),
            Line2D([], [], color=AMBAR, lw=2.2, label="gasto orientativo (±15 %)"),
            Line2D([], [], color=AZUL, lw=1.6, ls="--", label="objetivo de ingesta"),
        ],
        frameon=False, fontsize=9.5, loc="upper center", ncol=4, labelcolor=TEXTO,
        bbox_to_anchor=(0.5, 1.07),
    )
    ax.set_xlabel("día de la ventana", color=TENUE)
    ax.set_ylabel("kcal", color=TENUE)
    ax.set_xlim(0.3, DAYS + 0.7)
    ax.set_ylim(0, 3400)
    _guardar(fig, "02-balance-calorico.png")


def grafica_proteina(dias: list[Dia]) -> None:
    fig, ax = _lienzo(
        "Proteína frente a objetivo · 28 días",
        "Solo días registrados enteros. Verde: objetivo alcanzado. Los días a medias o sin "
        "datos quedan en blanco: no son un cero.",
    )
    for d in dias:
        if d.estado != "LOGGED":
            ax.text(d.n, 6, "·", color=TENUE, fontsize=16, ha="center")
            continue
        color = VERDE if d.proteina_g >= OBJETIVO_PROTEINA_G else ROJO
        ax.bar(d.n, d.proteina_g, color=color, width=0.7, zorder=3)
    ax.axhline(OBJETIVO_PROTEINA_G, color=AZUL, linestyle="--", linewidth=1.6, zorder=4,
               label=f"objetivo declarado: {OBJETIVO_PROTEINA_G} g")
    ax.set_xlabel("día de la ventana", color=TENUE)
    ax.set_ylabel("g de proteína", color=TENUE)
    ax.set_xlim(0.3, DAYS + 0.7)
    ax.set_ylim(0, 185)
    _leyenda(ax, loc="upper right")
    _guardar(fig, "03-proteina-vs-objetivo.png")


def grafica_carga(dias: list[Dia]) -> None:
    fig, ax = _lienzo(
        "Carga de entrenamiento · 4 semanas",
        "Minutos declarados por semana y tipo de sesión, frente al número de sesiones "
        "objetivo.",
    )
    tipos = {"fuerza": AZUL, "carrera": VERDE, "bici": AMBAR}
    semanas = [dias[i : i + 7] for i in range(0, DAYS, 7)]
    for i, semana in enumerate(semanas, 1):
        base = 0
        for tipo, color in tipos.items():
            minutos = sum(d.entreno_min for d in semana if d.entreno == tipo)
            ax.bar(i, minutos, bottom=base, color=color, width=0.55, zorder=3,
                   label=tipo if i == 1 else None)
            base += minutos
        sesiones = sum(1 for d in semana if d.entreno)
        ax.text(i, base + 6, f"{sesiones} de {OBJETIVO_ENTRENOS_SEMANA} sesiones",
                color=TEXTO, fontsize=10.5, ha="center")
    ax.set_xticks([1, 2, 3, 4], ["semana 1", "semana 2", "semana 3", "semana 4"])
    ax.set_ylabel("minutos", color=TENUE)
    ax.set_ylim(0, 300)
    _leyenda(ax, loc="upper right", ncol=3)
    _guardar(fig, "04-carga-entrenamiento.png")


def informe_semanal(dias: list[Dia]) -> str:
    """Informe de la ultima semana. Cada cifra la calcula el codigo; el texto solo las coloca."""
    semana = dias[-7:]
    enteros = [d for d in semana if d.estado == "LOGGED"]
    medias = [d for d in semana if d.estado == "PARTIAL"]
    vacios = [d for d in semana if d.estado == "UNLOGGED"]
    pesajes = [d.peso_kg for d in semana if d.peso_kg is not None]
    sesiones = [d for d in semana if d.entreno]
    lineas = [
        "# Informe semanal de ejemplo",
        "",
        f"> **{ETIQUETA}.** Generado por `samples/generate_synthetic.py`. No describe a ninguna "
        "persona real y no es consejo de salud.",
        "",
        "```",
        "Semana 4 de la ventana de ejemplo",
        f"Registro: {len(enteros)} de 7 días enteros · {len(medias)} a medias · "
        f"{len(vacios)} sin datos",
    ]
    if len(enteros) >= 4:
        kcal = round(mean(d.kcal for d in enteros))
        prot = round(mean(d.proteina_g for d in enteros))
        cumplidos = sum(1 for d in enteros if d.proteina_g >= OBJETIVO_PROTEINA_G)
        lineas += [
            f"Ingesta: {kcal} kcal de media en los días enteros (objetivo {OBJETIVO_KCAL} kcal)",
            f"Proteína: {prot} g de media · objetivo de {OBJETIVO_PROTEINA_G} g alcanzado "
            f"{cumplidos} de {len(enteros)} días enteros",
        ]
    else:
        lineas.append("Ingesta y proteína: sin media esta semana (menos de 4 días enteros)")
    if len(pesajes) >= 3:
        lineas.append(
            f"Peso: {round(mean(pesajes), 1)} kg de media con {len(pesajes)} pesajes"
        )
    else:
        lineas.append(f"Peso: {len(pesajes)} pesajes, no bastan para una media")
    minutos = sum(d.entreno_min for d in sesiones)
    lineas += [
        f"Entreno: {len(sesiones)} de {OBJETIVO_ENTRENOS_SEMANA} sesiones · {minutos} min",
        "Falta: " + (
            f"{len(medias) + len(vacios)} días sin registro entero"
            if medias or vacios else "nada"
        ),
        "```",
        "",
        "Cómo leerlo:",
        "",
        "- Una línea por bloque con dato. Lo que falta se dice junto, una vez.",
        "- Las medias solo usan días registrados enteros. Un día a medias no baja la media: "
        "queda fuera y se cuenta como hueco.",
        "- Si un bloque no tiene datos suficientes, el informe lo dice en lugar de dar una cifra.",
        "- El informe diario observa; el semanal es el único que compara con el objetivo.",
        "",
    ]
    return "\n".join(lineas)


def main() -> None:
    dias = serie()
    grafica_peso(dias)
    grafica_balance(dias)
    grafica_proteina(dias)
    grafica_carga(dias)
    destino = ROOT / "samples" / "informe-semanal-ejemplo.md"
    destino.write_text(informe_semanal(dias), encoding="utf-8", newline="\n")
    print("4 graficas en assets/screenshots/ y samples/informe-semanal-ejemplo.md")


if __name__ == "__main__":
    main()
