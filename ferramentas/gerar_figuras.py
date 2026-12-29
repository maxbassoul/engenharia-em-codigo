"""Gera as figuras das aulas deste repositório.

Uso, a partir da raiz do repositório:  python ferramentas/gerar_figuras.py
Precisa de numpy e matplotlib. Todos os dados são calculados aqui mesmo;
quando há ruído ou sorteio, a figura diz "dados simulados".
"""
from pathlib import Path
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

RAIZ = Path(__file__).resolve().parent.parent
AZUL, LARANJA, VERDE = "#257de0", "#f47230", "#0f9d76"
TINTA, CINZA, CLARO, FUNDO = "#1b2430", "#5d6877", "#dfe5ec", "#ffffff"
AZ_CL, LA_CL, VE_CL, CZ_CL = "#e6f0fc", "#fdeade", "#e0f4ee", "#f3f5f8"

plt.rcParams.update({
    "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": CLARO, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "axes.edgecolor": "#aab4c0", "axes.labelcolor": CINZA, "text.color": TINTA,
    "xtick.color": CINZA, "ytick.color": CINZA, "axes.titlesize": 12.5,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.titlepad": 12,
    "legend.frameon": False, "lines.linewidth": 2, "figure.facecolor": FUNDO,
})


def pasta(n):
    """Devolve a pasta de imagens do capítulo n."""
    alvo = next(RAIZ.glob(f"capitulo_{n:02d}*")) if n else RAIZ / "respostas"
    (alvo / "imagens").mkdir(parents=True, exist_ok=True)
    return alvo / "imagens" / "aula.png"


def salvar(fig, destino):
    fig.savefig(destino, dpi=150, bbox_inches="tight", pad_inches=0.2)
    plt.close(fig)


def quadro(ax, w, h):
    """Prepara um eixo sem escala, para desenhar esquemas."""
    ax.set_xlim(0, w); ax.set_ylim(0, h); ax.axis("off"); ax.set_aspect("equal")


def caixa(ax, x, y, w, h, texto, cor=AZ_CL, borda=AZUL, tam=11, peso="normal"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=cor, ec=borda, lw=1.4))
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", fontsize=tam, weight=peso)


def seta(ax, a, b, cor=CINZA, curva=0.0, estilo="-|>"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=estilo, mutation_scale=15, color=cor, lw=1.7,
                                 connectionstyle=f"arc3,rad={curva}", shrinkA=2, shrinkB=2))


def dois(w=11, h=4.1):
    return plt.subplots(1, 2, figsize=(w, h), layout="constrained")


def cap01():
    fig, ax = plt.subplots(figsize=(11, 4.4)); quadro(ax, 11, 4.4)
    itens = [("Situação real", "o que preciso\ndecidir?"), ("Modelo", "o que importa\ne o que descarto"),
             ("Matemática", "as relações\nem símbolos"), ("Código", "a conta feita\npela máquina"),
             ("Verificação", "acertei a conta?\né a conta certa?")]
    for i, (a, b) in enumerate(itens):
        x = 0.15 + i * 2.18
        cor, bd = (LA_CL, LARANJA) if i == 4 else (AZ_CL, AZUL)
        caixa(ax, x, 1.9, 1.85, 1.7, "", cor, bd)
        ax.text(x + .925, 3.17, a, ha="center", weight="bold", fontsize=11.5)
        ax.text(x + .925, 2.45, b, ha="center", va="center", fontsize=10, color=CINZA)
        if i < 4:
            seta(ax, (x + 1.85, 2.75), (x + 2.18, 2.75))
    seta(ax, (9.8, 1.85), (1.1, 1.85), LARANJA, -0.16)
    ax.text(5.5, .42, "quando o resultado não convence, volta-se ao começo", ha="center", color=CINZA, fontsize=11)
    ax.text(.15, 4.05, "O caminho de um problema de engenharia até o código", weight="bold", fontsize=13)
    salvar(fig, pasta(1))


def cap02():
    fig, (a, b) = dois()
    e = np.arange(-2, 3)
    for k in e:
        v = 2.0 ** k * (1 + np.arange(8) / 8)
        a.vlines(v, 0, 1, color=AZUL, lw=1.6)
    a.set(ylim=(0, 1.6), xlim=(0, 8), xlabel="valor", title="Os números que existem ficam mais espaçados")
    a.set_yticks([]); a.grid(False); a.spines["left"].set_visible(False)
    a.text(.1, 1.25, "vizinhos bem próximos", color=CINZA); a.text(5.0, 1.25, "vizinhos distantes", color=CINZA)
    l = np.linspace(1, 4, 100)
    b.plot(l, 100 / l**2, color=AZUL)
    for x in (1, 2, 4):
        b.plot(x, 100 / x**2, "o", color=LARANJA, ms=9, mec="white", mew=2)
        b.annotate(f"{100/x**2:.0f}%", (x, 100 / x**2), xytext=(8, 8), textcoords="offset points")
    b.set(ylim=(0, 115), xlim=(.9, 4.3), xlabel="comprimento da coluna (vezes o original)", ylabel="carga de flambagem (%)",
          title="Dobrar o comprimento divide a carga por 4")
    salvar(fig, pasta(2))


def cap03():
    fig, (a, b) = dois()
    x = np.linspace(0, 1.4, 200)
    a.plot(x, np.cos(x), color=AZUL, label="y = cos(x)"); a.plot(x, x, color=CINZA, lw=1.4, label="y = x")
    p, y0 = .3, 0
    for _ in range(9):
        q = math.cos(p); a.plot([p, p], [y0, q], color=LARANJA, lw=1.2); a.plot([p, q], [q, q], color=LARANJA, lw=1.2); p, y0 = q, q
    a.plot(.7391, .7391, "o", color=LARANJA, ms=9, mec="white", mew=2)
    a.annotate("0,7391", (.7391, .7391), xytext=(.98, .95), arrowprops=dict(arrowstyle="-", color=CINZA))
    a.set(xlim=(0, 1.4), ylim=(0, 1.2), xlabel="palpite", ylabel="resposta", title="Repetir até parar de mudar"); a.legend(loc="lower right")
    T, u, t, h = 8.0, 0, [], []
    est = []
    for i in range(3600 * 3):
        u = 1 if T >= 6 else 0 if T <= 3 else u
        T += (((22 - T) / 9000) - u * .0055); t.append(i / 3600); h.append(T); est.append(u)
    b.axhspan(3, 6, color=AZ_CL); b.plot(t, h, color=AZUL)
    b.text(2.98, 6.15, "liga em 6 °C", ha="right", color=CINZA); b.text(2.98, 2.3, "desliga em 3 °C", ha="right", color=CINZA)
    b.set(ylim=(1.5, 9), xlim=(0, 3), xlabel="tempo (h)", ylabel="temperatura (°C)", title="Geladeira com dois limites (simulação)")
    salvar(fig, pasta(3))


def cap04():
    fig, (a, b) = dois()
    v = [10, 11, 9, 10, 50]
    a.plot(range(1, 6), v, "o", color=AZUL, ms=10, mec="white", mew=2)
    a.axhline(18, color=LARANJA); a.axhline(10, color=VERDE)
    a.text(1, 20, "média = 18", ha="left"); a.text(5.3, 4.5, "mediana = 10", ha="right")
    a.set(ylim=(0, 56), xlim=(.6, 5.4), xlabel="medida", ylabel="valor", title="Um valor estranho arrasta a média"); a.set_xticks(range(1, 6))
    x = np.array([0, 4, 20]); b.plot([4, 20], [0, 10], color=AZUL)
    b.axvspan(0, 3.6, color=LA_CL); b.text(1.8, 5, "fio\nrompido\nou defeito", ha="center", va="center", fontsize=10)
    b.plot([13.6, 13.6, 0], [0, 6, 6], "--", color=CINZA, lw=1.2); b.plot(13.6, 6, "o", color=LARANJA, ms=9, mec="white", mew=2)
    b.annotate("13,6 mA = 6 bar", (13.6, 6), xytext=(10, -18), textcoords="offset points")
    b.set(xlim=(0, 21), ylim=(0, 11), xlabel="corrente (mA)", ylabel="pressão (bar)", title="O sinal de 4 a 20 mA"); b.set_xticks([0, 4, 8, 12, 16, 20])
    salvar(fig, pasta(4))


def cap05():
    fig, (a, b) = dois()
    t = np.linspace(0, .02, 2000); n = np.arange(0, 21) / 1000
    a.plot(t * 1000, np.cos(2 * np.pi * 900 * t), color=CLARO, lw=1.3, label="som real, 900 Hz")
    a.plot(t * 1000, np.cos(2 * np.pi * 100 * t), color=AZUL, label="som aparente, 100 Hz")
    a.plot(n * 1000, np.cos(2 * np.pi * 900 * n), "o", color=LARANJA, ms=7, mec="white", label="amostras, 1000 por segundo")
    a.set(ylim=(-1.2, 2.0), xlabel="tempo (ms)", title="Poucas amostras criam um som falso"); a.legend(loc="upper center", ncols=2, fontsize=9.5)
    for i, (y0, tit) in enumerate([(0, "eixo desde 0"), (49, "eixo desde 49")]):
        for j, v in enumerate([50, 52]):
            b.bar(i * 3 + j, (v - y0) / (52 - y0), width=.85, color=AZUL if j == 0 else LARANJA)
            b.text(i * 3 + j, (v - y0) / (52 - y0) + .03, f"{v}", ha="center")
        b.text(i * 3 + .5, -.1, tit, ha="center", va="top", color=CINZA)
    b.text(.5, 1.17, "parece 1,04 vez", ha="center"); b.text(3.5, 1.17, "parece 3 vezes", ha="center")
    b.set(ylim=(0, 1.3), title="Os mesmos números, 50 e 52"); b.set_xticks([]); b.set_yticks([]); b.spines["left"].set_visible(False)
    salvar(fig, pasta(5))


def cap06():
    fig, (a, b) = dois()
    x = np.linspace(0, 20, 200); a.plot(x, x * (20 - x), color=AZUL)
    a.plot([6, 14], [100, 100], color=LARANJA); a.plot(10, 100, "o", color=LARANJA, ms=9, mec="white", mew=2)
    a.text(10, 107, "inclinação zero: 10 m por 10 m", ha="center")
    a.set(ylim=(0, 120), xlim=(0, 20), xlabel="largura do cercado (m)", ylabel="área (m²)", title="Onde a derivada zera, está o topo")
    g = np.linspace(1, 45, 100); r = np.radians(g); b.plot(g, 100 * (r / np.sin(r) - 1), color=AZUL)
    for k in (10, 30):
        e = 100 * (math.radians(k) / math.sin(math.radians(k)) - 1); b.plot(k, e, "o", color=LARANJA, ms=9, mec="white", mew=2)
        b.annotate(f"{k}°: {e:.1f}%".replace(".", ","), (k, e), xytext=(-12, 10), textcoords="offset points", ha="right" if k == 30 else "center")
    b.set(ylim=(0, 12), xlim=(0, 46), xlabel="ângulo (graus)", ylabel="erro de trocar sen x por x (%)", title="Toda aproximação tem prazo de validade")
    salvar(fig, pasta(6))


def cap07():
    fig, (a, b) = dois()
    h = np.linspace(0, 20, 100)
    for g, c, n in [(9.81, AZUL, "Terra"), (3.71, LARANJA, "Marte"), (1.62, VERDE, "Lua")]:
        a.plot(h, np.sqrt(2 * g * h), color=c); a.text(20.3, math.sqrt(2 * g * 20), n, va="center")
        k = np.linspace(2, 20, 6); b.plot(k, np.sqrt(2 * g * k) / np.sqrt(g * k), {"Terra": "o", "Marte": "s", "Lua": "^"}[n], color=c, ms=13 if n == "Terra" else 9 if n == "Marte" else 5, mec="white", label=n)
    a.set(xlim=(0, 23), ylim=(0, 22), xlabel="altura da queda h (m)", ylabel="velocidade v (m/s)", title="Com unidades: três curvas")
    b.set(xlim=(0, 23), ylim=(0, 2.2), xlabel="altura da queda h (m)", ylabel="v / raiz de (g h)", title="Sem unidades: um número só"); b.legend(loc="lower right"); b.text(1, 1.5, "sempre 1,41, a raiz de 2")
    salvar(fig, pasta(7))


def cap08():
    fig, (a, b) = dois()
    n = np.arange(1, 501)
    for q, c in [(.1, VERDE), (.01, AZUL), (.001, LARANJA)]:
        a.plot(n, 100 * (1 - (1 - q) ** n), color=c)
    a.text(60, 93, "falha em 1 de 10"); a.text(170, 72, "1 de 100"); a.text(330, 21, "1 de 1000")
    a.set(ylim=(0, 105), xlim=(0, 500), xlabel="número de testes", ylabel="chance de ver a falha (%)", title="Testar pouco não encontra o que é raro")
    b.axis("off"); b.set_xlim(0, 10); b.set_ylim(0, 6); b.set_title("Camadas de confiança de um programa")
    for i, (t, d) in enumerate([("Contrato", "a função recusa entrada absurda"), ("Teste", "outro programa tenta desmentir"),
                                ("Histórico", "toda mudança tem autor e data"), ("Autenticação", "só obedece a quem pode mandar"),
                                ("Configuração", "senha e limite fora do código")]):
        y = 4.75 - i * 1.13; b.add_patch(Rectangle((0, y), .14, .85, color=AZUL)); b.text(.4, y + .42, t, weight="bold", va="center"); b.text(3.6, y + .42, d, va="center", color=CINZA)
    salvar(fig, pasta(8))


def cap09():
    fig, (a, b) = dois()
    x = np.linspace(0, 5, 100); f = lambda z: z * z - 10
    a.axhline(0, color=CINZA, lw=1); a.plot(x, f(x), color=AZUL)
    p = 5.0
    for i in range(2):
        q = p - f(p) / (2 * p); a.plot([p, q], [f(p), 0], color=LARANJA, lw=1.6); a.plot([q, q], [0, f(q)], ":", color=CINZA, lw=1.2); a.plot(p, f(p), "o", color=LARANJA, ms=8, mec="white"); p = q
    a.text(4.75, 14.5, "palpite 5", ha="right"); a.annotate("raiz de 10", (3.162, 0), xytext=(1.2, 5), arrowprops=dict(arrowstyle="-", color=CINZA))
    a.set(xlim=(0, 5.2), ylim=(-11, 17), xlabel="x", ylabel="x² − 10", title="Newton: escorregar pela tangente")
    ns = np.array([4, 8, 16, 32, 64]); E, R = [], []
    g = lambda y: -y
    for n in ns:
        h = 2 / n; y = z = 1.0
        for _ in range(n):
            y += h * g(y); k1 = g(z); k2 = g(z + h * k1 / 2); k3 = g(z + h * k2 / 2); k4 = g(z + h * k3); z += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        E.append(abs(y - math.exp(-2))); R.append(abs(z - math.exp(-2)))
    b.loglog(ns, E, "o-", color=AZUL, mec="white", ms=8); b.loglog(ns, R, "s-", color=LARANJA, mec="white", ms=8)
    b.text(17, E[2] * 1.7, "Euler: erro ÷ 2"); b.text(4.2, 2e-8, "Runge-Kutta: erro ÷ 16")
    b.set(xlabel="número de passos (dobrando)", ylabel="erro final", title="O que se ganha ao dobrar os passos", ylim=(1e-9, 1)); b.set_xticks(ns, ns); b.minorticks_off()
    salvar(fig, pasta(9))


def cap10():
    fig, (a, b) = dois()
    a.add_patch(Polygon([(0, 0), (50, 0), (20, 60), (0, 80)], fc=AZ_CL, ec="none"))
    x = np.linspace(0, 80, 10); a.plot(x, 100 - 2 * x, color=AZUL); a.plot(x, 80 - x, color=VERDE); a.plot(x, (5200 - 80 * x) / 60, "--", color=LARANJA, lw=1.6)
    for px, py in [(0, 0), (50, 0), (0, 80)]: a.plot(px, py, "o", color=CINZA, ms=8, mec="white", clip_on=False)
    a.plot(20, 60, "o", color=LARANJA, ms=11, mec="white", mew=2); a.annotate("melhor plano:\n20 mesas, 60 cadeiras", (20, 60), xytext=(33, 72), arrowprops=dict(arrowstyle="-", color=CINZA))
    a.text(12, 25, "planos\npossíveis", color=CINZA); a.text(4, 95, "limite da madeira", color=CINZA); a.text(66, 20, "limite\ndas horas", color=CINZA)
    a.set(xlim=(0, 82), ylim=(0, 100), xlabel="mesas", ylabel="cadeiras", title="O ótimo mora em um canto")
    for eta, c, n in [(.1, AZUL, "passo 0,1: devagar"), (.25, VERDE, "passo 0,25: bom ritmo"), (1.05, LARANJA, "passo 1,05: foge do vale")]:
        b.plot(range(9), [4 * abs(1 - 2 * eta) ** k for k in range(9)], "o-", color=c, ms=7, mec="white", label=n)
    b.set(ylim=(0, 13), xlabel="número de passos dados", ylabel="distância até o vale", title="Descer o gradiente: o tamanho do passo"); b.legend(loc="upper left")
    salvar(fig, pasta(10))


def cap11():
    rng = np.random.default_rng(3); fig, (a, b) = dois()
    for i in range(20):
        m = rng.normal(10, .16, 5); c = m.mean(); h = 2.776 * m.std(ddof=1) / math.sqrt(5); ok = abs(c - 10) <= h
        a.plot([c - h, c + h], [i + 1] * 2, color=AZUL if ok else LARANJA); a.plot(c, i + 1, "o", color=AZUL if ok else LARANJA, ms=6, mec="white")
    a.axvline(10, color=TINTA, lw=1.2); a.set(xlabel="valor medido", ylabel="repetição do experimento", title="20 intervalos de 95% (dados simulados)"); a.set_yticks([1, 5, 10, 15, 20]); a.grid(axis="y", visible=False)
    a.set_ylim(0, 23.5); a.text(.01, .95, "laranja: intervalo que não contém o valor real, 10", transform=a.transAxes, fontsize=9.5, color=CINZA)
    b.set_aspect("equal"); b.axis("off"); b.set_title("Tolerâncias 3 e 4: somar ou combinar?")
    b.add_patch(Polygon([(0, 0), (4, 0), (4, 3)], fc=AZ_CL, ec=AZUL, lw=2)); b.add_patch(Rectangle((3.7, 0), .3, .3, fc="none", ec=AZUL))
    b.text(2, -.4, "4", ha="center"); b.text(4.2, 1.4, "3"); b.text(1.55, 1.75, "5", weight="bold", fontsize=14)
    b.text(5.2, 2.2, "pior caso: 3 + 4 = 7", fontsize=11.5); b.text(5.2, 1.4, "independentes: 5", fontsize=11.5, weight="bold"); b.text(5.2, .8, "raiz de 3² + 4²", color=CINZA)
    b.set_xlim(-.3, 9.6); b.set_ylim(-.8, 3.6)
    salvar(fig, pasta(11))


def cap12():
    fig, (a, b) = dois()
    r = np.linspace(0, 2.5, 600)
    for z, c, n in [(.05, LARANJA, "pouco amortecimento (5%)"), (.2, AZUL, "médio (20%)"), (.6, VERDE, "muito (60%)")]:
        a.plot(r, 1 / np.sqrt((1 - r**2) ** 2 + (2 * z * r) ** 2), color=c, label=n)
    a.legend(); a.set(xlim=(0, 2.5), ylim=(0, 11), xlabel="ritmo do empurrão / ritmo natural", ylabel="quantas vezes o balanço aumenta", title="Ressonância")
    th = np.linspace(0, 1, 50); d = np.linspace(1, 5, 200); k = .5 * (2 + 1 / d**2 + 3 / d**4)
    b.plot(d, k, color=AZUL); b.axhline(1, color=CINZA, lw=1.2, ls="--"); b.plot(1, 3, "o", color=LARANJA, ms=10, mec="white", mew=2, clip_on=False)
    b.text(1.2, 2.95, "na borda do furo: 3 vezes"); b.text(4.98, 1.1, "tensão longe do furo", ha="right", color=CINZA)
    b.set(xlim=(1, 5), ylim=(0, 3.4), xlabel="distância do centro (em raios do furo)", ylabel="tensão / tensão longe do furo", title="A tensão se aperta perto do furo")
    salvar(fig, pasta(12))


def cap13():
    fig, (a, b) = dois()
    R = [.17, .15 / .7]; Ri = .05 / .035
    for i, (nome, ps) in enumerate([("só tijolo", R), ("tijolo e\nisolante", R + [Ri])]):
        x = 0
        for p, c in zip(ps, [CLARO, AZUL, LARANJA]):
            a.barh(i, p, left=x, height=.5, color=c, edgecolor="white", linewidth=2); x += p
        a.text(x + .03, i, f"{20*10/x:.0f} W", va="center", weight="bold")
    a.set_yticks([0, 1], ["só tijolo", "tijolo e\nisolante"]); a.set(xlim=(0, 2.25), ylim=(-.6, 1.9), xlabel="resistência térmica (m²·K/W)", title="Resistências se somam, o calor cai"); a.grid(axis="y", visible=False)
    for c, n in [(CLARO, "ar"), (AZUL, "tijolo, 15 cm"), (LARANJA, "isolante, 5 cm")]: a.bar(0, 0, color=c, label=n)
    a.legend(ncols=3, loc="upper left", fontsize=9.5)
    q = np.linspace(0, 12, 100); b.plot(q, 30 - .12 * q**2, color=AZUL)
    for k, c, n in [(.08, VERDE, "tubo grosso"), (.3, LARANJA, "tubo fino")]:
        b.plot(q, 12 + k * q**2, color=c); qo = math.sqrt(18 / (.12 + k)); b.plot(qo, 30 - .12 * qo**2, "o", color=TINTA, ms=9, mec="white", mew=2)
    b.text(.3, 31, "a bomba oferece", color=CINZA); b.text(.3, 9, "o tubo exige", color=CINZA); b.text(10.2, 23.5, "tubo grosso", ha="right"); b.text(7.7, 34, "tubo fino", ha="right")
    b.set(xlim=(0, 12), ylim=(0, 38), xlabel="vazão (L/s)", ylabel="altura (m)", title="O cruzamento decide a vazão")
    salvar(fig, pasta(13))


def cap14():
    fig, (a, b) = dois()
    t = np.linspace(0, 5, 200); a.plot(t, 100 * (1 - np.exp(-t)), color=AZUL)
    for k in (1, 2, 3, 5):
        v = 100 * (1 - math.exp(-k)); a.plot(k, v, "o", color=LARANJA, ms=9, mec="white", mew=2, clip_on=False); a.annotate(f"{v:.0f}%", (k, v), xytext=(0, -20), textcoords="offset points", ha="center")
    a.set(xlim=(0, 5.1), ylim=(0, 108), xlabel="tempo, em constantes de tempo", ylabel="carga do capacitor (%)", title="Todo capacitor enche do mesmo jeito")
    b.set_aspect("equal"); b.axis("off"); b.set_title("Triângulo de potências (10 kW)")
    b.add_patch(Polygon([(0, 0), (10, 0), (10, 7.5)], fc=LA_CL, ec=LARANJA, lw=2)); b.add_patch(Polygon([(0, 0), (10, 0), (10, 3.29)], fc=AZ_CL, ec=AZUL, lw=2))
    b.text(5, -.9, "10 kW que trabalham", ha="center"); b.text(3.7, 4.2, "12,5 kVA, sem capacitor", rotation=36.9, ha="center", va="center"); b.text(6.3, 1.3, "10,5 kVA, corrigido", rotation=18.2, ha="center", va="center", fontsize=10)
    b.text(10.3, 5.2, "o capacitor\ncobre 4,2 kvar", va="center"); b.text(10.3, 1.5, "sobram 3,3 kvar", va="center"); b.set_xlim(-.3, 14.5); b.set_ylim(-1.5, 8)
    salvar(fig, pasta(14))


def cap15():
    fig, (a, b) = dois(11, 4.3); quadro(a, 10, 7); a.set_title("A malha fechada")
    caixa(a, .1, 3.6, 2.0, 1.3, "alvo\n(o que quero)", CZ_CL, CINZA, 10); caixa(a, 3.1, 3.6, 2.6, 1.3, "controlador\n(decide)", tam=10); caixa(a, 7.0, 3.6, 2.8, 1.3, "processo\n(reage)", tam=10); caixa(a, 4.6, .8, 2.6, 1.2, "sensor\n(mede)", LA_CL, LARANJA, 10)
    seta(a, (2.1, 4.25), (3.1, 4.25)); seta(a, (5.7, 4.25), (7.0, 4.25)); a.plot([8.4, 8.4], [3.6, 1.4], color=CINZA, lw=1.7); seta(a, (8.4, 1.4), (7.2, 1.4)); a.plot([4.6, 2.6], [1.4, 1.4], color=CINZA, lw=1.7); a.plot([2.6, 2.6], [1.4, 4.0], color=CINZA, lw=1.7); seta(a, (2.6, 3.95), (3.1, 3.95)) ; a.text(5, 6, "erro = alvo − medida", ha="center", color=CINZA)
    dt = .02; t = np.arange(0, 12, dt)
    for kp, ki, c, n in [(2, 0, AZUL, "só proporcional: sobra erro"), (2, 1.4, VERDE, "proporcional + integral"), (2, 9, LARANJA, "integral exagerado: balança")]:
        y, I, x1, s = 0., 0., 0., []
        for _ in t:
            e = 1 - y; I += e * dt; u = kp * e + ki * I; x1 += dt * (u - x1) / .5; y += dt * (x1 - y) / 1.5; s.append(y)
        b.plot(t, s, color=c, label=n)
    b.axhline(1, color=CINZA, lw=1.2, ls="--"); b.legend(loc="upper right", fontsize=9.5); b.set(ylim=(-.5, 3.4), xlim=(0, 12), xlabel="tempo", ylabel="medida (alvo = 1)", title="Três ajustes, três comportamentos (simulação)")
    salvar(fig, pasta(15))


def cap16():
    fig, (a, b) = dois(11, 4.3); quadro(a, 10, 7); a.set_title("O ciclo de varredura do CLP")
    pts = [(3.6, 5.0, "1. ler entradas"), (6.7, 2.7, "2. decidir"), (3.6, .4, "3. escrever saídas"), (.2, 2.7, "4. comunicar")]
    for x, y, n in pts: caixa(a, x, y, 3.0, 1.2, n, tam=10.5)
    seta(a, (6.6, 5.4), (8.2, 3.95), AZUL, -.25); seta(a, (8.2, 2.65), (6.6, 1.1), AZUL, -.25); seta(a, (3.6, 1.1), (1.7, 2.65), AZUL, -.25); seta(a, (1.7, 3.95), (3.6, 5.4), AZUL, -.25)
    a.text(5.0, 3.3, "e de novo,\nsem parar", ha="center", va="center", color=CINZA)
    n = ["disponível", "no ritmo", "boas"]; v = [100, 90, 90 * .95, 90 * .95 * .99]
    nomes = ["tempo\nplanejado", "descontadas\nas paradas", "descontada\na lentidão", "só peças\nboas (OEE)"]
    b.bar(range(4), v, width=.62, color=[CLARO, AZUL, AZUL, LARANJA])
    for i, k in enumerate(v): b.text(i, k + 1.5, f"{k:.1f}%".replace(".", ","), ha="center")
    b.set_xticks(range(4), nomes); b.set(ylim=(0, 112), ylabel="do tempo planejado (%)", title="90% × 95% × 99% = 84,6%"); b.grid(axis="x", visible=False)
    salvar(fig, pasta(16))


def cap17():
    fig, (a, b) = dois()
    P = np.array([[0, 0], [0, 4], [4, 4], [4, 0]], float); t = np.linspace(0, 1, 100)[:, None]
    c = (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t**2 * P[2] + t**3 * P[3]
    a.plot(P[:, 0], P[:, 1], "o--", color=CINZA, lw=1.2, ms=8, mec="white"); a.plot(c[:, 0], c[:, 1], color=AZUL, lw=3); a.plot(2, 3, "o", color=LARANJA, ms=10, mec="white", mew=2)
    for i, (dx, dy) in enumerate([(-.4, 0), (-.4, .1), (.2, .1), (.2, 0)]): a.text(P[i, 0] + dx, P[i, 1] + dy, f"P{i}")
    a.text(2, 2.2, "meio da curva:\n(2, 3)", ha="center"); a.set(xlim=(-.8, 4.8), ylim=(-.4, 4.7), title="Bézier: quatro pontos comandam a curva"); a.set_aspect("equal")
    n = np.arange(4, 65); e = 100 * (1 - n / 2 * np.sin(2 * np.pi / n) / np.pi); b.plot(n, e, color=AZUL)
    for k in (6, 12, 24, 48):
        v = 100 * (1 - k / 2 * math.sin(2 * math.pi / k) / math.pi); b.plot(k, v, "o", color=LARANJA, ms=9, mec="white", mew=2); b.annotate(f"{k} lados: {v:.1f}%".replace(".", ","), (k, v), xytext=(8, 9), textcoords="offset points")
    b.set(xlim=(3, 66), ylim=(0, 38), xlabel="número de lados", ylabel="área que falta (%)", title="Trocar o círculo por um polígono")
    salvar(fig, pasta(17))


def cap18():
    fig, (a, b) = dois()
    for (t1, t2), c, n in [((30, 60), AZUL, "cotovelo para baixo"), ((90, -60), LARANJA, "cotovelo para cima")]:
        q1, q2 = np.radians([t1, t1 + t2]); x = [0, math.cos(q1), math.cos(q1) + math.cos(q2)]; y = [0, math.sin(q1), math.sin(q1) + math.sin(q2)]
        a.plot(x, y, "o-", color=c, lw=4, ms=10, mec="white", label=n)
    a.plot(.866, 1.5, "o", color=TINTA, ms=11, mec="white", mew=2); a.text(.95, 1.55, "a mesma mão:\n(0,87; 1,50)"); a.set(xlim=(-.5, 2), ylim=(-.2, 2.15), title="Duas posturas, um destino"); a.set_aspect("equal"); a.legend(loc="lower right", fontsize=9.5)
    linha = np.array([20, 21, 19, 20, 60, 180, 201, 199, 200, 201]); d = np.abs(np.convolve(linha, [1, 0, -1], "same")); d[[0, -1]] = 0
    b.plot(range(10), linha, "o-", color=AZUL, ms=8, mec="white", label="brilho do pixel"); b.bar(range(10), d, width=.5, color=LARANJA, alpha=.85, label="mudança entre vizinhos")
    b.legend(loc="upper left", fontsize=9.5); b.set(ylim=(0, 275), xlabel="posição na linha da foto", ylabel="tom de cinza", title="A beirada é onde o número salta"); b.set_xticks(range(10))
    salvar(fig, pasta(18))


def cap19():
    fig, (a, b) = dois()
    z = np.linspace(-6, 6, 200); a.plot(z, 100 / (1 + np.exp(-z)), color=AZUL)
    for k in (-2, 0, 2):
        v = 100 / (1 + math.exp(-k)); a.plot(k, v, "o", color=LARANJA, ms=9, mec="white", mew=2); a.annotate(f"{v:.0f}%", (k, v), xytext=(12, -8), textcoords="offset points")
    a.set(ylim=(0, 105), xlim=(-6, 6), xlabel="nota calculada pelo modelo", ylabel="chance de defeito (%)", title="A curva logística: de nota a chance")
    b.axis("off"); b.set_xlim(-1, 41); b.set_ylim(-6, 29); b.set_aspect("equal"); b.set_title("Em 1000 máquinas, o alarme falso domina")
    for i in range(1000):
        c = LARANJA if i < 10 else CLARO
        if 10 <= i < 60: c = AZUL
        b.add_patch(Rectangle((i % 40, 24 - i // 40), .8, .8, color=c))
    b.add_patch(Rectangle((0, -3.2), .9, .9, color=LARANJA)); b.text(1.5, -2.8, "10 com defeito", va="center", fontsize=9.5)
    b.add_patch(Rectangle((13, -3.2), .9, .9, color=AZUL)); b.text(14.5, -2.8, "50 sãs com alarme falso", va="center", fontsize=9.5)
    b.add_patch(Rectangle((32, -3.2), .9, .9, color=CLARO)); b.text(33.5, -2.8, "sãs", va="center", fontsize=9.5)
    salvar(fig, pasta(19))


def cap20():
    fig, (a, b) = dois()
    n = ["parafuso", "rolamento", "eixo"]
    for j, (T, c) in enumerate([(.5, AZUL), (1, VERDE), (2, LARANJA)]):
        e = np.exp(np.array([2, 1, 0]) / T); e = 100 * e / e.sum(); x = np.arange(3) + (j - 1) * .27; a.bar(x, e, width=.24, color=c, label=f"temperatura {str(T).replace('.', ',')}")
        for k, v in zip(x, e): a.text(k, v + 1.5, f"{v:.0f}", ha="center", fontsize=9.5)
    a.set_xticks(range(3), n); a.set(ylim=(0, 100), ylabel="chance (%)", title="Temperatura: ousadia do sorteio"); a.legend(); a.grid(axis="x", visible=False)
    k = np.arange(1, 51)
    for p, c in [(.99, VERDE), (.95, AZUL), (.9, LARANJA)]:
        b.plot(k, 100 * p**k, color=c)
    b.text(30, 80, "99% por passo"); b.text(27, 30, "95% por passo"); b.text(1.5, 8, "90% por passo")
    b.set(ylim=(0, 104), xlim=(1, 50), xlabel="passos em sequência", ylabel="chance de tudo dar certo (%)", title="Pequenos erros se multiplicam")
    salvar(fig, pasta(20))


def cap21():
    fig, (a, b) = dois(11, 4.3); quadro(a, 10, 7); a.set_title("O ciclo do gêmeo digital")
    caixa(a, .2, 2.7, 3.2, 1.8, "sistema real\n(a planta)", LA_CL, LARANJA); caixa(a, 6.5, 2.7, 3.2, 1.8, "gêmeo digital\n(o modelo vivo)")
    seta(a, (1.9, 4.6), (8.1, 4.6), LARANJA, -.35); seta(a, (8.1, 2.6), (1.9, 2.6), AZUL, -.35)
    a.text(5, 6.15, "medidas", ha="center"); a.text(5, .75, "previsões, avisos e decisões", ha="center")
    x = np.linspace(92, 112, 500); g = lambda m, s: np.exp(-.5 * ((x - m) / s) ** 2) / s / math.sqrt(2 * math.pi)
    for m, s, c, n, h in [(100, 2, AZUL, "modelo: 100 ± 2", (92.3, .20)), (105, 1, LARANJA, "sensor: 105 ± 1", (106.6, .30)), (104, .894, VERDE, "fusão: 104 ± 0,9", (97.0, .43))]:
        b.plot(x, g(m, s), color=c); b.fill_between(x, g(m, s), color=c, alpha=.12); b.text(*h, n)
    b.set(ylim=(0, .5), xlim=(92, 112), xlabel="nível estimado (cm)", title="Duas opiniões viram uma melhor"); b.set_yticks([])
    salvar(fig, pasta(21))


def respostas():
    fig, (a, b) = dois()
    t = np.linspace(0, 1, 100); a.plot(100 * t, 100 * (1 - t) ** 2, color=AZUL); a.plot([0, 50], [100, 0], "--", color=LARANJA)
    a.text(52, 27, "real: o jato enfraquece"); a.text(3, 12, "ritmo inicial\nconstante")
    a.set(xlim=(0, 100), ylim=(0, 105), xlabel="tempo (% do total)", ylabel="nível da água (%)", title="Por que o tanque demora o dobro")
    l = np.linspace(0, 4.4, 100); b.plot(l, 2 * np.pi * np.sqrt(l / 9.81), color=AZUL)
    for k in (1, 4):
        v = 2 * math.pi * math.sqrt(k / 9.81); b.plot(k, v, "o", color=LARANJA, ms=9, mec="white", mew=2); b.annotate(f"{k} m: {v:.1f} s".replace(".", ","), (k, v), xytext=(4, -20), textcoords="offset points")
    b.set(xlim=(0, 5), ylim=(0, 5), xlabel="comprimento do fio (m)", ylabel="tempo de ida e volta (s)", title="Fio 4 vezes maior, balanço 2 vezes mais lento")
    salvar(fig, pasta(0))


def capa():
    fig = plt.figure(figsize=(14, 5)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 14); ax.set_ylim(0, 5); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 14, 5, color=TINTA))
    for x in np.arange(0, 14.1, .5): ax.axvline(x, color="#263242", lw=.7)
    for y in np.arange(0, 5.1, .5): ax.axhline(y, color="#263242", lw=.7)
    n = [(7.9, .9), (9.6, .9), (11.3, .9), (13.0, .9), (8.75, 2.35), (10.45, 2.35), (12.15, 2.35)]
    for i, j in [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (0, 4), (4, 1), (1, 5), (5, 2), (2, 6), (6, 3)]:
        ax.plot(*zip(n[i], n[j]), color=AZUL, lw=5, solid_capstyle="round")
    for p in n: ax.add_patch(Circle(p, .13, fc=TINTA, ec="white", lw=2.5, zorder=5))
    x = np.linspace(7.9, 13, 400); ax.plot(x, 3.6 + .55 * np.exp(-(x - 7.9) / 2) * np.cos(6 * (x - 7.9)), color=LARANJA, lw=3)
    ax.text(.7, 3.15, "Engenharia\nem Código", color="white", fontsize=43, weight="bold", va="center", linespacing=1.05)
    ax.text(.73, 1.45, "21 capítulos, do primeiro cálculo ao gêmeo digital", color="#c9d3df", fontsize=16)
    ax.text(.73, .85, "Prof. Dr. Diego Marques de Carvalho", color=LARANJA, fontsize=15, weight="bold")
    d = RAIZ / "imagens"; d.mkdir(exist_ok=True); fig.savefig(d / "capa.png", dpi=110); plt.close(fig)


def mapa():
    fig, ax = plt.subplots(figsize=(13, 6.6)); quadro(ax, 13, 6.6)
    grupos = [("Linguagem", "pensar com o computador", ["1 O mapa", "2 Números", "3 Lógica", "4 Dados", "5 Vetores e gráficos"], AZ_CL, AZUL),
              ("Rigor", "saber se está certo", ["6 Símbolos", "7 Dimensões", "8 Confiança"], VE_CL, VERDE),
              ("Método", "resolver o que não tem fórmula", ["9 Numérico", "10 Otimização", "11 Incerteza"], LA_CL, LARANJA),
              ("Fenômenos", "aplicar às áreas", ["12 Estruturas", "13 Calor e água", "14 Eletricidade", "15 Controle"], AZ_CL, AZUL),
              ("Sistemas", "integrar tudo", ["16 Fábrica", "17 Forma", "18 Visão e robôs", "19 Aprender", "20 Linguagem", "21 Gêmeo digital"], VE_CL, VERDE)]
    for i, (g, s, c, cor, bd) in enumerate(grupos):
        x = .1 + i * 2.6
        ax.text(x + 1.15, 6.2, g, ha="center", weight="bold", fontsize=14); ax.text(x + 1.15, 5.83, s, ha="center", color=CINZA, fontsize=9.3)
        for j, t in enumerate(c): caixa(ax, x, 4.85 - j * .92, 2.3, .72, t, cor, bd, 11)
        if i < 4: seta(ax, (x + 2.05, 6.28), (x + 2.85, 6.28))
    d = RAIZ / "imagens"; salvar(fig, d / "mapa-da-jornada.png")


def ciclo():
    fig, ax = plt.subplots(figsize=(12, 3.9)); quadro(ax, 12, 3.9)
    for i, (t, s) in enumerate([("1. Perguntar", "leia a pergunta e\narrisque um palpite"), ("2. Entender", "leia a aula, com\nlápis e papel"), ("3. Prever", "antes de rodar, diga\no que vai aparecer"), ("4. Executar", "rode o notebook\ne compare"), ("5. Mexer", "mude um número\ne explique")]):
        x = .1 + i * 2.4; cor, bd = (LA_CL, LARANJA) if i in (2, 4) else (AZ_CL, AZUL)
        caixa(ax, x, 1.5, 2.05, 1.7, "", cor, bd); ax.text(x + 1.02, 2.8, t, ha="center", weight="bold", fontsize=12); ax.text(x + 1.02, 2.1, s, ha="center", va="center", fontsize=9.6, color=CINZA)
        if i < 4: seta(ax, (x + 2.05, 2.35), (x + 2.4, 2.35))
    seta(ax, (10.7, 1.45), (1.1, 1.45), LARANJA, -.1); ax.text(5.9, .15, "o que surpreendeu vira a próxima pergunta", ha="center", color=CINZA)
    ax.text(.1, 3.55, "Como estudar cada capítulo", weight="bold", fontsize=13.5)
    salvar(fig, RAIZ / "imagens" / "ciclo-de-estudo.png")


if __name__ == "__main__":
    capa(); mapa(); ciclo(); respostas()
    for numero in range(1, 22):
        globals()[f"cap{numero:02d}"]()
    print("Figuras geradas.")
