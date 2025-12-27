import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

# =========================================================
# CONFIGURAÇÕES
# =========================================================

ARQUIVO_EXCEL = "radar.xls"
ESCALA_MAX = 10

plt.style.use("ggplot")

# =========================================================
# DADOS — ESTADO ATUAL (LONGO PRAZO)
# =========================================================

COMPETENCIAS = {
    "Em": {"Conhecimento": 5, "Prática": 4, "Fluidez": 4, "Aplicação": 4},
    "D":  {"Conhecimento": 4, "Prática": 3, "Fluidez": 2, "Aplicação": 3},
    "X":  {"Conhecimento": 5, "Prática": 4, "Fluidez": 3, "Aplicação": 9},
    "M":  {"Conhecimento": 6, "Prática": 5, "Fluidez": 4, "Aplicação": 5},
    "Rc": {"Conhecimento": 7, "Prática": 6, "Fluidez": 6, "Aplicação": 5},
    "Cm": {"Conhecimento": 6, "Prática": 5, "Fluidez": 6, "Aplicação": 5},
    "De": {"Conhecimento": 4, "Prática": 3, "Fluidez": 3, "Aplicação": 3},
    "I":  {"Conhecimento": 5, "Prática": 4, "Fluidez": 3, "Aplicação": 4},
    "Es": {"Conhecimento": 6, "Prática": 6, "Fluidez": 5, "Aplicação": 6},
}

# =========================================================
# HISTÓRICO SEMANAL (SIMULAÇÃO)
# =========================================================

# estudo semanal (últimas 8 semanas)
ESTUDO_SEMANAL = [
    {"Semana": i + 1, "Área": "X", "Horas": np.random.uniform(4, 10)}
    for i in range(8)
]

# evolução semanal (resultado de provas / avaliações)
EVOLUCAO = [
    {"Semana": i + 1, "Área": "X", "Média": 5 + i * 0.4 + np.random.uniform(-0.2, 0.2)}
    for i in range(8)
]

# =========================================================
# UTILIDADES
# =========================================================

def media(valores):
    return np.mean(list(valores.values()))

def garantir_excel():
    if not os.path.exists(ARQUIVO_EXCEL):
        with pd.ExcelWriter(ARQUIVO_EXCEL, engine="openpyxl") as w:
            pd.DataFrame().to_excel(w, "radar", index=False)
            pd.DataFrame().to_excel(w, "estudo", index=False)
            pd.DataFrame().to_excel(w, "evolucao", index=False)

# =========================================================
# REGISTROS
# =========================================================

def registrar_competencias():
    radar = [{
        "Área": area,
        **valores,
        "Média": media(valores)
    } for area, valores in COMPETENCIAS.items()]

    with pd.ExcelWriter(
        ARQUIVO_EXCEL,
        engine="openpyxl",
        mode="a",
        if_sheet_exists="replace"
    ) as w:
        pd.DataFrame(radar).to_excel(w, "radar", index=False)
        pd.DataFrame(ESTUDO_SEMANAL).to_excel(w, "estudo", index=False)
        pd.DataFrame(EVOLUCAO).to_excel(w, "evolucao", index=False)

# =========================================================
# GRÁFICOS
# =========================================================

def plot_radar():
    df = pd.read_excel(ARQUIVO_EXCEL, "radar")

    labels = df["Área"].tolist()
    valores = df["Média"].tolist()
    valores += valores[:1]

    angulos = np.linspace(0, 2 * np.pi, len(labels) + 1)

    fig, ax = plt.subplots(subplot_kw=dict(polar=True), figsize=(7,7))
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_thetagrids(angulos[:-1] * 180 / np.pi, labels)
    ax.set_ylim(0, ESCALA_MAX)

    ax.plot(angulos, valores, linewidth=2)
    ax.fill(angulos, valores, alpha=0.25)

    ax.set_title("Radar de Competências — Visão de Longo Prazo", pad=25)
    plt.show()

def plot_estudo_semanal(area):
    df = pd.read_excel(ARQUIVO_EXCEL, "estudo")
    df = df[df["Área"] == area]

    plt.figure(figsize=(7,4))
    plt.bar(df["Semana"], df["Horas"])
    plt.title(f"Tempo de Estudo por Semana — {area}")
    plt.xlabel("Semana")
    plt.ylabel("Horas")
    plt.xticks(df["Semana"])
    plt.tight_layout()
    plt.show()

def plot_evolucao(area):
    df = pd.read_excel(ARQUIVO_EXCEL, "evolucao")
    df = df[df["Área"] == area]

    plt.figure(figsize=(7,4))
    plt.plot(df["Semana"], df["Média"], marker="o", label="Resultado")
    plt.plot(
        df["Semana"],
        df["Média"].rolling(2).mean(),
        linestyle="--",
        label="Tendência"
    )

    plt.ylim(0, ESCALA_MAX)
    plt.title(f"Evolução Semanal de Competência — {area}")
    plt.xlabel("Semana")
    plt.ylabel("Média")
    plt.xticks(df["Semana"])
    plt.legend()
    plt.tight_layout()
    plt.show()

# =========================================================
# MAIN
# =========================================================

def main():
    garantir_excel()
    registrar_competencias()

    plot_radar()
    plot_estudo_semanal("X")
    plot_evolucao("X")

if __name__ == "__main__":
    main()
