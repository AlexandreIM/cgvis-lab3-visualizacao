# %% [markdown]
# # Focos de queimada na América do Sul — Natal de 2025 (24 e 25/12, satélite NOAA-20)
# Fonte: INPE / Programa Queimadas (`focos_AmericaDoSul_NOAA-20_2025-12-24_2025-12-25.csv`).

# %%
import os, json, urllib.request
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

ARQ = "focos_AmericaDoSul_NOAA-20_2025-12-24_2025-12-25.csv"
if not os.path.exists(ARQ):  # no Colab: envie o CSV quando solicitado
    from google.colab import files
    files.upload()

df = pd.read_csv(ARQ, encoding="utf-8-sig", parse_dates=["DataHora"])
print(df.shape)
print((df[["DiaSemChuva", "Precipitacao", "RiscoFogo"]] == -999).sum().rename("valores -999"))

# %%
# -999 = sem dado
df = df[(df.RiscoFogo >= 0) & (df.DiaSemChuva >= 0)].copy()

# Classes oficiais de risco de fogo do INPE
CLASSES = ["Mínimo", "Baixo", "Médio", "Alto", "Crítico"]
df["classe"] = pd.cut(df.RiscoFogo, [-0.01, 0.15, 0.4, 0.7, 0.95, 1.0], labels=CLASSES)
df["risco_baixo"] = df.RiscoFogo < 0.4  # mínimo ou baixo

# Grupo: país, ou bioma para o Brasil
PAIS_PT = {"Colombia": "Colômbia", "Ecuador": "Equador", "Bolivia": "Bolívia"}
df["grupo"] = np.where(df.Pais == "Brasil", "Brasil · " + df.Bioma.fillna("?"),
                       df.Pais.replace(PAIS_PT))

print(f"{len(df)} focos válidos; ao norte do Equador: {100 * (df.Latitude > 0).mean():.0f}%")
br = df.Pais == "Brasil"
print(f"Focos com risco mínimo/baixo: Brasil {100 * df[br].risco_baixo.mean():.0f}%, "
      f"demais países {100 * df[~br].risco_baixo.mean():.0f}%")
faixa = pd.cut(df.Latitude, np.arange(-56, 17, 8))
print(df.groupby(faixa, observed=True)
        .agg(focos=("RiscoFogo", "size"), dias_sem_chuva=("DiaSemChuva", "median"),
             risco=("RiscoFogo", "median"))
        .iloc[::-1])
# Intensidade (FRP) não muda com o risco (só passagem diurna, ~13h30 local)
hora_local = (df.DataHora.dt.hour + df.DataHora.dt.minute / 60 + df.Longitude / 15) % 24
print(df[(hora_local >= 6) & (hora_local < 18)].groupby("classe", observed=True).FRP.median())

grupos = (pd.crosstab(df.grupo, df.classe, normalize="index") * 100)[CLASSES]
grupos["n"] = df.grupo.value_counts()
grupos = grupos[grupos.n >= 40]
grupos["pct_baixo"] = grupos["Mínimo"] + grupos["Baixo"]
grupos = grupos.sort_values("pct_baixo")
grupos.round(1)

# %%
def desenhar_geojson(ax, url, **kw):
    gj = json.load(urllib.request.urlopen(url))
    for f in gj["features"]:
        g = f["geometry"]
        if g is None:
            continue
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for p in polys:
            x, y = np.array(p[0]).T
            ax.fill(x, y, **kw)

URL_PAISES = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/"
              "master/geojson/ne_50m_admin_0_countries.geojson")

# Escala divergente: azul (risco baixo) -> cinza neutro (médio) -> vermelho (risco alto)
CORES = dict(zip(CLASSES, ["#1757ac", "#84b9f3", "#c2c2c2", "#f18a59", "#c0282b"]))
TINTA, TINTA2, GRADE = "#191919", "#666666", "#e7e7e7"

plt.rcParams.update({"font.size": 12, "axes.edgecolor": "#c2c2c2",
                     "axes.labelcolor": TINTA2, "xtick.color": TINTA2,
                     "ytick.color": TINTA2})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 9),
                               gridspec_kw={"width_ratios": [1, 1.2]})

# (a) Mapa: um ponto por foco, cor = classe de risco
ax1.set_facecolor("#e6eef6")
desenhar_geojson(ax1, URL_PAISES, facecolor="#f7f7f7", edgecolor="#9c9c9c", linewidth=0.6)
ax1.axhline(0, color=TINTA2, lw=1, ls="--", zorder=2)
ax1.text(-35, 0.6, "Equador (0°)", color=TINTA2, fontsize=10, ha="right")
pts = df.sample(frac=1, random_state=0)  # ordem aleatória: nenhuma classe esconde outra
ax1.scatter(pts.Longitude, pts.Latitude, s=14, c=pts.classe.map(CORES).astype(str),
            edgecolors="white", linewidths=0.3, zorder=3)
ax1.set_xlim(-82, -34); ax1.set_ylim(-56, 13); ax1.set_aspect("equal")
ax1.set_xticks([]); ax1.set_yticks([])
norte = 100 * (df.Latitude > 0).mean()
ax1.text(-35, 11.5, f"{norte:.0f}% dos focos\nao norte do Equador",
         ha="right", va="top", fontsize=11, color=TINTA)
ax1.set_title("(a) Onde houve fogo e com que risco meteorológico", loc="left", color=TINTA)

# (b) Barras 100% empilhadas por país / bioma brasileiro
y = np.arange(len(grupos))
esq = np.zeros(len(grupos))
for c in CLASSES:
    ax2.barh(y, grupos[c], left=esq, color=CORES[c], height=0.7,
             edgecolor="white", linewidth=1.5)
    esq += grupos[c].values
ax2.set_yticks(y, [f"{g}  ({n:,} focos)".replace(",", ".") for g, n in zip(grupos.index, grupos.n)])
ax2.tick_params(axis="y", length=0, labelcolor=TINTA)
ax2.invert_yaxis()
ax2.set_xlim(0, 100)
ax2.set_xlabel("% dos focos do grupo em cada classe de risco")
for s in ("top", "right", "left"):
    ax2.spines[s].set_visible(False)
for yi, p in zip(y, grupos.pct_baixo):
    ax2.text(1, yi, f"{p:.0f}%", va="center", ha="left", fontsize=10,
             color="white" if p >= 8 else TINTA)
ax2.set_title("(b) Fração dos focos com risco mínimo ou baixo (azul)", loc="left", color=TINTA)

fig.legend(handles=[Patch(color=CORES[c], label=c) for c in CLASSES],
           title="Classe de risco de fogo (INPE) no local e dia do foco", ncol=5,
           loc="lower center", bbox_to_anchor=(0.5, -0.02), frameon=False)

fig.suptitle("Natal de 2025: ao norte do Equador o fogo acompanha a estação seca;\n"
             "no Brasil, a maioria dos focos surge com risco meteorológico mínimo ou baixo",
             x=0.02, ha="left", fontsize=15, color=TINTA, weight="bold")
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig("vis-natal.svg", bbox_inches="tight")
fig.savefig("vis-natal.png", dpi=200, bbox_inches="tight")
plt.show()
