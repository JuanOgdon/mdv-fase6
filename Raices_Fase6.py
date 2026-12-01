# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo>=0.23.3",
#     "wigglystuff==0.6.2",
#     "anywidget",
#     "numpy",
#     "scipy",
# ]
# ///

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Fase 6: raíces, modos y respuestas")


@app.cell
def _():
    import math

    import marimo as mo
    import numpy as np
    from wigglystuff import ObservablePlot as PlotWidget
    from wigglystuff import TangleLatex as _TangleLatexBase
    import pathlib as _pl
    import traitlets as _tlx
    import wigglystuff as _ws

    # TangleLatex con un cartel instantáneo al pasar el mouse: `tips` = {nombre del parámetro, o clave de un
    # \htmlData{tip=clave}{...} en la fórmula: texto HTML}. Envuelve el render original de wigglystuff.
    _src = (_pl.Path(_ws.__file__).parent / "static" / "latex-tangle.js").read_text(encoding="utf8")
    assert _src.count("export default { render };") == 1

    class TangleLatex(_TangleLatexBase):
        _esm = _src.replace("export default { render };", r'''
const __tlRender = render;
function renderConCarteles({ model, el }) {
  const fin = __tlRender({ model, el });
  const est = document.createElement("style");
  est.textContent = "[data-tip]{cursor:help}";
  const raiz = el.getRootNode(); (raiz.head || raiz).appendChild(est);
  const tip = document.createElement("div");
  tip.style.cssText = "position:fixed;z-index:10000;max-width:360px;padding:7px 10px;border-radius:6px;background:#262a31;color:#f4f4f4;font:12.5px/1.45 system-ui,sans-serif;pointer-events:none;display:none;box-shadow:0 3px 10px rgba(0,0,0,0.25)";
  document.body.appendChild(tip);
  const mover = (ev) => {
    if (el.querySelector(".is-dragging")) { tip.style.display = "none"; return; }
    let k = null;
    for (const n of ev.composedPath()) {
      if (n === el) break;
      if (n.dataset) { if (n.dataset.tangleParam) { k = n.dataset.tangleParam; break; } if (n.dataset.tip) { k = n.dataset.tip; break; } }
    }
    const t = k ? (model.get("tips") || {})[k] : null;
    if (!t) { tip.style.display = "none"; return; }
    tip.innerHTML = t; tip.style.display = "block";
    const w = tip.offsetWidth, h = tip.offsetHeight;
    let x = ev.clientX + 14, y = ev.clientY + 18;
    if (x + w > window.innerWidth - 8) x = ev.clientX - w - 14;
    if (y + h > window.innerHeight - 8) y = ev.clientY - h - 12;
    tip.style.left = x + "px"; tip.style.top = y + "px";
  };
  const salir = () => { tip.style.display = "none"; };
  el.addEventListener("mousemove", mover);
  el.addEventListener("mouseleave", salir);
  el.addEventListener("pointerdown", salir);
  return () => { tip.remove(); est.remove(); el.removeEventListener("mousemove", mover); if (typeof fin === "function") fin(); };
}
export default { render: renderConCarteles };
''')
        tips = _tlx.Dict({}).tag(sync=True)

    def ObservablePlot(code, variables=None, width=500, height=300, **kw):
        """Como el de wigglystuff, pero dibuja al tamaño pedido (si no, Plot usa 640x400 y el navegador
        lo achica, con letras ilegibles) y con letra y márgenes más grandes."""
        code = code.replace("Plot.plot({", "Plot.plot({ width, height, marginLeft: 58, marginBottom: 44, marginTop: 28, "
                                           "style: { fontSize: '12.5px', color: '#222' }, ", 1)
        code = code.replace("legend: true", "legend: true, style: { fontSize: '12.5px' }, swatchSize: 13")
        code = code.replace("legend: LEG", "legend: LEG, style: { fontSize: '12.5px' }")
        return PlotWidget(code, variables=variables, width=width, height=height, **kw)

    return ObservablePlot, TangleLatex, math, mo, np


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Fase 6: raíces, modos y respuestas

    Todo sale del **mismo modelo del informe** (avión G04, crucero a 7620 m, ráfaga de 20 m/s).
    Los números de colores se **arrastran** con el mouse (izquierda/derecha); con un clic se escribe un valor exacto.
    En los gráficos, la **línea punteada gris** es siempre el avión del informe, para comparar.

    1. **Una sola raíz**: qué forma de respuesta da cada lugar del plano complejo.
    2. **El avión**: movés el CG, la velocidad, la inercia, los amortiguamientos y el elevador, y ves raíces, modos y respuestas.
    3. **Curva de raíces en función del Xcg**: de dónde sale la nueva limitación.
    4. **Las aproximaciones**: qué derivativa mueve cada modo.
    5. **Cómo se relaciona todo**: de qué fase sale cada dato, rigidez/amortiguamiento/inercia, la estática como límite de la dinámica, los coeficientes de charnela y el balance, y una matriz de sensibilidad.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Una sola raíz: $\lambda = \sigma \pm i\,\xi$

    Cada par de raíces da una armónica $x(t) = e^{\sigma t/\tau}\cos(\xi t/\tau)$.
    **σ decide si crece o decae; ξ decide si oscila y qué tan rápido.** Probá poner ξ = 0, σ = 0 y σ > 0.
    """)
    return


@app.cell(hide_code=True)
def _(TangleLatex, mo):
    una_raiz = mo.ui.anywidget(
        TangleLatex(
            latex=(
                r"\htmlData{tip=lam}{\lambda} = \note{sig}{\tangle{sigma}} \pm i\,\note{xi}{\tangle{xi}}"
                r"\qquad \htmlData{tip=tau}{\tau} = \tangle{tau}\ \text{s}"
            ),
            parameters={
                "sigma": {"value": -0.3, "min_value": -3, "max_value": 1, "step": 0.02, "digits": 2,
                          "color": {"light": "#c0392b", "dark": "#ff8a7a"}},
                "xi": {"value": 2.0, "min_value": 0, "max_value": 10, "step": 0.05, "digits": 2,
                       "color": {"light": "#246bce", "dark": "#75a7ff"}},
                "tau": {"value": 4.4, "min_value": 0.5, "max_value": 10, "step": 0.1, "digits": 1,
                        "color": {"light": "#147a68", "dark": "#5ed5bd"}},
            },
            notes={
                "sig": "**parte real σ**: negativa decae, positiva crece, cero mantiene la amplitud",
                "xi": "**parte imaginaria ξ**: frecuencia; con ξ = 0 no oscila",
            },
            tips={
                "lam": "<b>λ = σ ± iξ</b>: una raíz de la ecuación característica, en t/τ. La respuesta es x(t) = x₀·e<sup>σt/τ</sup>·cos(ξt/τ).",
                "sigma": "<b>σ, parte real</b> (en t/τ): negativa, la respuesta decae; positiva, crece; cero, amplitud constante. Mitad de amplitud: t½ = 0,693·τ/|σ|.",
                "xi": "<b>ξ, parte imaginaria</b> (en t/τ): la frecuencia de la oscilación. Período T = 2πτ/ξ. Con ξ = 0 no oscila.",
                "tau": "<b>τ = m/(ρ·S·V)</b>: el tiempo aerodinámico, la escala que pasa t/τ a segundos. En el avión del informe, 4,40 s.",
            },
            theme="light",
        )
    )
    return (una_raiz,)


@app.cell(hide_code=True)
def _(ObservablePlot, math, mo, una_raiz):
    _s, _x, _tau = (una_raiz.values[k] for k in ("sigma", "xi", "tau"))
    _t_max = 30.0
    _pts = []
    for _i in range(601):
        _t = _t_max * _i / 600
        _env = math.exp(min(_s * _t / _tau, 50))
        _pts.append({"t": _t, "x": _env * math.cos(_x * _t / _tau), "env": _env, "menv": -_env})

    if _x < 1e-9:
        _tipo = "real negativa: **convergencia** sin oscilar" if _s < 0 else (
            "real positiva: **divergencia** sin oscilar (inestable)" if _s > 0 else "nula: **indiferente** (se queda donde quedó)")
    else:
        _tipo = "compleja con σ < 0: **oscilación amortiguada** (estable)" if _s < -1e-9 else (
            "compleja con σ > 0: **oscilación que crece** (inestable)" if _s > 1e-9 else "imaginaria pura: **oscilación neutra**")
    _lineas = [f"**Tipo:** {_tipo}"]
    if _x > 1e-9:
        _lineas.append(f"Período T = 2πτ/ξ = **{2 * math.pi * _tau / _x:.2f} s**")
    if _s < -1e-9:
        _lineas.append(f"Tiempo a mitad de amplitud t½ = −0,693·τ/σ = **{-0.693 * _tau / _s:.2f} s**")
    elif _s > 1e-9:
        _lineas.append(f"Tiempo en **duplicar** la amplitud = 0,693·τ/σ = **{0.693 * _tau / _s:.2f} s**")
    if _x > 1e-9 or abs(_s) > 1e-9:
        _lineas.append(f"Amortiguamiento ζ = −σ/√(σ²+ξ²) = **{-_s / math.hypot(_s, _x):.3f}**")

    _resp = ObservablePlot(
        """
        Plot.plot({
          y: { grid: true, domain: [-3, 3], label: "x(t) / x0" },
          x: { label: "t [s]" },
          marks: [
            Plot.ruleY([0]),
            Plot.line(pts, { x: "t", y: "env", stroke: "#c0392b", strokeDasharray: "4,4", clip: true }),
            Plot.line(pts, { x: "t", y: "menv", stroke: "#c0392b", strokeDasharray: "4,4", clip: true }),
            Plot.line(pts, { x: "t", y: "x", stroke: "#246bce", strokeWidth: 2, clip: true }),
          ],
        })
        """,
        variables={"pts": _pts},
        width=470,
        height=280,
    )
    _plano = ObservablePlot(
        """
        Plot.plot({
          x: { domain: [-3, 1], grid: true, label: "σ (parte real)" },
          y: { domain: [-10, 10], grid: true, label: "ξ (parte imaginaria)" },
          marks: [
            Plot.rect([{x1: 0, x2: 1, y1: -10, y2: 10}], { x1: "x1", x2: "x2", y1: "y1", y2: "y2", rx: 4, fill: "#c0392b", fillOpacity: 0.12 }),
            Plot.text([{x: 0.5, y: 8.5}], { x: "x", y: "y", text: () => "inestable" , fill: "#c0392b"}),
            Plot.text([{x: -1.5, y: 8.5}], { x: "x", y: "y", text: () => "estable" , fill: "#147a68"}),
            Plot.ruleX([0]), Plot.ruleY([0]),
            Plot.dot(r, { x: "s", y: "x", r: 7, fill: "#246bce", symbol: "times", strokeWidth: 3, stroke: "#246bce" }),
          ],
        })
        """,
        variables={"r": [{"s": _s, "x": _x}, {"s": _s, "x": -_x}]},
        width=300,
        height=280,
    )
    mo.vstack([una_raiz, mo.hstack([_plano, _resp], gap=1), mo.md("  \n".join(_lineas))], gap=0.6)
    return


@app.cell(hide_code=True)
def _(np):
    # ---------------------------------------------------------------------
    # Modelo del informe G04 (mismas ecuaciones y derivativas)
    # Estados (tiempo t/tau): u, alfa, theta, q = theta', de, r = de'
    # ---------------------------------------------------------------------
    BASE = dict(
        m=18037.5, rho=0.548761, S=58.38, c=2.31, V=128.0, g=9.81, CD0=0.027, K=0.04019,
        aw=4.1482, at=4.0181, St=10.0, eta=1.0, deda=0.0933, N0=71.42, Lt0=10.975 + 0.405 * 2.31,
        kyy=3.6356, taue=0.6657, Chat=-0.016656, Chd=-0.277189, me=36.0, Se=3.2072, ce=0.4495,
        Xe=0.10, muke2=12.0, ct=1.4015, A=0.8845, B=0.3057, C=1.2774, D=0.0854,
        xcg=40.5, kq=1.0, ka=1.0, wg=20.0,
    )

    def derivativas(p):
        x = p["xcg"] / 100
        mu = p["m"] / (p["rho"] * p["S"] * p["c"])
        tau = p["m"] / (p["rho"] * p["S"] * p["V"])
        CL = 2 * p["m"] * p["g"] / (p["rho"] * p["V"] ** 2 * p["S"])
        CD = p["CD0"] + p["K"] * CL**2
        CDa = 2 * p["K"] * CL * p["aw"]
        h = 2 * (p["kyy"] / p["c"]) ** 2 / mu
        lt = p["Lt0"] - x * p["c"]
        VH = p["St"] * lt / (p["S"] * p["c"])
        Cma = -(p["N0"] / 100 - x) * p["aw"]
        Cmad = -p["at"] * VH * p["eta"] / mu * (lt / p["c"]) * p["deda"] * p["ka"]
        Cmqd = -1.1 * p["at"] * VH * p["eta"] * (lt / p["c"]) / mu * p["kq"]
        Cmde = -p["at"] * VH * p["eta"] * p["taue"]
        Cmdd = -1 / (2 * mu) * (p["A"] + p["at"] * p["B"]) * VH * p["ct"] / p["c"]
        Cha = p["Chat"] * (1 - p["deda"])
        Chqd = p["Chat"] * lt / (mu * p["c"])
        Chdd = -1 / (2 * mu) * (p["C"] + p["D"] * p["at"]) * p["ct"] / p["c"]
        mue = p["me"] / (p["rho"] * p["Se"] * p["ce"])
        h1 = 2 * mue * p["Xe"] / (mu * p["c"])
        h2 = 2 * p["muke2"] / (mu**2 * p["c"] ** 2)
        l1 = 2 * mue * p["Xe"] * lt / (mu**2 * p["c"] ** 2)
        return dict(mu=mu, tau=tau, CL=CL, CD=CD, CDa=CDa, h=h, lt=lt, VH=VH, Cma=Cma, Cmad=Cmad,
                    Cmqd=Cmqd, Cmde=Cmde, Cmdd=Cmdd, Cha=Cha, Chd=p["Chd"], Chqd=Chqd,
                    Chdd=Chdd, mue=mue, h1=h1, h2=h2, l1=l1, CLa=p["aw"])

    INDICES = {"fijos": [0, 1, 2, 3], "libres": [0, 1, 2, 3, 4, 5], "libresVcte": [1, 2, 3, 4, 5]}

    def matriz_d(d, modo):
        """Arma E·x' = A·x desde las derivativas y devuelve M = E⁻¹A con los estados del caso."""
        E = np.eye(6)
        A = np.zeros((6, 6))
        A[0, [0, 1, 2]] = [-d["CD"], -0.5 * (d["CDa"] - d["CL"]), -d["CL"] / 2]   # X
        A[1, [0, 1, 3]] = [-d["CL"], -d["CLa"] / 2, 1.0]                            # Z
        A[2, 3] = 1.0
        E[3, [1, 3]] = [-d["Cmad"], d["h"]]                                          # M
        A[3, [1, 3, 4, 5]] = [d["Cma"], d["Cmqd"], d["Cmde"], d["Cmdd"]]
        A[4, 5] = 1.0
        E[5, [1, 3, 5]] = [d["h1"], d["h2"] + d["l1"], d["h2"]]                       # charnela
        A[5, [1, 3, 4, 5]] = [d["Cha"], d["Chqd"] + d["h1"], d["Chd"], d["Chdd"]]
        idx = INDICES[modo]
        M = np.linalg.solve(E[np.ix_(idx, idx)], A[np.ix_(idx, idx)])
        return M, idx

    def sistema(p, modo):
        d = derivativas(p)
        M, idx = matriz_d(d, modo)
        return M, idx, d

    NOMBRES = {
        "fijos": ["Fugoide", "Corto período"],
        "libresVcte": ["Raíz nula", "Segundo modo", "Tercer modo"],
        "libres": ["Fugoide", "Segundo modo", "Tercer modo"],
    }
    COLORES = {"Fugoide": "#e67e22", "Corto período": "#246bce", "Segundo modo": "#246bce",
               "Tercer modo": "#8e44ad", "Raíz nula": "#7f8c8d", "Real": "#c0392b"}

    def modos(ev, modo):
        """Agrupa raíces en modos ordenando por |λ| (fugoide cerca del origen)."""
        grupos = []
        for lam in ev:
            if lam.imag > 1e-7:
                grupos.append(("par", lam))
            elif abs(lam.imag) <= 1e-7:
                grupos.append(("real", complex(lam.real, 0.0)))
        grupos.sort(key=lambda g: abs(g[1]))
        corto = "Corto período" if modo == "fijos" else "Segundo modo"
        out = []
        for tipo, lam in grupos:
            if tipo == "par":
                # en t/tau: fugoide |λ| ~ 0,1-1; corto período ~ 2-15; tercer modo ~ 50
                n = "Fugoide" if abs(lam) < 1.5 else ("Tercer modo" if abs(lam) > 25 else corto)
            else:
                n = "Raíz nula" if abs(lam) < 1e-9 else "Real"
            out.append((n, lam))
        return out

    def caracteristicas(nombre, lam, tau):
        s, x = lam.real, abs(lam.imag)
        T = 2 * np.pi * tau / x if x > 1e-9 else float("inf")
        t12 = -0.693 * tau / s if s < -1e-12 else float("inf")
        zeta = -s / abs(lam) if abs(lam) > 1e-12 else 0.0
        if nombre == "Fugoide":
            ok_s, ok_T = s <= -0.01, 1.5 < T < 25
        elif nombre in ("Corto período", "Segundo modo", "Tercer modo"):
            ok_s, ok_T = s <= -0.5, (1.5 < T < 5) or T < 0.3
        else:
            ok_s, ok_T = s < 0, True
        return dict(sigma=s, xi=x, T=T, t12=t12, zeta=zeta, ok_s=ok_s, ok_T=ok_T)

    def respuesta(p, modo, t):
        M, idx, d = sistema(p, modo)
        x0 = np.zeros(6)
        x0[1] = np.arctan(p["wg"] / p["V"])          # ráfaga: salto de alfa
        w, vec = np.linalg.eig(M)
        coef = np.linalg.solve(vec, x0[idx])
        s = t / d["tau"]
        X = np.real(vec @ (coef[:, None] * np.exp(np.clip(np.outer(w, s), -700, 60))))
        full = np.zeros((6, len(t)))
        full[idx] = X
        V = p["V"] * full[0]
        alfa, theta, de = np.degrees(full[1]), np.degrees(full[2]), np.degrees(full[4])
        # altura: dh/dt = V0 * gamma, gamma = theta - alfa
        gam = full[2] - full[1]
        alt = np.concatenate([[0.0], np.cumsum(0.5 * (gam[1:] + gam[:-1]) * np.diff(t))]) * p["V"]
        return dict(t=t, V=V, alfa=alfa, theta=theta, de=de, h=alt)

    return BASE, COLORES, caracteristicas, derivativas, matriz_d, modos, respuesta, sistema


@app.cell(hide_code=True)
def _(mo):
    # Slider del Xcg con tablero instantáneo: el navegador arma las matrices de la Fase 6 (mismas fórmulas que
    # `derivativas` y `matriz_d`) y saca las raíces en cada cuadro. A Python le manda el CG de a 1 % mientras se
    # arrastra (a lo sumo cada ~0,3 s) y el valor exacto al soltar.
    import anywidget as _aw
    import traitlets as _tl

    class _SliderCG6(_aw.AnyWidget):
        _esm = """
        // ---------- álgebra mínima: complejos, sistema lineal, polinomio característico, raíces ----------
        const C = (r, i = 0) => ({ r, i });
        const add = (a, b) => C(a.r + b.r, a.i + b.i), sub = (a, b) => C(a.r - b.r, a.i - b.i);
        const mul = (a, b) => C(a.r * b.r - a.i * b.i, a.r * b.i + a.i * b.r);
        const dv = (a, b) => { const q = b.r * b.r + b.i * b.i; return C((a.r * b.r + a.i * b.i) / q, (a.i * b.r - a.r * b.i) / q); };
        function resolver(A, B) {                       // A·X = B (Gauss con pivoteo)
          const n = A.length, M = A.map((f, i) => f.concat(B[i]));
          for (let k = 0; k < n; k++) {
            let p = k; for (let i = k + 1; i < n; i++) if (Math.abs(M[i][k]) > Math.abs(M[p][k])) p = i;
            [M[k], M[p]] = [M[p], M[k]];
            for (let i = k + 1; i < n; i++) { const f = M[i][k] / M[k][k]; for (let j = k; j < M[i].length; j++) M[i][j] -= f * M[k][j]; }
          }
          const m = B[0].length, X = Array.from({ length: n }, () => new Array(m).fill(0));
          for (let c = 0; c < m; c++) for (let i = n - 1; i >= 0; i--) {
            let s = M[i][n + c]; for (let j = i + 1; j < n; j++) s -= M[i][j] * X[j][c]; X[i][c] = s / M[i][i];
          }
          return X;
        }
        function polcar(M) {                            // Faddeev-LeVerrier: λ^n + c1 λ^(n-1) + ... + cn
          const n = M.length, c = [1];
          let Mk = M.map((f) => f.slice());
          for (let k = 1; k <= n; k++) {
            let tr = 0; for (let i = 0; i < n; i++) tr += Mk[i][i];
            const ck = -tr / k; c.push(ck);
            const T = Mk.map((f, i) => f.map((v, j) => v + (i === j ? ck : 0)));
            Mk = M.map((f) => T[0].map((_, j) => f.reduce((s, v, l) => s + v * T[l][j], 0)));
          }
          return c;
        }
        function raices(c) {                            // Durand-Kerner + pulido de Newton
          const n = c.length - 1, ev = (z) => c.reduce((acc, a) => add(mul(acc, z), C(a)), C(0));
          const R = 1 + Math.max(...c.slice(1).map(Math.abs));
          let z = Array.from({ length: n }, (_, k) => C(R * Math.cos(2 * Math.PI * k / n + 0.4), R * Math.sin(2 * Math.PI * k / n + 0.4)));
          for (let it = 0; it < 600; it++) {
            let mx = 0;
            z = z.map((zi, i) => {
              let den = C(1); z.forEach((zj, j) => { if (j !== i) den = mul(den, sub(zi, zj)); });
              const d = dv(ev(zi), den); mx = Math.max(mx, Math.hypot(d.r, d.i)); return sub(zi, d);
            });
            if (mx < 1e-13) break;
          }
          const dc = c.slice(0, -1).map((a, k) => a * (n - k));
          const evd = (w) => dc.reduce((acc, a) => add(mul(acc, w), C(a)), C(0));
          return z.map((w) => { for (let k = 0; k < 3; k++) w = sub(w, dv(ev(w), evd(w))); return w; });
        }
        // ---------- modelo de la Fase 6 (mismas fórmulas que en Python) ----------
        function deriv(p, xcg) {
          const x = xcg / 100, mu = p.m / (p.rho * p.S * p.c), tau = p.m / (p.rho * p.S * p.V);
          const CL = 2 * p.m * p.g / (p.rho * p.V ** 2 * p.S), CD = p.CD0 + p.K * CL ** 2, CDa = 2 * p.K * CL * p.aw;
          const h = 2 * (p.kyy / p.c) ** 2 / mu, lt = p.Lt0 - x * p.c, VH = p.St * lt / (p.S * p.c);
          const mue = p.me / (p.rho * p.Se * p.ce);
          return { mu, tau, CL, CD, CDa, h, lt, VH, CLa: p.aw, Chd: p.Chd,
            Cma: -(p.N0 / 100 - x) * p.aw,
            Cmad: -p.at * VH * p.eta / mu * (lt / p.c) * p.deda * p.ka,
            Cmqd: -1.1 * p.at * VH * p.eta * (lt / p.c) / mu * p.kq,
            Cmde: -p.at * VH * p.eta * p.taue,
            Cmdd: -1 / (2 * mu) * (p.A + p.at * p.B) * VH * p.ct / p.c,
            Cha: p.Chat * (1 - p.deda), Chqd: p.Chat * lt / (mu * p.c),
            Chdd: -1 / (2 * mu) * (p.C + p.D * p.at) * p.ct / p.c,
            h1: 2 * mue * p.Xe / (mu * p.c), h2: 2 * p.muke2 / (mu ** 2 * p.c ** 2), l1: 2 * mue * p.Xe * lt / (mu ** 2 * p.c ** 2) };
        }
        const IDX = { fijos: [0, 1, 2, 3], libres: [0, 1, 2, 3, 4, 5] };
        function lambdas(d, modo) {
          const E = Array.from({ length: 6 }, (_, i) => Array.from({ length: 6 }, (_, j) => (i === j ? 1 : 0)));
          const A = Array.from({ length: 6 }, () => new Array(6).fill(0));
          A[0][0] = -d.CD; A[0][1] = -0.5 * (d.CDa - d.CL); A[0][2] = -d.CL / 2;
          A[1][0] = -d.CL; A[1][1] = -d.CLa / 2; A[1][3] = 1;
          A[2][3] = 1;
          E[3][1] = -d.Cmad; E[3][3] = d.h;
          A[3][1] = d.Cma; A[3][3] = d.Cmqd; A[3][4] = d.Cmde; A[3][5] = d.Cmdd;
          A[4][5] = 1;
          E[5][1] = d.h1; E[5][3] = d.h2 + d.l1; E[5][5] = d.h2;
          A[5][1] = d.Cha; A[5][3] = d.Chqd + d.h1; A[5][4] = d.Chd; A[5][5] = d.Chdd;
          const ix = IDX[modo], sel = (Mx) => ix.map((i) => ix.map((j) => Mx[i][j]));
          return raices(polcar(resolver(sel(E), sel(A))));
        }
        function modos(ls, modo) {                      // misma regla que `modos` en Python
          const corto = modo === "fijos" ? "Corto período" : "Segundo modo", out = [];
          ls.filter((l) => l.i > -1e-7).sort((a, b) => Math.hypot(a.r, a.i) - Math.hypot(b.r, b.i)).forEach((l) => {
            const m = Math.hypot(l.r, l.i);
            if (Math.abs(l.i) > 1e-7) out.push([m < 1.5 ? "Fugoide" : (m > 25 ? "Tercer modo" : corto), l]);
            else out.push(["Real", l]);
          });
          return out;
        }
        function carac(n, l, tau) {
          const s = l.r, x = Math.abs(l.i), T = x > 1e-9 ? 2 * Math.PI * tau / x : Infinity, z = -s / Math.hypot(s, x);
          let ok_s, ok_T;
          if (n === "Fugoide") { ok_s = s <= -0.01; ok_T = T > 1.5 && T < 25; }
          else if (n === "Real") { ok_s = s < 0; ok_T = true; }
          else { ok_s = s <= -0.5; ok_T = (T > 1.5 && T < 5) || T < 0.3; }
          return { s, x, T, z, ok_s, ok_T };
        }
        const COL = { "Fugoide": "#e67e22", "Corto período": "#246bce", "Segundo modo": "#246bce", "Tercer modo": "#8e44ad", "Real": "#c0392b" };

        function render({ model, el }) {
          const box = document.createElement("div");
          box.style.cssText = "display:flex;flex-direction:column;gap:4px;width:100%;min-width:230px;font-family:inherit;font-size:13px";
          const top = document.createElement("div");
          top.style.cssText = "display:flex;justify-content:space-between;align-items:baseline";
          top.innerHTML = "<b>Xcg [% CAM]</b>";
          const val = document.createElement("span");
          val.style.cssText = "font-weight:bold;font-size:16px;color:#a04000;font-variant-numeric:tabular-nums";
          top.append(val);
          const inp = document.createElement("input");
          inp.type = "range"; inp.min = 10; inp.max = 80; inp.step = 0.1;
          inp.style.cssText = "width:100%;accent-color:#e67e22;cursor:pointer;margin:4px 0";
          const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
          svg.setAttribute("viewBox", "0 0 300 300"); svg.style.cssText = "width:100%;max-width:440px;font-family:inherit";
          const hint = document.createElement("div");
          hint.style.cssText = "font-size:11px;color:#777";
          hint.textContent = "Raíces calculadas en el navegador, al instante (modelo completo). El resto de la página: de a 1 % mientras arrastrás, exacto al soltar.";
          box.append(top, inp, svg, hint);
          el.append(box);

          function plano(x0, y0, w, h, sd, xd, puntos, titulo) {
            const X = (s) => x0 + (s - sd[0]) / (sd[1] - sd[0]) * w, Y = (v) => y0 + h - (v - xd[0]) / (xd[1] - xd[0]) * h;
            let o = `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="4" fill="#fafafa" stroke="#ddd"/>`;
            if (sd[1] > 0) o += `<rect x="${X(0)}" y="${y0}" width="${x0 + w - X(0)}" height="${h}" rx="3" fill="#c0392b" opacity="0.10"/>`;
            o += `<line x1="${X(0)}" y1="${y0}" x2="${X(0)}" y2="${y0 + h}" stroke="#999"/>`;
            o += `<text x="${x0 + 3}" y="${y0 - 4}" font-size="10.5" font-weight="bold" fill="#444">${titulo}</text>`;
            o += `<text x="${x0}" y="${y0 + h + 11}" font-size="9" fill="#888">σ ${sd[0]}</text><text x="${x0 + w}" y="${y0 + h + 11}" font-size="9" fill="#888" text-anchor="end">${sd[1]}</text>`;
            puntos.forEach(([n, l, lleno]) => {
              if (l.r < sd[0] || l.r > sd[1] || Math.abs(l.i) > xd[1]) return;
              const c = COL[n] || "#555";
              o += lleno ? `<circle cx="${X(l.r)}" cy="${Y(Math.abs(l.i))}" r="4.5" fill="${c}" stroke="#000" stroke-width="0.6"/>`
                         : `<circle cx="${X(l.r)}" cy="${Y(Math.abs(l.i))}" r="5.5" fill="none" stroke="${c}" stroke-width="2"/>`;
            });
            return o;
          }

          function dibujar(x) {
            val.textContent = Number(x).toFixed(1) + " %";
            const k = model.get("coefs");
            if (!k || !k.p) { svg.innerHTML = ""; return; }
            const d = deriv(k.p, x);
            const mf = modos(lambdas(d, "fijos"), "fijos"), ml = modos(lambdas(d, "libres"), "libres");
            const pts = mf.map(([n, l]) => [n, l, true]).concat(ml.map(([n, l]) => [n, l, false]));
            let h = "";
            h += plano(4, 14, 186, 118, [-5, 1], [0, 12], pts, "Raíces (t/τ): llenas fijos, huecas libres");
            h += plano(206, 14, 90, 118, [-0.06, 0.03], [0, 0.6], pts, "Zoom fugoide");
            // tabla de modos
            const filas = mf.map(([n, l]) => [n + " (fijos)", n, l]).concat(ml.filter(([n]) => n !== "Fugoide").map(([n, l]) => [n + " (libres)", n, l]));
            let y = 176;
            h += `<text x="0" y="${y - 12}" font-size="10.5" fill="#666">modo</text><text x="150" y="${y - 12}" font-size="10.5" fill="#666" text-anchor="end">T [s]</text><text x="200" y="${y - 12}" font-size="10.5" fill="#666" text-anchor="end">ζ</text><text x="300" y="${y - 12}" font-size="10.5" fill="#666" text-anchor="end">límites</text>`;
            let inest = false;
            filas.forEach(([lab, n, l]) => {
              const c = carac(n, l, d.tau); inest = inest || c.s > 1e-9;
              const cumple = c.ok_s && (n === "Fugoide" || n === "Tercer modo" || c.ok_T);
              h += `<text x="0" y="${y}" font-size="11.5" fill="${COL[n] || "#333"}" font-weight="bold">${lab}</text>`;
              h += `<text x="150" y="${y}" font-size="11.5" text-anchor="end">${isFinite(c.T) ? c.T.toFixed(2) : "no osc."}</text>`;
              h += `<text x="200" y="${y}" font-size="11.5" text-anchor="end">${c.z.toFixed(3)}</text>`;
              h += `<text x="300" y="${y}" font-size="11.5" text-anchor="end" fill="${cumple ? "#147a68" : "#c0392b"}">${cumple ? "cumple" : "no cumple"}</text>`;
              y += 16;
            });
            y += 6;
            const mfij = k.p.N0 - x, mlib = k.N0p === null ? null : k.N0p - x;
            h += `<text x="0" y="${y}" font-size="11.5">Cmα (rigidez)</text><text x="300" y="${y}" font-size="11.5" text-anchor="end" font-weight="bold">${d.Cma.toFixed(3)}</text>`; y += 15;
            h += `<text x="0" y="${y}" font-size="11.5">Margen N0 − Xcg</text><text x="300" y="${y}" font-size="11.5" text-anchor="end" font-weight="bold" fill="${mfij > 0 ? "#147a68" : "#c0392b"}">${mfij.toFixed(1)} %</text>`; y += 15;
            if (mlib !== null) { h += `<text x="0" y="${y}" font-size="11.5">Margen N0' − Xcg</text><text x="300" y="${y}" font-size="11.5" text-anchor="end" font-weight="bold" fill="${mlib > 0 ? "#147a68" : "#c0392b"}">${mlib.toFixed(1)} %</text>`; y += 15; }
            h += `<text x="0" y="${y + 2}" font-size="12" font-weight="bold" fill="${inest ? "#c0392b" : "#147a68"}">${inest ? "Inestable: hay raíces con σ > 0" : "Estable: todas las raíces con σ < 0"}</text>`;
            svg.setAttribute("viewBox", `0 0 300 ${y + 10}`);
            svg.innerHTML = h;
          }

          let arrastrando = false, ultimo = -1, enviado = model.get("value"), cola = null;
          const enviar = (v) => { if (v === enviado) return; enviado = v; model.set("value", v); model.save_changes(); };
          inp.value = model.get("value"); dibujar(model.get("value"));
          inp.addEventListener("pointerdown", () => { arrastrando = true; });
          inp.addEventListener("input", () => {
            const v = parseFloat(inp.value); dibujar(v);
            const t = performance.now(), r = Math.round(v);
            clearTimeout(cola);
            if (t - ultimo > 300) { ultimo = t; enviar(r); }
            else { cola = setTimeout(() => { ultimo = performance.now(); enviar(Math.round(parseFloat(inp.value))); }, 310); }
          });
          inp.addEventListener("change", () => {
            arrastrando = false; clearTimeout(cola);
            const v = Math.round(parseFloat(inp.value) * 10) / 10; dibujar(v); enviar(v);
          });
          model.on("change:value", () => { const v = model.get("value"); enviado = v; if (!arrastrando) { inp.value = v; dibujar(v); } });
          model.on("change:coefs", () => dibujar(parseFloat(inp.value)));
        }
        export default { render };
        """
        value = _tl.Float(40.5).tag(sync=True)
        coefs = _tl.Dict({}).tag(sync=True)

    cg_widget = _SliderCG6(value=40.5)
    xcg_ui = mo.ui.anywidget(cg_widget)
    return cg_widget, xcg_ui


@app.cell(hide_code=True)
def _(xcg_ui):
    X = float(xcg_ui.value["value"])
    return (X,)


@app.cell(hide_code=True)
def _(mo, xcg_ui):
    # Los puntos de derivada (θ̇, δ̇, θ̈) como carácter combinado se ven corridos o casi invisibles en la letra de la página.
    # Este widget invisible los reemplaza por un punto dibujado, centrado sobre la letra, en toda la página
    # (texto, tablas, carteles y dibujos SVG), y sigue los cambios cuando algo se redibuja.
    import anywidget as _aw

    class _Puntos(_aw.AnyWidget):
        _esm = r'''
function render({ el }) {
  el.style.display = "none";
  const CSS = ".pt1,.pt2{position:relative;display:inline-block}" +
    ".pt1::after,.pt2::after{content:'';position:absolute;top:-0.08em;width:0.19em;height:0.19em;border-radius:50%;background:currentColor;pointer-events:none}" +
    ".pt1::after{left:50%;transform:translateX(-50%)}" +
    ".pt2::after{left:50%;transform:translateX(-95%);box-shadow:0.27em 0 0 currentColor}";
  const NS = "http://www.w3.org/2000/svg", MARCA = /[^\s][\u0307\u0308]/;
  const raices = new Set(), observadas = new WeakSet();
  function estilo(root) {
    if (root.__ptcss) return; root.__ptcss = true;
    const st = document.createElement("style"); st.textContent = CSS; (root.head || root).appendChild(st);
  }
  function arreglar(nodo) {
    const par = nodo.parentNode; if (!par || !MARCA.test(nodo.nodeValue)) return;
    const tag = par.nodeName.toLowerCase();
    if (["script", "style", "textarea", "title"].includes(tag)) return;
    if (par.closest && par.closest(".katex, .cm-editor, [contenteditable]")) return;
    const svg = par.namespaceURI === NS;
    if (svg && tag !== "text" && tag !== "tspan") return;
    const frag = document.createDocumentFragment();
    nodo.nodeValue.split(/([^\s][\u0307\u0308])/).forEach((pz) => {
      if (!pz) return;
      const m = pz.match(/^([^\s])([\u0307\u0308])$/);
      if (!m) { frag.appendChild(document.createTextNode(pz)); return; }
      const doble = m[2] === "\u0308";
      if (!svg) { const sp = document.createElement("span"); sp.className = doble ? "pt2" : "pt1"; sp.textContent = m[1]; frag.appendChild(sp); return; }
      frag.appendChild(document.createTextNode(m[1]));
      const t1 = document.createElementNS(NS, "tspan");
      t1.setAttribute("dx", doble ? "-0.62em" : "-0.47em"); t1.setAttribute("dy", "-0.62em"); t1.setAttribute("font-weight", "bold");
      t1.textContent = doble ? "\u00b7\u00b7" : "\u00b7";
      const t2 = document.createElementNS(NS, "tspan");
      t2.setAttribute("dx", doble ? "0.06em" : "0.2em"); t2.setAttribute("dy", "0.62em"); t2.textContent = "\u200b";
      frag.appendChild(t1); frag.appendChild(t2);
    });
    par.replaceChild(frag, nodo);
  }
  function recorrer(root) {
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), lista = [];
    while (w.nextNode()) if (MARCA.test(w.currentNode.nodeValue)) lista.push(w.currentNode);
    lista.forEach(arreglar);
  }
  const obs = new MutationObserver((ms) => {
    for (const m of ms) {
      if (m.type === "characterData") arreglar(m.target);
      m.addedNodes && m.addedNodes.forEach((n) => { if (n.nodeType === 3) arreglar(n); else if (n.nodeType === 1) recorrer(n); });
    }
  });
  function vigilar(root) {
    if (observadas.has(root)) return; observadas.add(root); raices.add(root);
    estilo(root); recorrer(root);
    obs.observe(root === document ? document.body : root, { childList: true, subtree: true, characterData: true });
  }
  function buscarSombras() {
    vigilar(document);
    const pila = [document];
    while (pila.length) {
      const r = pila.pop();
      r.querySelectorAll("*").forEach((e) => { if (e.shadowRoot) { vigilar(e.shadowRoot); pila.push(e.shadowRoot); } });
    }
  }
  buscarSombras();
  const id = setInterval(buscarSombras, 2500);
  return () => { clearInterval(id); obs.disconnect(); };
}
export default { render };
'''

    mo.sidebar([mo.md("### Xcg de estudio\nMové el CG desde cualquier sección: las raíces se recalculan al instante."),
                xcg_ui, mo.ui.anywidget(_Puntos())])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([mo.md(r"""
    ## 2. El avión: mové el diseño y mirá qué pasa

    Las fórmulas son las del informe. Arrastrá los números de colores. El **Xcg** se mueve con el slider del panel lateral (y el de acá abajo).
    """), mo.accordion({"Qué mueve cada parámetro": mo.md(r"""
    | Parámetro | Qué mueve |
    |---|---|
    | **Xcg** | La rigidez Cmα (se anula en el punto neutro, 71,4 %) y el brazo de cola lt |
    | **V** | CL, CD y τ. El período del fugoide es proporcional a V (Lanchester) |
    | **kyy** | La inercia en cabeceo (h) |
    | **CD0** | La resistencia parásita: amortigua el fugoide (ζ ≈ CD/(√2·CL)) |
    | **factor sobre Cmθ̇ y Cmα̇** | Los amortiguamientos. 1 = informe, 0 = sin amortiguamiento |
    | **Xe** | El desbalance de masa del elevador (solo mandos libres). Negativo = contrapeso delante de la charnela |
    | **wg** | La ráfaga: Δα0 = arctan(wg/V). Solo cambia la amplitud, no la forma |
    """)})])
    return


@app.cell(hide_code=True)
def _(TangleLatex, mo):
    _c = lambda l, d: {"light": l, "dark": d}
    avion = mo.ui.anywidget(
        TangleLatex(
            latex=(
                r"\begin{aligned}"
                r"\htmlData{tip=sCma}{C_{m\alpha}} &= -\left(\htmlData{tip=sN0}{71{,}4\%} - \htmlData{tip=sxcg}{x_{cg}}\right)\htmlData{tip=saw}{a_w}"
                r"&\quad \htmlData{tip=sCL}{C_L} &= \frac{2\htmlData{tip=sW}{W}}{\htmlData{tip=srho}{\rho}\,\tangle{V}^{2}\,\htmlData{tip=sS}{S}}\ \ [\text{m/s}]\\[4pt]"
                r"\htmlData{tip=sh}{h} &= \frac{2}{\htmlData{tip=smu}{\mu}}\left(\frac{\tangle{kyy}}{\htmlData{tip=sc}{c}}\right)^{2}\ [\text{m}]"
                r"&\quad \htmlData{tip=sCD}{C_D} &= \tangle{CD0} + \htmlData{tip=sK}{K}\,C_L^{2}\\[4pt]"
                r"\htmlData{tip=sCmq}{C_{m\dot\theta}} &= \tangle{kq}\times\left(-1{,}1\,\htmlData{tip=sat}{a_t} \htmlData{tip=sVH}{V_H}\htmlData{tip=seta}{\eta_t}\tfrac{\htmlData{tip=slt}{l_t}}{c\,\mu}\right)"
                r"&\quad \htmlData{tip=sCmad}{C_{m\dot\alpha}} &= \tangle{ka}\times\left(-a_tV_H\eta_t\tfrac{l_t}{c\,\mu}\htmlData{tip=sdeda}{\tfrac{d\varepsilon}{d\alpha}}\right)\\[4pt]"
                r"\htmlData{tip=Xe}{X_e} &= \tangle{Xe}\ \text{m}"
                r"&\quad \htmlData{tip=wg}{w_g} &= \tangle{wg}\ \text{m/s (ráfaga)}"
                r"\end{aligned}"
            ),
            parameters={
                "V": {"value": 128, "min_value": 70, "max_value": 220, "step": 1, "digits": 0, "color": _c("#246bce", "#75a7ff")},
                "kyy": {"value": 3.6356, "min_value": 1.5, "max_value": 7, "step": 0.05, "digits": 2, "color": _c("#147a68", "#5ed5bd")},
                "CD0": {"value": 0.027, "min_value": 0.005, "max_value": 0.12, "step": 0.001, "digits": 3, "color": _c("#b45b1b", "#ffad66")},
                "kq": {"value": 1.0, "min_value": 0, "max_value": 4, "step": 0.05, "digits": 2, "color": _c("#8e44ad", "#c39bd3")},
                "ka": {"value": 1.0, "min_value": 0, "max_value": 10, "step": 0.1, "digits": 1, "color": _c("#8e44ad", "#c39bd3")},
                "Xe": {"value": 0.10, "min_value": -0.3, "max_value": 0.5, "step": 0.01, "digits": 2, "color": _c("#a23b78", "#f08bc2")},
                "wg": {"value": 20, "min_value": 0, "max_value": 30, "step": 1, "digits": 0, "color": _c("#555555", "#bbbbbb")},
            },
            tips={
                "V": "<b>V: velocidad de crucero</b> [m/s], arrastrable. Fija CL de equilibrio, τ y el período del fugoide (Lanchester: T ∝ V). Informe: 128 m/s.",
                "kyy": "<b>kyy: radio de giro en cabeceo</b> [m], arrastrable. La distancia a la que habría que concentrar toda la masa para tener el mismo Iyy = m·kyy². Entra en h. Informe: 3,64 m.",
                "CD0": "<b>CD0: resistencia parásita</b> de la polar de Eiffel, arrastrable. Casi solo cambia el amortiguamiento del fugoide. Informe: 0,027.",
                "kq": "<b>Factor sobre Cmθ̇</b>, arrastrable. 1 = el valor del informe; 0 = sin amortiguamiento en cabeceo. Sirve para ver cuánto amortigua al corto período.",
                "ka": "<b>Factor sobre Cmα̇</b>, arrastrable. 1 = el valor del informe; 0 = sin retardo del downwash.",
                "Xe": "<b>Xe: distancia de la charnela al CG del elevador</b> [m], arrastrable (desbalance de masa). Negativo = contrapeso delante de la charnela. Solo cambia mandos libres. Informe: 0,10 m.",
                "wg": "<b>wg: velocidad vertical de la ráfaga</b> [m/s], arrastrable. Entra como Δα₀ = arctan(wg/V). Solo cambia la amplitud de la respuesta, no su forma ni las raíces.",
                "sCma": "<b>Cmα</b>: variación del coeficiente de momento respecto del CG con α. Es la rigidez en cabeceo: la estabilidad estática longitudinal a mandos fijos por CLα. Informe: −1,283 1/rad.",
                "sN0": "<b>N0 = 71,4 % CAM</b>: punto neutro a mandos fijos (Fase 2). Donde Cmα se anula y aparece la divergencia.",
                "sxcg": "<b>xcg</b>: posición del CG en % de la CAM. Se mueve con el slider del panel lateral. Informe: 40,5 %.",
                "saw": "<b>aw = CLα</b>: pendiente de sustentación, 4,148 1/rad.",
                "sCL": "<b>CL</b>: coeficiente de sustentación de equilibrio en crucero. Informe: 0,674.",
                "sW": "<b>W</b>: peso en crucero, 176 887 N (m = 18 037 kg).",
                "srho": "<b>ρ</b>: densidad del aire a 7620 m (25 000 ft), 0,5488 kg/m³.",
                "sS": "<b>S</b>: superficie alar, 58,38 m².",
                "sh": "<b>h = 2(kyy/c)²/μ</b>: parámetro de inercia en cabeceo, Iyy pasado a unidades de τ. Es la masa del resorte del corto período. Informe: 0,0203.",
                "smu": "<b>μ = m/(ρ·S·c)</b>: densidad relativa, la masa del avión frente a la del aire de una caja S·c. Informe: 243,7.",
                "sc": "<b>c</b>: cuerda media aerodinámica, 2,31 m.",
                "sCD": "<b>CD</b>: coeficiente de resistencia total del avión en el equilibrio. Informe: 0,0453.",
                "sK": "<b>K = 1/(π·A·e)</b>: factor de la resistencia inducida en la polar, 0,0402.",
                "sCmq": "<b>Cmθ̇</b>: amortiguamiento en cabeceo en t/τ (= Cmq/2μ): la cola barre aire al rotar. Informe: −0,0701.",
                "sat": "<b>at</b>: pendiente de sustentación de la cola, 4,018 1/rad.",
                "sVH": "<b>VH = St·lt/(S·c)</b>: volumen de cola. Cuánto pesa la cola en momentos.",
                "seta": "<b>ηt = qt/q</b>: rendimiento de cola, presión dinámica en la cola sobre la del ala. Informe: 1.",
                "slt": "<b>lt</b>: brazo de cola, del CG al centro aerodinámico de la cola. Cambia con el Xcg.",
                "sCmad": "<b>Cmα̇</b>: amortiguamiento por el retardo del downwash, en t/τ. Informe: −0,0059.",
                "sdeda": "<b>dε/dα</b>: gradiente de downwash en la cola, 0,0933 (el mismo de la Fase 2).",
            },
            theme="light",
        )
    )
    modo_ui = mo.ui.radio(
        options={"Mandos fijos": "fijos", "Mandos libres con V = cte": "libresVcte", "Mandos libres completo": "libres"},
        value="Mandos fijos", inline=True, label="Caso:",
    )
    return avion, modo_ui


@app.cell(hide_code=True)
def _(BASE, X, avion, derivativas, mo, modo_ui, xcg_ui):
    P = dict(BASE, **{k: float(v) for k, v in avion.values.items()}, xcg=X)
    P0 = dict(BASE, **{k: float(v) for k, v in avion.committed_values.items()}, xcg=X)
    modo = modo_ui.value
    _d = derivativas(P)
    _tabla = mo.md(
        f"""
    | μ | τ [s] | h | CL | CD | Cmα | Cmα̇ | Cmθ̇ | h1 | l1 |
    |---|---|---|---|---|---|---|---|---|---|
    | {_d['mu']:.1f} | {_d['tau']:.2f} | {_d['h']:.4f} | {_d['CL']:.3f} | {_d['CD']:.4f} | **{_d['Cma']:.3f}** | {_d['Cmad']:.4f} | {_d['Cmqd']:.4f} | {_d['h1']:.4f} | {_d['l1']:.5f} |
    """
    )
    _aviso = ""
    if _d["CL"] > 1.6:
        _aviso = mo.callout(mo.md(f"CL = {_d['CL']:.2f} es mayor que CLmax = 1,6: a esta velocidad el avión **está en pérdida**, el modelo lineal ya no vale."), kind="danger")
    mo.vstack([mo.callout(xcg_ui, kind="info"), avion, modo_ui, _tabla] + ([_aviso] if _aviso else []), gap=0.6)
    return P, P0, modo


@app.cell(hide_code=True)
def _(BASE, avion, cg_widget, derivativas):
    # datos del avión (sin el CG) para el tablero instantáneo del slider, y N0' estático con estos datos
    _p = dict(BASE, **{k: float(v) for k, v in avion.values.items()})

    def _cmal(x):
        d = derivativas(dict(_p, xcg=x))
        return d["Cma"] - d["Cmde"] * d["Cha"] / d["Chd"]

    from scipy.optimize import brentq as _br
    try:
        _N0p = float(_br(_cmal, 0.0, 140.0, xtol=1e-10))
    except ValueError:
        _N0p = None
    cg_widget.coefs = {"p": {k: float(v) for k, v in _p.items() if k != "xcg"}, "N0p": _N0p}
    return


@app.cell(hide_code=True)
def _(BASE, COLORES, ObservablePlot, P, P0, caracteristicas, mo, modo, modos, np, sistema):
    def _raices(p):
        M, _i, d = sistema(p, modo)
        ev = np.linalg.eigvals(M)
        return modos(ev, modo), d["tau"]

    _act, _tau = _raices(P)
    _ref, _tau_ref = _raices(BASE)
    _antes, _ = _raices(P0)

    def _puntos(lista, tipo):
        out = []
        for n, lam in lista:
            for sgn in (1, -1):
                out.append({"s": lam.real, "x": sgn * abs(lam.imag), "modo": n, "tipo": tipo})
        return out

    _pts = _puntos(_act, "ahora")
    _pref = _puntos(_ref, "informe")
    _pantes = _puntos(_antes, "antes")
    _dom = list(COLORES.keys())
    _rng = [COLORES[k] for k in _dom]

    _codigo = """
        Plot.plot({
          x: { domain: XD, grid: true, label: "σ (parte real, en t/τ)" },
          y: { domain: YD, grid: true, label: "ξ (parte imaginaria)" },
          color: { domain: dom, range: rng, legend: LEG },
          marks: [
            Plot.rect([{x1: 0, x2: XD[1], y1: YD[0], y2: YD[1]}], { x1: "x1", x2: "x2", y1: "y1", y2: "y2", fill: "#c0392b", fillOpacity: 0.10 }),
            Plot.rect([{x1: LIM, x2: 0, y1: YD[0], y2: YD[1]}], { x1: "x1", x2: "x2", y1: "y1", y2: "y2", fill: "#f1c40f", fillOpacity: 0.12 }),
            Plot.ruleX([0]), Plot.ruleY([0]),
            Plot.ruleX([LIM], { stroke: "#b7950b", strokeDasharray: "5,3" }),
            Plot.dot(ref, { x: "s", y: "x", r: 6, stroke: "#999", strokeDasharray: "2,2", clip: true }),
            Plot.dot(antes, { x: "s", y: "x", r: 4, fill: "#bbb", clip: true }),
            Plot.dot(pts, { x: "s", y: "x", r: 6, fill: "modo", stroke: "black", strokeWidth: 0.6, clip: true, tip: true }),
          ],
        })
    """
    _vars = {"pts": _pts, "ref": _pref, "antes": _pantes, "dom": _dom, "rng": _rng}
    _maxs = max([abs(p["x"]) for p in _pts + _pref] + [1.0]) * 1.1
    _mins = min([p["s"] for p in _pts + _pref] + [-1.0]) * 1.1
    _general = ObservablePlot(
        _codigo.replace("XD", f"[{_mins:.3f}, {max(0.5, -0.1 * _mins):.3f}]").replace("YD", f"[{-_maxs:.3f}, {_maxs:.3f}]")
        .replace("LIM", "-0.5").replace("LEG", "true"),
        variables=_vars, width=460, height=330,
    )
    _zoom = ObservablePlot(
        _codigo.replace("XD", "[-0.06, 0.03]").replace("YD", "[-0.9, 0.9]").replace("LIM", "-0.01").replace("LEG", "false"),
        variables=_vars, width=320, height=330,
    )

    _filas = []
    _inestable = False
    for _n, _lam in _act:
        _c = caracteristicas(_n, _lam, _tau)
        _inestable |= _c["sigma"] > 1e-9
        _T = "no oscila" if _c["T"] == float("inf") else f"{_c['T']:.2f}"
        _t12 = "crece" if _c["sigma"] > 1e-9 else ("—" if _c["t12"] == float("inf") else f"{_c['t12']:.2f}")
        _ok = ("σ cumple" if _c["ok_s"] else "σ **no cumple**") + " · " + ("T cumple" if _c["ok_T"] else "T **no cumple**")
        _filas.append(f"| {_n} | {_lam.real:.4f} ± {abs(_lam.imag):.4f} i | {_T} | {_t12} | {_c['zeta']:.3f} | {_ok} |")
    _tabla = mo.md(
        "| Modo | λ = σ ± iξ | T [s] | t½ [s] | ζ | Límites cátedra |\n|---|---|---|---|---|---|\n" + "\n".join(_filas)
    )
    _estado = mo.callout(
        mo.md("**Inestable**: hay raíces en el semiplano derecho (σ > 0)." if _inestable else "**Estable**: todas las raíces en el semiplano izquierdo."),
        kind="danger" if _inestable else "success",
    )
    mo.vstack([
        mo.md("### Raíces en el plano complejo\nIzquierda: todas las raíces. Derecha: **zoom al origen**, donde vive el fugoide. "
              "Rojo = inestable. Franja amarilla = estable pero sin cumplir el σ de la cátedra (−0,5 cortos períodos, −0,01 fugoide). "
              "Círculos punteados = informe; grises = antes de arrastrar."),
        mo.hstack([_general, _zoom], gap=1),
        _estado,
        _tabla,
    ], gap=0.6)
    return


@app.cell(hide_code=True)
def _(BASE, ObservablePlot, P, mo, modo, np, respuesta):
    def _serie(r, var, tmax):
        return [{"t": float(t), "y": float(y)} for t, y in zip(r["t"], r[var]) if t <= tmax]

    _tc = np.linspace(0, 10, 501)
    _tl = np.linspace(0, 200, 801)
    _rc, _rl = respuesta(P, modo, _tc), respuesta(P, modo, _tl)
    _bc, _bl = respuesta(BASE, modo, _tc), respuesta(BASE, modo, _tl)

    def _graf(r, b, var, tmax, titulo, color):
        return ObservablePlot(
            """
            Plot.plot({
              title: TIT,
              y: { grid: true, label: null, domain: DOM },
              x: { label: "t [s]" },
              marks: [
                Plot.ruleY([0]),
                Plot.line(base, { x: "t", y: "y", stroke: "#999", strokeDasharray: "4,4", clip: true }),
                Plot.line(act, { x: "t", y: "y", stroke: COL, strokeWidth: 2, clip: true }),
              ],
            })
            """.replace("TIT", repr(titulo)).replace("COL", repr(color)).replace("DOM", _dom(r, b, var, tmax)),
            variables={"act": _serie(r, var, tmax), "base": _serie(b, var, tmax)},
            width=370, height=200,
        )

    def _dom(r, b, var, tmax):
        m = r["t"] <= tmax
        v = np.concatenate([b[var][m], np.clip(r[var][m], -5 * np.max(np.abs(b[var][m]) + 1e-9), 5 * np.max(np.abs(b[var][m]) + 1e-9))])
        lo, hi = float(np.min(v)), float(np.max(v))
        pad = 0.1 * (hi - lo + 1e-9)
        return f"[{lo - pad:.4f}, {hi + pad:.4f}]"

    _g = [
        _graf(_rc, _bc, "alfa", 10, "Δα [°]  (0 a 10 s)", "#246bce"),
        _graf(_rc, _bc, "theta", 10, "Δθ [°]  (0 a 10 s)", "#147a68"),
        _graf(_rl, _bl, "V", 200, "ΔV [m/s]  (0 a 200 s)", "#e67e22"),
        _graf(_rl, _bl, "theta", 200, "Δθ [°]  (0 a 200 s)", "#147a68"),
    ]
    if modo != "fijos":
        _g.append(_graf(respuesta(P, modo, np.linspace(0, 5, 501)), respuesta(BASE, modo, np.linspace(0, 5, 501)), "de", 5, "Δδe [°]  (0 a 5 s)", "#8e44ad"))
        _g.append(_graf(_rl, _bl, "de", 200, "Δδe [°]  (0 a 200 s)", "#8e44ad"))
    _nota = ""
    if modo == "libresVcte":
        _nota = "Con V = cte no hay ecuación X: **V no cambia** y θ **se queda en un valor constante** (raíz nula, no hay peso que la devuelva)."
    mo.vstack([
        mo.md("### Respuestas a la ráfaga\nArriba, el corto plazo (modos rápidos: α y θ). Abajo, el largo plazo (fugoide: V y θ). Punteado = informe. " + _nota),
        mo.hstack(_g[:2], gap=1), mo.hstack(_g[2:4], gap=1),
    ] + ([mo.hstack(_g[4:], gap=1)] if len(_g) > 4 else []), gap=0.5)
    return


@app.cell(hide_code=True)
def _(ObservablePlot, P, mo, modo, np, respuesta):
    _t = np.linspace(0, 150, 751)
    _r = respuesta(P, "fijos" if modo == "libresVcte" else modo, _t)
    _datos = []
    for _var, _nom in (("V", "V"), ("theta", "θ"), ("h", "altura")):
        _m = _t > 10
        _y = _r[_var]
        _esc = float(np.max(np.abs(_y[_m]))) or 1.0
        _datos += [{"t": float(a), "y": float(b) / _esc, "var": _nom} for a, b in zip(_t, _y) if a > 5]
    _fase = ObservablePlot(
        """
        Plot.plot({
          y: { grid: true, label: "normalizado", domain: [-1.3, 1.3] },
          x: { label: "t [s]" },
          color: { legend: true, domain: ["V", "θ", "altura"], range: ["#e67e22", "#147a68", "#7f8c8d"] },
          marks: [ Plot.ruleY([0]), Plot.line(d, { x: "t", y: "y", stroke: "var", strokeWidth: 2, clip: true }) ],
        })
        """,
        variables={"d": _datos}, width=520, height=240,
    )
    _tray = ObservablePlot(
        """
        Plot.plot({
          x: { label: "distancia recorrida [km]" },
          y: { label: "Δaltura [m]", grid: true },
          marks: [ Plot.ruleY([0]), Plot.line(d, { x: "x", y: "h", stroke: "#2c3e50", strokeWidth: 2 }),
                   Plot.dot(d.filter((p, i) => i % 50 === 0), { x: "x", y: "h", fill: "V", r: 4, tip: true }) ],
          color: { scheme: "turbo", legend: true, label: "ΔV [m/s]" },
        })
        """,
        variables={"d": [{"x": float(t * P["V"] / 1000), "h": float(h), "V": float(v)} for t, h, v in zip(_t, _r["h"], _r["V"])]},
        width=520, height=240,
    )
    mo.vstack([
        mo.md(r"""
    ### El fugoide por dentro: fases y trayectoria
    Normalizadas para comparar la forma (desde los 5 s, cuando el corto período ya se apagó).
    **V y la altura están en contrafase** (intercambio de energía); **θ queda desfasada ~90°** de V.
    Abajo, la trayectoria del avión: los puntos de color muestran dónde va más rápido (abajo) y más lento (arriba).
    """),
        mo.hstack([_fase, _tray], gap=1, wrap=True),
    ], gap=0.5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Curva de raíces en función del Xcg

    Se barre el CG de 10 % a 80 % con **los demás valores que elegiste arriba** (se ven los cambios de V, kyy, amortiguamientos, etc.).
    La franja gris es el rango de CG de la estática (18,9 a 62,1 %); la línea vertical, tu Xcg actual.
    """)
    return


@app.cell(hide_code=True)
def _(COLORES, ObservablePlot, P, caracteristicas, mo, modos, np, sistema):
    _xs = np.arange(10.0, 80.01, 0.1)
    _filas = {"fijos": [], "libres": []}
    _limites = {}
    for _m in ("fijos", "libres"):
        _primer_inestable = None
        _falla = None
        for _x in _xs:
            _p = dict(P, xcg=float(_x))
            _M, _i, _d = sistema(_p, _m)
            _ev = np.linalg.eigvals(_M)
            for _n, _lam in modos(_ev, _m):
                _c = caracteristicas(_n, _lam, _d["tau"])
                _filas[_m].append({"x": float(_x), "s": float(_lam.real), "xi": float(abs(_lam.imag)),
                                   "T": float(min(_c["T"], 200)), "modo": _n})
                if _lam.real > 1e-9 and _primer_inestable is None:
                    _primer_inestable = float(_x)
                if _x >= 18.9 and _falla is None and _n != "Tercer modo":
                    if (_n == "Fugoide" and not _c["ok_s"]) or (_n in ("Corto período", "Segundo modo") and not (_c["ok_s"] and _c["ok_T"])) or _n == "Real":
                        _falla = (float(_x), _n, "σ" if not _c["ok_s"] else "T")
        _limites[_m] = (_primer_inestable, _falla)

    _dom = list(COLORES.keys())
    _rng = [COLORES[k] for k in _dom]

    def _plot(m, campo, titulo, lims, ydom):
        return ObservablePlot(
            """
            Plot.plot({
              title: TIT,
              x: { label: "Xcg [% CAM]", domain: [10, 80] },
              y: { grid: true, label: null, domain: YD },
              color: { domain: dom, range: rng, legend: LEG },
              marks: [
                Plot.rect([{x1: 18.9, x2: 62.1}], { x1: "x1", x2: "x2", y1: YD[0], y2: YD[1], rx: 4, fill: "#888", fillOpacity: 0.12 }),
                Plot.ruleY(lims, { stroke: "#b7950b", strokeDasharray: "5,3" }),
                Plot.ruleY([0]),
                Plot.ruleX([XC], { stroke: "#c0392b", strokeWidth: 1.5 }),
                Plot.dot(d, { x: "x", y: CAMPO, fill: "modo", r: 1.6, clip: true }),
              ],
            })
            """.replace("TIT", repr(titulo)).replace("CAMPO", repr(campo)).replace("YD", ydom)
            .replace("XC", f"{P['xcg']}").replace("LEG", "true" if campo == "s" else "false"),
            variables={"d": _filas[m], "dom": _dom, "rng": _rng, "lims": lims},
            width=370, height=230,
        )

    _bloques = []
    for _m, _tit in (("fijos", "Mandos fijos"), ("libres", "Mandos libres completo")):
        _inest, _falla = _limites[_m]
        _txt = f"**{_tit}.** "
        _txt += f"Aparece una raíz real positiva (divergencia) desde Xcg = **{_inest:.2f} %**. " if _inest else "No aparece raíz inestable en el barrido. "
        if _falla:
            _txt += f"Primer incumplimiento de la cátedra (sin contar T del fugoide ni el tercer modo): **{_falla[1]}, condición de {_falla[2]}, desde Xcg = {_falla[0]:.2f} %**."
        _bloques += [
            mo.md(_txt),
            mo.hstack([
                _plot(_m, "s", "σ (parte real)", [-0.5, -0.01], "[-4, 0.5]"),
                _plot(_m, "T", "T [s]  (cortado en 200)", [0.3, 1.5, 5, 25], "[0, 30]"),
            ], gap=1),
        ]
    _plano = ObservablePlot(
        """
        Plot.plot({
          title: "Curva de raíces en el plano complejo (mandos fijos). Color = Xcg",
          x: { grid: true, label: "σ", domain: [-4, 1] }, y: { grid: true, label: "ξ", domain: [0, 12] },
          color: { scheme: "turbo", legend: true, label: "Xcg [%]" },
          marks: [ Plot.ruleX([0]), Plot.ruleX([-0.5], { stroke: "#b7950b", strokeDasharray: "5,3" }),
                   Plot.dot(d, { x: "s", y: "xi", fill: "x", r: 2, clip: true }) ],
        })
        """,
        variables={"d": _filas["fijos"]}, width=520, height=280,
    )
    mo.vstack(_bloques + [
        mo.md("Las raíces del corto período **bajan** (ξ menor, T mayor) al atrasar el CG, casi sin moverse en σ. Al llegar al punto neutro se juntan en el eje real y una sale hacia el lado positivo."),
        _plano,
    ], gap=0.6)
    return


@app.cell(hide_code=True)
def _(BASE, cg_widget, mo):
    # Laboratorio de la curva de raíces: todo corre en el navegador. Reusa el álgebra y el modelo del slider del CG
    # (las mismas fórmulas que `derivativas` y `matriz_d`), así que da los mismos números que el resto del notebook.
    import anywidget as _aw
    import traitlets as _tl

    _ALG = str(cg_widget._esm).split("function render")[0]

    class _LabRaices(_aw.AnyWidget):
        _esm = _ALG + r'''
// ================= Laboratorio de la curva de raíces =================
const PF = [
  ["V", "V: velocidad de crucero [m/s]", 70, 220, 1, 0],
  ["m", "m: masa [kg]", 12000, 26000, 50, 0],
  ["rho", "ρ: densidad (altura) [kg/m³]", 0.30, 1.225, 0.005, 3],
  ["kyy", "kyy: radio de giro en cabeceo [m]", 1.5, 7, 0.05, 2],
  ["CD0", "CD0: resistencia parásita", 0.010, 0.080, 0.001, 3],
  ["St", "St: superficie del estabilizador [m²]", 4, 18, 0.1, 1],
  ["Lt0", "Lt0: brazo de cola (lt = Lt0 − xcg·c) [m]", 6, 16, 0.05, 2],
  ["at", "at: pendiente de la cola [1/rad]", 2, 6, 0.05, 2],
  ["aw", "aw: pendiente del ala [1/rad]", 3, 6.5, 0.05, 2],
  ["deda", "dε/dα: gradiente de downwash", 0, 0.5, 0.005, 3],
  ["N0", "N0: punto neutro fijo [% CAM]", 40, 95, 0.1, 1],
  ["taue", "τe: efectividad del elevador (libres)", 0.3, 0.9, 0.01, 2],
  ["Chat", "Chα de la cola [1/rad] (libres)", -0.08, 0.03, 0.001, 3],
  ["Chd", "Chδ [1/rad] (libres)", -0.6, -0.02, 0.005, 3],
  ["Xe", "Xe: CG del elevador tras la charnela [m] (libres)", -0.3, 0.5, 0.01, 2],
  ["me", "me: masa del elevador [kg] (libres)", 5, 100, 1, 0],
  ["muke2", "Ie: inercia del elevador [kg·m²] (libres)", 2, 40, 0.5, 1],
];
const TF = [
  ["CD", "CD", "resistencia total en el equilibrio"],
  ["CDa", "CDα", "variación de la resistencia con α"],
  ["CL", "CL", "sustentación de equilibrio (peso)"],
  ["CLa", "CLα", "pendiente de sustentación"],
  ["Cma", "Cmα", "rigidez (estabilidad estática)"],
  ["Cmad", "Cmα̇", "amortiguamiento por retardo del downwash"],
  ["Cmqd", "Cmθ̇", "amortiguamiento en cabeceo"],
  ["h", "h", "inercia en cabeceo"],
  ["Cmde", "Cmδ", "potencia del elevador"],
  ["Cmdd", "Cmδ̇", "batido del elevador"],
  ["Cha", "Chα", "flotación por α"],
  ["Chqd", "Chθ̇", "charnela por velocidad de cabeceo"],
  ["Chd", "Chδ", "resorte del elevador"],
  ["Chdd", "Chδ̇", "amortiguamiento del elevador"],
  ["h1", "h1", "acople inercial con α̇"],
  ["h2", "h2", "inercia del elevador"],
  ["l1", "l1", "acople inercial con θ̈"],
];
const SOLO_FIJOS = new Set(["CD", "CDa", "CL", "CLa", "Cma", "Cmad", "Cmqd", "h"]);
const QUIZ = [
  { lab: "Cola más chica (St −30 %)", pm: { St: 0.7 },
    ex: "Baja V_H: el punto neutro se adelanta (la divergencia aparece antes) y bajan Cmθ̇ y Cmα̇. A igual Xcg el corto período es más blando (T mayor) y menos amortiguado." },
  { lab: "Brazo de cola más corto (Lt −15 %)", pm: { Lt0: 0.85 },
    ex: "Bajan lt y V_H. Cmθ̇ cae con lt² (menos amortiguamiento) y el punto neutro se adelanta: la divergencia llega antes." },
  { lab: "Más inercia en cabeceo (kyy +40 %)", pm: { kyy: 1.4 },
    ex: "Sube h. El corto período se hace más lento (ξ baja) y su σ se acerca a cero, pero el punto de divergencia NO se mueve: la inercia no cambia la estabilidad estática." },
  { lab: "Más velocidad de crucero (V +30 %)", pm: { V: 1.3 },
    ex: "Baja CL. El fugoide se alarga en segundos (Lanchester: T ∝ V) y se amortigua más (CD/CL sube). El corto período se hace más rápido en segundos. La divergencia no se mueve: Cmα no depende de V." },
  { lab: "Más resistencia parásita (CD0 ×2)", pm: { CD0: 2 },
    ex: "Casi solo cambia el fugoide: más amortiguado (ζ ≈ CD/(√2·CL)), su σ se aleja del eje. El corto período no se entera." },
  { lab: "Menos amortiguamiento en cabeceo (Cmθ̇ ×0,3)", f: { Cmqd: 0.3 },
    ex: "El σ del corto período se acerca a cero en todo el barrido (menos amortiguado), con ξ casi igual. La divergencia no se mueve: es un término de amortiguamiento, no de rigidez." },
  { lab: "Más amortiguamiento por downwash (Cmα̇ ×3)", f: { Cmad: 3 },
    ex: "El corto período queda más amortiguado (σ más negativo) en todo el barrido. La divergencia no se mueve." },
  { lab: "Punto neutro más adelante (N0 −8 % CAM)", pa: { N0: -8 },
    ex: "Toda la curva se corre 8 % hacia adelante en Xcg: a igual Xcg hay menos rigidez, el corto período es más blando, y la divergencia y el límite por T aparecen antes." },
  { lab: "Más masa (m +25 %)", pm: { m: 1.25 },
    ex: "Sube μ: los amortiguamientos aerodinámicos pesan menos frente a la inercia y el corto período queda menos amortiguado. Sube CL. La divergencia no se mueve." },
  { lab: "Vuela más alto (ρ −30 %)", pm: { rho: 0.7 },
    ex: "Igual que más masa: sube μ = m/(ρSc), el corto período se amortigua menos y sube CL. La divergencia no se mueve." },
  { lab: "Elevador más balanceado (|Chδ| −50 %)", pm: { Chd: 0.5 }, lib: true,
    ex: "Se ablanda el resorte del elevador: el tercer modo baja de frecuencia. Sube Chα/Chδ, el elevador flota más, N0' se adelanta y la divergencia a mandos libres llega antes." },
  { lab: "Más desbalance de masa del elevador (Xe ×3)", pm: { Xe: 3 }, lib: true,
    ex: "Crecen h1 y l1, los acoples inerciales: cambian el tercer modo y el segundo. La estática (punto de divergencia) no se entera." },
];
const ZOOM = {
  cortos: { s: [-6, 1], y: [0, 14], sy: [-6, 0.5], T: [0, 15], Tl: [1.5, 5], sl: [-0.5] },
  fugoide: { s: [-0.06, 0.03], y: [0, 0.8], sy: [-0.06, 0.03], T: [0, 150], Tl: [25], sl: [-0.01] },
  todo: { s: [-16, 2], y: [0, 60], sy: [-16, 1], T: [0, 15], Tl: [0.3, 1.5, 5], sl: [-0.5, -0.01] },
};
function mezcla(v) {
  if (v === null || !isFinite(v) || Math.abs(v) < 0.05) return ["#f5f5f4", "#cfcfcf"];
  const t = Math.min(1, Math.log10(1 + Math.abs(v)) / Math.log10(31));
  const b = v > 0 ? [38, 98, 170] : [176, 64, 40], a = 0.10 + 0.55 * t;
  const hx = (k) => "#" + b.map((c) => Math.round(255 + (c - 255) * k).toString(16).padStart(2, "0")).join("");
  return [hx(a), hx(Math.min(1, a + 0.3))];
}
const fmt = (v) => { const a = Math.abs(v); return a === 0 ? "0" : a >= 100 ? v.toFixed(0) : a >= 1 ? v.toFixed(3) : a >= 0.01 ? v.toFixed(4) : v.toExponential(2); };

function render({ model, el }) {
  let st = { p: {}, f: {} }, ref = { p: {}, f: {} }, hid = null, modo = "fijos", zoom = "cortos", ncons = true;
  let xsel = model.get("xcg") || 40.5, refCache = { key: "", res: null }, pend = false;
  const clone = (o) => JSON.parse(JSON.stringify(o));
  const B = () => model.get("base");

  el.innerHTML = `<style>
    .lab{font-family:inherit;font-size:13px;color:#222;display:flex;flex-direction:column;gap:10px}
    .lab .fila{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
    .lab button{font:inherit;font-size:12.5px;padding:4px 10px;border:1px solid #b4bcc5;border-radius:4px;background:#f6f7f8;cursor:pointer}
    .lab button:hover{background:#eceef1}.lab button.on{background:#3d4652;color:#fff;border-color:#262a31}
    .lab .grid{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:14px}
    .lab .caja{border:1px solid #e1e4e8;border-radius:6px;padding:8px 10px;background:#fff}
    .lab .ctl{max-height:470px;overflow:auto}
    .lab .sl{display:grid;grid-template-columns:1fr 110px 70px;gap:2px 8px;align-items:center;padding:3px 2px;border-radius:4px}
    .lab .sl label{font-size:12px;cursor:pointer}.lab .sl input{width:100%;accent-color:#3d4652}
    .lab .sl .v{font-size:11.5px;text-align:right;font-variant-numeric:tabular-nums}
    .lab .sl.mod{background:#f1f4f8}.lab .sl.flash{background:#fbe9c9}
    .lab .tabs button{border-radius:4px 4px 0 0}
    .lab table.mat{border-collapse:separate;border-spacing:4px 4px;font-size:13px}
    .lab table.mat td{padding:5px 8px;border-radius:4px;background:#f7f8f9;text-align:center;white-space:nowrap}
    .lab table.mat th{font-weight:normal;color:#666;font-size:12px}
    .lab .t{display:inline-block;padding:0 3px;border-radius:3px;cursor:pointer;border:1px solid transparent}
    .lab .t sub{font-size:9.5px;color:#555;margin-left:2px}
    .lab .t:hover{border-color:#3d4652}
    .lab .nota{font-size:11.5px;color:#666}
    .lab .quiz{border:1px solid #b4bcc5;border-radius:6px;padding:8px 10px;background:#f7f8fa}
    .lab select{font:inherit;font-size:12.5px;padding:3px;border-radius:4px;border:1px solid #b4bcc5}
    .lab table.rt{border-collapse:collapse;font-size:12px}.lab table.rt td,.lab table.rt th{padding:2px 8px;text-align:right}
    .lab table.rt th{color:#666;font-weight:normal;border-bottom:1px solid #ddd}
  </style>
  <div class="lab">
    <div class="fila">
      <span>Caso:</span><span class="grp-modo"></span>
      <span style="width:12px"></span><span>Zoom:</span><span class="grp-zoom"></span>
      <label style="margin-left:8px;font-size:12.5px"><input type="checkbox" class="ncons" checked> N0 se mueve con la cola (aprox. Fase 2)</label>
    </div>
    <div class="fila">
      <button class="b-ref">Fijar lo actual como referencia</button>
      <button class="b-reset">Volver al informe</button>
      <button class="b-quiz">Adivinar qué cambió</button>
      <span class="nota">Gris: referencia. Color: ahora. Doble clic en un nombre lo devuelve a su valor.</span>
    </div>
    <div class="quiz" style="display:none"></div>
    <div class="grid">
      <div class="caja"><svg class="g" viewBox="0 0 560 560" style="width:100%"></svg></div>
      <div class="caja">
        <div class="fila tabs"><button class="tb on" data-t="p">Parámetros del avión</button><button class="tb" data-t="f">Términos de la matriz</button></div>
        <div class="ctl ctl-p"></div><div class="ctl ctl-f" style="display:none"></div>
      </div>
    </div>
    <div class="caja">
      <div class="fila" style="justify-content:space-between"><b class="tit-mat"></b>
        <span style="font-size:12.5px">Xcg para la matriz y la tabla: <input type="range" class="xs" min="10" max="80" step="0.1" style="width:180px;accent-color:#e67e22;vertical-align:middle"> <b class="xv"></b></span></div>
      <div class="mat" style="overflow-x:auto"></div>
      <div class="pol nota" style="margin-top:4px"></div>
      <div class="rts" style="margin-top:6px"></div>
    </div>
    <div class="resumen nota" style="font-size:12.5px;color:#333"></div>
  </div>`;
  const $ = (s) => el.querySelector(s), svg = $(".g");

  // ---------- botones de grupo ----------
  function grupo(sel, ops, get, set) {
    const g = $(sel); g.innerHTML = "";
    ops.forEach(([v, t]) => { const b = document.createElement("button"); b.textContent = t; b.className = get() === v ? "on" : "";
      b.onclick = () => { set(v); grupo(sel, ops, get, set); construirTerminos(); pedir(); }; g.append(b); g.append(" "); });
  }
  grupo(".grp-modo", [["fijos", "Mandos fijos (3×3)"], ["libres", "Mandos libres (4×4)"]], () => modo, (v) => { modo = v; });
  grupo(".grp-zoom", [["cortos", "Cortos períodos"], ["fugoide", "Fugoide"], ["todo", "Todo"]], () => zoom, (v) => { zoom = v; });
  $(".ncons").onchange = (e) => { ncons = e.target.checked; pedir(); };
  el.querySelectorAll(".tb").forEach((b) => b.onclick = () => {
    el.querySelectorAll(".tb").forEach((x) => x.classList.toggle("on", x === b));
    $(".ctl-p").style.display = b.dataset.t === "p" ? "" : "none"; $(".ctl-f").style.display = b.dataset.t === "f" ? "" : "none";
  });

  // ---------- modelo con cambios ----------
  function pEff(s, h) {
    const b = B(), p = Object.assign({}, b, s.p);
    if (h) { for (const k in (h.pm || {})) p[k] *= h.pm[k]; for (const k in (h.pa || {})) p[k] += h.pa[k]; }
    if (ncons) {
      // término de cola de la Fase 2 con lt = Lt0 − x·c evaluado en el propio N0 (lineal en N0, se despeja exacto):
      // N0·(1 + k·St/S) = N0b + 100·k·St·Lt0/(S·c) − 100·kb·Stb·(Lt0b − N0b·c/100)/(S·c),  k = at/aw·(1 − dε/dα)·ηt
      const k = (q) => q.at / q.aw * (1 - q.deda) * q.eta;
      const Tb = 100 * k(b) * b.St * (b.Lt0 - b.N0 / 100 * b.c) / (b.S * b.c);
      const N0t = (b.N0 + 100 * k(p) * p.St * p.Lt0 / (p.S * p.c) - Tb) / (1 + k(p) * p.St / p.S);
      p.N0 = p.N0 + (N0t - b.N0);
    }
    return p;
  }
  function fEff(s, h) { const f = Object.assign({}, s.f); if (h && h.f) for (const k in h.f) f[k] = (f[k] ?? 1) * h.f[k]; return f; }
  function dd(p, f, x) { const d = deriv(p, x); for (const k in f) d[k] *= f[k]; return d; }
  // matriz E⁻¹A (igual que `lambdas`) y raíces arrancando de las del Xcg anterior: converge en pocas iteraciones
  function matM(d) {
    const E = Array.from({ length: 6 }, (_, i) => Array.from({ length: 6 }, (_, j) => (i === j ? 1 : 0)));
    const A = Array.from({ length: 6 }, () => new Array(6).fill(0));
    A[0][0] = -d.CD; A[0][1] = -0.5 * (d.CDa - d.CL); A[0][2] = -d.CL / 2;
    A[1][0] = -d.CL; A[1][1] = -d.CLa / 2; A[1][3] = 1;
    A[2][3] = 1;
    E[3][1] = -d.Cmad; E[3][3] = d.h;
    A[3][1] = d.Cma; A[3][3] = d.Cmqd; A[3][4] = d.Cmde; A[3][5] = d.Cmdd;
    A[4][5] = 1;
    E[5][1] = d.h1; E[5][3] = d.h2 + d.l1; E[5][5] = d.h2;
    A[5][1] = d.Cha; A[5][3] = d.Chqd + d.h1; A[5][4] = d.Chd; A[5][5] = d.Chdd;
    const ix = IDX[modo], sel = (Mx) => ix.map((i) => ix.map((j) => Mx[i][j]));
    return resolver(sel(E), sel(A));
  }
  function raicesW(c, z0) {
    if (!z0 || z0.length !== c.length - 1) return raices(c);
    const n = c.length - 1, ev = (w) => c.reduce((acc, a) => add(mul(acc, w), C(a)), C(0));
    let z = z0.map((w, k) => C(w.r + 1e-6 * (k + 1), w.i - 1e-6 * (k + 1)));
    for (let it = 0; it < 200; it++) {
      let mx = 0;
      z = z.map((zi, i) => {
        let den = C(1); z.forEach((zj, j) => { if (j !== i) den = mul(den, sub(zi, zj)); });
        const dl = dv(ev(zi), den); mx = Math.max(mx, Math.hypot(dl.r, dl.i)); return sub(zi, dl);
      });
      if (mx < 1e-12) break;
    }
    return z.some((w) => !isFinite(w.r) || !isFinite(w.i)) ? raices(c) : z;
  }
  function barrido(p, f) {
    const pts = []; let inest = null, falla = null, prev = null;
    for (let i = 0; i <= 280; i++) {
      const x = 10 + 0.25 * i, d = dd(p, f, x);
      const ls = raicesW(polcar(matM(d)), prev); prev = ls;
      modos(ls, modo).forEach(([n, l]) => {
        const c = carac(n, l, d.tau); pts.push({ x, n, l, c });
        if (l.r > 1e-9 && inest === null) inest = x;
        if (x >= 18.9 && falla === null && n !== "Tercer modo" &&
            ((n === "Fugoide" && !c.ok_s) || ((n === "Corto período" || n === "Segundo modo") && !(c.ok_s && c.ok_T)) || n === "Real"))
          falla = [x, n, c.ok_s ? "T" : "σ"];
      });
    }
    return { pts, inest, falla };
  }

  // ---------- controles ----------
  function filaSlider(cont, key, lab, lo, hi, step, val, onIn, onReset, txt) {
    const r = document.createElement("div"); r.className = "sl"; r.dataset.k = key;
    r.innerHTML = `<label title="doble clic: volver al valor del informe">${lab}</label><input type="range" min="${lo}" max="${hi}" step="${step}"><span class="v"></span>`;
    const inp = r.querySelector("input"); inp.value = val;
    inp.oninput = () => { onIn(parseFloat(inp.value)); r.querySelector(".v").textContent = txt(); pedir(); };
    r.querySelector("label").ondblclick = () => { onReset(); inp.value = val; r.querySelector(".v").textContent = txt(); pedir(); };
    r.querySelector(".v").textContent = txt();
    cont.append(r); return r;
  }
  function construirParametros() {
    const c = $(".ctl-p"); c.innerHTML = "";
    PF.forEach(([k, lab, lo, hi, step, dig]) => {
      const b = B()[k];
      filaSlider(c, k, lab, lo, hi, step, st.p[k] ?? b, (v) => { st.p[k] = v; }, () => { delete st.p[k]; },
        () => { const v = st.p[k] ?? b, pc = 100 * (v - b) / Math.abs(b);
          return (Math.abs(pc) < 0.05 ? "" : (pc > 0 ? "+" : "") + pc.toFixed(0) + " %  ") + v.toFixed(dig); });
    });
  }
  function construirTerminos() {
    const c = $(".ctl-f"); c.innerHTML = `<div class="nota" style="margin-bottom:4px">Cada término se multiplica por un factor (1 = informe; negativo = cambia de signo). Afecta a toda la curva.</div>`;
    TF.filter(([k]) => modo === "libres" || SOLO_FIJOS.has(k)).forEach(([k, sim, desc]) => {
      filaSlider(c, k, `<b>${sim}</b> <span style="color:#777">${desc}</span>`, -1, 3, 0.05, st.f[k] ?? 1,
        (v) => { if (Math.abs(v - 1) < 1e-9) delete st.f[k]; else st.f[k] = v; }, () => { delete st.f[k]; },
        () => "×" + (st.f[k] ?? 1).toFixed(2));
    });
  }
  function marcar() {
    el.querySelectorAll(".sl").forEach((r) => { const k = r.dataset.k; r.classList.toggle("mod", (k in st.p) || (k in st.f)); });
  }
  construirParametros(); construirTerminos();
  const xs = $(".xs"); xs.value = xsel;
  xs.oninput = () => { xsel = parseFloat(xs.value); pedir(); };
  model.on("change:xcg", () => { xsel = model.get("xcg"); xs.value = xsel; pedir(); });
  $(".b-ref").onclick = () => { if (hid) return; ref = clone(st); pedir(); };
  $(".b-reset").onclick = () => { st = { p: {}, f: {} }; construirParametros(); construirTerminos(); pedir(); };

  // ---------- adivinanza ----------
  const qz = $(".quiz");
  $(".b-quiz").onclick = () => {
    const ops = QUIZ.filter((q) => modo === "libres" || !q.lib);
    const ok = ops[Math.floor(Math.random() * ops.length)];
    ref = clone(st); hid = ok;
    const mezc = ops.slice().sort(() => Math.random() - 0.5);
    qz.style.display = "";
    qz.innerHTML = `<b>Cambió una sola cosa, oculta.</b> La curva gris es el antes y la de color el después. ¿Qué cambió?<br>
      <div class="fila" style="margin-top:6px"><select>${mezc.map((q) => `<option>${q.lab}</option>`).join("")}</select>
      <button class="q-r">Responder</button><button class="q-f">Terminar</button></div><div class="q-res" style="margin-top:6px"></div>`;
    qz.querySelector(".q-r").onclick = () => {
      const elegido = qz.querySelector("select").value, bien = elegido === ok.lab;
      qz.querySelector(".q-res").innerHTML = `<b style="color:${bien ? "#147a68" : "#c0392b"}">${bien ? "Correcto." : "No. Era: " + ok.lab + "."}</b> ${ok.ex}`;
    };
    qz.querySelector(".q-f").onclick = () => { hid = null; qz.style.display = "none"; pedir(); };
    pedir();
  };

  // ---------- dibujo ----------
  function pedir() { if (pend) return; pend = true; requestAnimationFrame(() => { pend = false; dibujar(); }); }
  function panel(x0, y0, w, h, xd, yd, tit, xl, yl, ticksX, ticksY) {
    const X = (v) => x0 + (v - xd[0]) / (xd[1] - xd[0]) * w, Y = (v) => y0 + h - (v - yd[0]) / (yd[1] - yd[0]) * h;
    let o = `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="4" fill="#fbfbfc" stroke="#d6dade"/>`;
    ticksX.forEach((t) => { o += `<line x1="${X(t)}" y1="${y0}" x2="${X(t)}" y2="${y0 + h}" stroke="#eef0f2"/><text x="${X(t)}" y="${y0 + h + 13}" font-size="10.5" text-anchor="middle" fill="#666">${t}</text>`; });
    ticksY.forEach((t) => { o += `<line x1="${x0}" y1="${Y(t)}" x2="${x0 + w}" y2="${Y(t)}" stroke="#eef0f2"/><text x="${x0 - 4}" y="${Y(t) + 3.5}" font-size="10.5" text-anchor="end" fill="#666">${t}</text>`; });
    o += `<text x="${x0}" y="${y0 - 6}" font-size="12" font-weight="bold" fill="#333">${tit}</text>`;
    o += `<text x="${x0 + w}" y="${y0 + h + 26}" font-size="11" text-anchor="end" fill="#555">${xl}</text>`;
    o += `<text x="${x0 + 4}" y="${y0 + 12}" font-size="11" fill="#555">${yl}</text>`;
    return { o, X, Y, en: (a, b) => a >= xd[0] && a <= xd[1] && b >= yd[0] && b <= yd[1] };
  }
  const tk = (d, n) => { const s = (d[1] - d[0]) / n, p = Math.pow(10, Math.floor(Math.log10(s))), m = [1, 2, 2.5, 5, 10].find((q) => q * p >= s) * p;
    const out = []; for (let v = Math.ceil(d[0] / m) * m; v <= d[1] + 1e-9; v += m) out.push(+v.toPrecision(6)); return out; };

  function dibujar() {
    const pC = pEff(st, hid), fC = fEff(st, hid);
    const key = JSON.stringify([ref, modo, ncons, B()]);
    if (refCache.key !== key) refCache = { key, res: barrido(pEff(ref, null), fEff(ref, null)) };
    const R = refCache.res, A = barrido(pC, fC), z = ZOOM[zoom];
    marcar();
    let o = "";
    // ---- plano complejo ----
    const pl = panel(46, 22, 500, 250, z.s, z.y, "Curva de raíces en el plano complejo (t/τ)", "σ (parte real)", "ξ", tk(z.s, 8), tk(z.y, 5));
    o += pl.o;
    if (z.s[1] > 0) o += `<rect x="${pl.X(0)}" y="22" width="${546 - pl.X(0)}" height="250" fill="#c0392b" opacity="0.08"/>`;
    o += `<line x1="${pl.X(0)}" y1="22" x2="${pl.X(0)}" y2="272" stroke="#888"/>`;
    z.sl.forEach((s) => { if (s > z.s[0]) o += `<line x1="${pl.X(s)}" y1="22" x2="${pl.X(s)}" y2="272" stroke="#b7950b" stroke-dasharray="5,3"/>`; });
    R.pts.forEach((q) => { if (pl.en(q.l.r, Math.abs(q.l.i))) o += `<circle cx="${pl.X(q.l.r)}" cy="${pl.Y(Math.abs(q.l.i))}" r="1.9" fill="#b9bfc6"/>`; });
    A.pts.forEach((q) => { if (pl.en(q.l.r, Math.abs(q.l.i))) o += `<circle cx="${pl.X(q.l.r)}" cy="${pl.Y(Math.abs(q.l.i))}" r="2.1" fill="${COL[q.n] || "#555"}"/>`; });
    A.pts.forEach((q) => { if ([20, 40, 60].includes(q.x) && pl.en(q.l.r, Math.abs(q.l.i)))
      o += `<text x="${pl.X(q.l.r) + 5}" y="${pl.Y(Math.abs(q.l.i)) - 4}" font-size="10" fill="#444">${q.x}%</text>`; });
    const xr = Math.round(xsel * 4) / 4;
    R.pts.filter((q) => q.x === xr).forEach((q) => { if (pl.en(q.l.r, Math.abs(q.l.i))) o += `<circle cx="${pl.X(q.l.r)}" cy="${pl.Y(Math.abs(q.l.i))}" r="6" fill="none" stroke="#7d8791" stroke-width="2"/>`; });
    A.pts.filter((q) => q.x === xr).forEach((q) => { if (pl.en(q.l.r, Math.abs(q.l.i))) o += `<circle cx="${pl.X(q.l.r)}" cy="${pl.Y(Math.abs(q.l.i))}" r="5.5" fill="${COL[q.n] || "#555"}" stroke="#000" stroke-width="0.8"/>`; });
    // ---- σ(Xcg) y T(Xcg) ----
    const graf = (y0, campo, yd, lineas, tit) => {
      const g = panel(46, y0, 500, 95, [10, 80], yd, tit, "Xcg [% CAM]", "", tk([10, 80], 7), tk(yd, 4));
      let s = g.o + `<rect x="${g.X(18.9)}" y="${y0}" width="${g.X(62.1) - g.X(18.9)}" height="95" fill="#888" opacity="0.09"/>`;
      lineas.forEach((v) => { if (v >= yd[0] && v <= yd[1]) s += `<line x1="46" y1="${g.Y(v)}" x2="546" y2="${g.Y(v)}" stroke="#b7950b" stroke-dasharray="5,3"/>`; });
      if (yd[0] < 0 && yd[1] > 0) s += `<line x1="46" y1="${g.Y(0)}" x2="546" y2="${g.Y(0)}" stroke="#888"/>`;
      s += `<line x1="${g.X(xsel)}" y1="${y0}" x2="${g.X(xsel)}" y2="${y0 + 95}" stroke="#e67e22" stroke-width="1.5"/>`;
      const v = (q) => campo === "s" ? q.l.r : q.c.T;
      R.pts.forEach((q) => { const y = v(q); if (isFinite(y) && g.en(q.x, y)) s += `<circle cx="${g.X(q.x)}" cy="${g.Y(y)}" r="1.6" fill="#b9bfc6"/>`; });
      A.pts.forEach((q) => { const y = v(q); if (isFinite(y) && g.en(q.x, y)) s += `<circle cx="${g.X(q.x)}" cy="${g.Y(y)}" r="1.8" fill="${COL[q.n] || "#555"}"/>`; });
      return s;
    };
    o += graf(318, "s", z.sy, z.sl, "σ en función del Xcg (franja gris: rango de CG de la estática)");
    o += graf(450, "T", z.T, z.Tl, "Período T [s] en función del Xcg");
    // leyenda
    const ley = modo === "fijos" ? ["Fugoide", "Corto período", "Real"] : ["Fugoide", "Segundo modo", "Tercer modo", "Real"];
    let lx = 46; ley.forEach((n) => { o += `<circle cx="${lx + 5}" cy="${582}" r="4.5" fill="${COL[n]}"/><text x="${lx + 13}" y="${586}" font-size="11.5" fill="#333">${n}</text>`; lx += 13 + n.length * 6.6 + 16; });
    o += `<circle cx="${lx + 5}" cy="582" r="4.5" fill="#b9bfc6"/><text x="${lx + 13}" y="586" font-size="11.5" fill="#333">referencia</text>`;
    svg.setAttribute("viewBox", "0 0 560 596"); svg.innerHTML = o;

    // ---- matriz ----
    const dC = dd(pC, fC, xsel), dR = dd(pEff(ref, null), fEff(ref, null), xsel);
    const t = (k) => { const v = dC[k], r = dR[k], pc = Math.abs(r) > 1e-15 ? 100 * (v - r) / Math.abs(r) : 0; const [fi, bo] = mezcla(Math.abs(pc) < 0.05 ? 0 : pc);
      const sim = (TF.find((q) => q[0] === k) || [k, k])[1];
      return `<span class="t" data-k="${k}" style="background:${fi};border-color:${bo}" title="${sim} = ${fmt(v)} (ref. ${fmt(r)})">${sim}<sub>${fmt(v)}</sub></span>`; };
    const L = "λ", libres = modo === "libres";
    const filas = [
      ["X", [`${L} + ${t("CD")}`, `½(${t("CDa")} − ${t("CL")})`, `${t("CL")}/2`].concat(libres ? ["0"] : [])],
      ["Z", [`${t("CL")}`, `${L} + ½${t("CLa")}`, `−${L}`].concat(libres ? ["0"] : [])],
      ["M", [`0`, `${t("Cma")} + ${t("Cmad")}·${L}`, `${t("Cmqd")}·${L} − ${t("h")}·${L}²`].concat(libres ? [`${t("Cmde")} + ${t("Cmdd")}·${L}`] : [])],
    ];
    if (libres) filas.push(["Ch", [`0`, `${t("Cha")} − ${t("h1")}·${L}`, `(${t("Chqd")} + ${t("h1")})·${L} − (${t("h2")} + ${t("l1")})·${L}²`, `${t("Chd")} + ${t("Chdd")}·${L} − ${t("h2")}·${L}²`]]);
    const cols = ["u", "α", "θ"].concat(libres ? ["δe"] : []);
    $(".tit-mat").textContent = libres ? "Determinante a mandos libres (4×4) = 0" : "Determinante a mandos fijos (3×3) = 0";
    $(".xv").textContent = xsel.toFixed(1) + " %";
    $(".mat").innerHTML = `<table class="mat"><tr><th></th>${cols.map((c) => `<th>${c}</th>`).join("")}</tr>` +
      filas.map(([n, cs]) => `<tr><th>${n}</th>${cs.map((c) => `<td>${c}</td>`).join("")}</tr>`).join("") + `</table>` +
      `<div class="nota">λ en t/τ (τ = ${dC.tau.toFixed(2)} s). Color: cuánto cambió el término respecto de la referencia (azul sube, terracota baja). Clic en un término para ir a su factor.</div>`;
    el.querySelectorAll(".mat .t").forEach((s) => s.onclick = () => {
      el.querySelector('.tb[data-t="f"]').click();
      const r = el.querySelector(`.ctl-f .sl[data-k="${s.dataset.k}"]`);
      if (r) { r.scrollIntoView({ block: "nearest" }); r.classList.add("flash"); setTimeout(() => r.classList.remove("flash"), 900); }
    });
    // polinomio característico (mandos fijos)
    if (!libres) {
      const ix = [0, 1, 2, 3];
      const E = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, -dC.Cmad, 0, dC.h]];
      const Am = [[-dC.CD, -0.5 * (dC.CDa - dC.CL), -dC.CL / 2, 0], [-dC.CL, -dC.CLa / 2, 0, 1], [0, 0, 0, 1], [0, dC.Cma, 0, dC.Cmqd]];
      const c = polcar(resolver(E, Am)), Rh = c[1] * c[2] * c[3] - c[3] * c[3] - c[1] * c[1] * c[4];
      $(".pol").innerHTML = `Ecuación característica (normalizada): λ⁴ + ${fmt(c[1])} λ³ + ${fmt(c[2])} λ² + ${fmt(c[3])} λ + ${fmt(c[4])} = 0.
        Routh: todos los coeficientes ${c.slice(1).every((v) => v > 0) ? "positivos" : "<b>no todos positivos</b>"}; R = BCD − AD² − B²E = <b style="color:${Rh > 0 ? "#147a68" : "#c0392b"}">${fmt(Rh)}</b> (${Rh > 0 ? "> 0, estable" : "≤ 0, inestable"}). El término independiente es proporcional a −Cmα.`;
    } else $(".pol").innerHTML = "";
    // tabla de raíces en xsel
    const enX = (res) => res.pts.filter((q) => q.x === xr);
    const ra = enX(A), rr = enX(R);
    $(".rts").innerHTML = `<table class="rt"><tr><th style="text-align:left">modo (Xcg ${xr.toFixed(1)} %)</th><th>λ ahora</th><th>T [s] ahora</th><th>ref.</th><th>ζ ahora</th><th>ref.</th></tr>` +
      ra.map((q, i) => { const r = rr.find((w) => w.n === q.n) || rr[i] || null;
        const T = (c) => isFinite(c.T) ? c.T.toFixed(2) : "no osc.";
        return `<tr><td style="text-align:left;color:${COL[q.n] || "#333"};font-weight:bold">${q.n}</td><td>${q.l.r.toFixed(3)} ± ${Math.abs(q.l.i).toFixed(3)}i</td><td>${T(q.c)}</td><td style="color:#888">${r ? T(r.c) : "—"}</td><td>${q.c.z.toFixed(3)}</td><td style="color:#888">${r ? r.c.z.toFixed(3) : "—"}</td></tr>`; }).join("") + `</table>`;
    // resumen
    const f = (res) => res.inest === null ? "no aparece" : res.inest.toFixed(1) + " %";
    const g = (res) => res.falla === null ? "ninguno en el barrido" : `${res.falla[1]} (${res.falla[2]}) desde ${res.falla[0].toFixed(1)} %`;
    $(".resumen").innerHTML = `<b>Divergencia</b> (raíz con σ > 0): ahora ${f(A)} · referencia ${f(R)}. N0 efectivo: ${pC.N0.toFixed(1)} %.<br>` +
      `<b>Primer incumplimiento de la cátedra</b> (desde 18,9 %, sin T del fugoide ni el tercer modo): ahora ${g(A)} · referencia ${g(R)}.`;
  }
  dibujar();
}
export default { render };
'''
        base = _tl.Dict({}).tag(sync=True)
        xcg = _tl.Float(40.5).tag(sync=True)

    lab_widget = _LabRaices(base={k: float(v) for k, v in BASE.items() if k != "xcg"}, xcg=40.5)
    lab_ui = mo.ui.anywidget(lab_widget)
    return lab_ui, lab_widget


@app.cell(hide_code=True)
def _(X, lab_widget):
    lab_widget.xcg = float(X)   # el Xcg del panel lateral marca la curva del laboratorio
    return


@app.cell(hide_code=True)
def _(lab_ui, mo):
    mo.vstack([
        mo.md(r"""
    ### 3.1 Laboratorio: qué le cambia a la curva de raíces

    Para la pregunta tipo *"la curva de raíces pasó de esto a esto: ¿qué cambió?"*. Arranca del avión del informe
    (no depende del panel de la sección 2). Cambiá un **parámetro del avión** o un **término de la matriz**, y la curva
    de color se separa de la gris (la referencia). Con **Fijar lo actual como referencia** comparás dos estados cualesquiera.
    **Adivinar qué cambió** cambia una sola cosa a escondidas para que practiques la lectura.

    Cómo leerla, en una línea:
    - lo que mueve el **punto de divergencia** (dónde una raíz cruza a σ > 0) toca la **rigidez** Cmα: N0, la cola, el downwash;
    - lo que mueve **σ sin mover la divergencia** es **amortiguamiento** (Cmθ̇, Cmα̇) o **inercia** (h);
    - lo que mueve **solo el fugoide** es **CD, CL y V**.

    Con "N0 se mueve con la cola" activado, cambiar St, Lt0, at, aw o dε/dα corre N0 con el término de cola de la Fase 2
    (aproximado). Si lo desactivás, N0 queda fijo como en el informe y solo cambian los amortiguamientos.
        """),
        lab_ui,
    ], gap=0.6)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Las aproximaciones: qué derivativa mueve cada modo

    ### Corto período (u = 0, ecuaciones Z y M)
    Arrastrá Cmα y mirá que **σ no se mueve**: la rigidez solo cambia la frecuencia. El amortiguamiento lo dan Cmθ̇, Cmα̇ y CLα.
    """)
    return


@app.cell(hide_code=True)
def _(TangleLatex, mo):
    _c = lambda l, d: {"light": l, "dark": d}
    aprox_cp = mo.ui.anywidget(
        TangleLatex(
            latex=(
                r"\htmlData{tip=lam}{\lambda}^2 + \Big(\underbrace{\htmlData{tip=cla2}{\tfrac{4{,}148}{2}} - \tfrac{\tangle{Cmq} + \tangle{Cmad}}{\tangle{h}}}_{\htmlData{tip=sig2}{-2\sigma}}\Big)\lambda"
                r" \;-\; \underbrace{\frac{\note{rig}{\tangle{Cma}} + \tfrac{4{,}148}{2}\,C_{m\dot\theta}}{h}}_{\htmlData{tip=w2}{\omega^2}} = 0"
            ),
            parameters={
                "Cma": {"value": -1.283, "min_value": -4, "max_value": 0.5, "step": 0.01, "digits": 3, "color": _c("#c0392b", "#ff8a7a")},
                "Cmq": {"display": "symbol", "symbol": r"C_{m\dot\theta}", "value": -0.0701, "min_value": -0.4, "max_value": 0.05, "step": 0.001, "digits": 4, "color": _c("#8e44ad", "#c39bd3")},
                "Cmad": {"display": "symbol", "symbol": r"C_{m\dot\alpha}", "value": -0.0059, "min_value": -0.1, "max_value": 0.02, "step": 0.0005, "digits": 4, "color": _c("#8e44ad", "#c39bd3")},
                "h": {"display": "symbol", "symbol": "h", "value": 0.0203, "min_value": 0.005, "max_value": 0.08, "step": 0.0005, "digits": 4, "color": _c("#147a68", "#5ed5bd")},
            },
            notes={"rig": "**rigidez** (estabilidad estática): solo mueve la frecuencia"},
            tips={
                "lam": "<b>λ</b>: raíz del corto período, en t/τ. Aproximación con u = 0 (ecuaciones Z y M).",
                "Cma": "<b>Cmα</b>, arrastrable: la rigidez. Solo mueve la frecuencia (ω²), no el amortiguamiento. Informe: −1,283.",
                "Cmq": "<b>Cmθ̇</b>, arrastrable: amortiguamiento en cabeceo. Está en el término de λ, o sea en σ. Informe: −0,0701.",
                "Cmad": "<b>Cmα̇</b>, arrastrable: amortiguamiento por el retardo del downwash. Se suma con Cmθ̇. Informe: −0,0059.",
                "h": "<b>h</b>, arrastrable: inercia en cabeceo. Divide a todo: más inercia, corto período más lento y menos amortiguado. Informe: 0,0203.",
                "cla2": "<b>CLα/2 = 4,148/2</b>: el amortiguamiento que aporta la sustentación (viene de la ecuación Z).",
                "sig2": "<b>−2σ</b>: el coeficiente de λ es menos dos veces la parte real. Cuanto más grande, más amortiguado.",
                "w2": "<b>ωn²</b>: frecuencia natural al cuadrado, en t/τ. Es resorte sobre masa: rigidez sobre inercia.",
            },
            reveal_all_on_drag=False,
            theme="light",
        )
    )
    return (aprox_cp,)


@app.cell(hide_code=True)
def _(ObservablePlot, aprox_cp, math, mo, np):
    _v = aprox_cp.values
    _B = 4.1482 / 2 - (_v["Cmq"] + _v["Cmad"]) / _v["h"]
    _C = -(_v["Cma"] + 4.1482 / 2 * _v["Cmq"]) / _v["h"]
    _r = np.roots([1, _B, _C])
    _tau = 4.3986
    _txt = ", ".join(f"{z.real:.3f} {'+' if z.imag >= 0 else '−'} {abs(z.imag):.3f} i" for z in _r)
    if abs(_r[0].imag) > 1e-9:
        _T = 2 * math.pi * _tau / abs(_r[0].imag)
        _info = f"σ = −B/2 = **{-_B/2:.3f}**, T = **{_T:.2f} s** (cuártica completa del informe: −2,912 ± 7,860i, T = 3,52 s)"
    else:
        _info = "Raíces **reales**: el corto período dejó de oscilar" + (" y una es **positiva: divergencia** (Cmα demasiado chico o positivo)." if max(z.real for z in _r) > 0 else ".")
    _t = np.linspace(0, 6, 400)
    _M = np.array([[0, 1], [-_C, -_B]])
    _w, _V = np.linalg.eig(_M)
    _c = np.linalg.solve(_V, np.array([8.88, 0.0]))
    _y = np.real(_V @ (_c[:, None] * np.exp(np.clip(np.outer(_w, _t / _tau), -700, 50))))[0]
    _p = ObservablePlot(
        """Plot.plot({ y: {grid: true, label: "α [°]", domain: [-10, 12]}, x: {label: "t [s]"},
           marks: [Plot.ruleY([0]), Plot.line(d, {x: "t", y: "y", stroke: "#246bce", strokeWidth: 2, clip: true})] })""",
        variables={"d": [{"t": float(a), "y": float(b)} for a, b in zip(_t, _y)]}, width=460, height=200,
    )
    mo.vstack([aprox_cp, mo.md(f"Raíces: {_txt}  \n{_info}"), _p], gap=0.5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Fugoide (Lanchester: α = 0, ecuaciones X y Z)
    $\lambda^2 + C_D\lambda + \tfrac{C_L^2}{2} = 0$. El período depende solo de la velocidad y el amortiguamiento de la relación CD/CL.
    Fijate que **no aparece ninguna derivativa de momento**: mover el CG casi no cambia el fugoide.
    """)
    return


@app.cell(hide_code=True)
def _(TangleLatex, mo):
    _c = lambda l, d: {"light": l, "dark": d}
    lanchester = mo.ui.anywidget(
        TangleLatex(
            latex=(
                r"\htmlData{tip=T}{T} \approx \pi\sqrt{2}\,\frac{\tangle{V}}{\htmlData{tip=g}{g}}\qquad"
                r"\htmlData{tip=z}{\zeta} \approx \frac{\tangle{CD}}{\sqrt{2}\,\htmlData{tip=CL}{C_L}}"
            ),
            parameters={
                "V": {"value": 128, "min_value": 40, "max_value": 250, "step": 1, "digits": 0, "color": _c("#246bce", "#75a7ff")},
                "CD": {"value": 0.0453, "min_value": 0.01, "max_value": 0.15, "step": 0.0005, "digits": 4, "color": _c("#b45b1b", "#ffad66")},
            },
            tips={
                "T": "<b>T</b>: período del fugoide. Lanchester: α constante, intercambio de energía cinética y potencial a sustentación casi constante.",
                "V": "<b>V</b>, arrastrable: velocidad de crucero. El período del fugoide depende solo de ella. Informe: 128 m/s.",
                "g": "<b>g</b> = 9,81 m/s².",
                "z": "<b>ζ</b>: amortiguamiento relativo del fugoide.",
                "CD": "<b>CD</b>, arrastrable: resistencia total en el equilibrio. Con CL fija cuánto se amortigua el fugoide. Informe: 0,0453.",
                "CL": "<b>CL</b>: sustentación de equilibrio (0,674). Un avión más eficiente (CD/CL menor) tiene un fugoide menos amortiguado.",
            },
            theme="light",
        )
    )
    return (lanchester,)


@app.cell(hide_code=True)
def _(lanchester, math, mo):
    _V, _CD = lanchester.values["V"], lanchester.values["CD"]
    _CL = 2 * 18037.5 * 9.81 / (0.548761 * _V**2 * 58.38)
    _T = math.pi * math.sqrt(2) * _V / 9.81
    _z = _CD / (math.sqrt(2) * _CL)
    _extra = []
    _extra.append(f"T = **{_T:.1f} s** " + ("(cumple: menor a 25 s)" if _T < 25 else "(**no cumple**: mayor a 25 s)"))
    _extra.append(f"CL = {_CL:.3f} → ζ = **{_z:.4f}**")
    if _CL > 1.6:
        _extra.append(f"**Atención:** a {_V:.0f} m/s el CL necesario ({_CL:.2f}) supera CLmax = 1,6: **en pérdida**. Para T < 25 s habría que volar a menos de 55 m/s, debajo de Vs ≈ 83 m/s.")
    mo.vstack([lanchester, mo.md("  \n".join(_extra) + "  \n(Exacto del informe a 128 m/s: T = 61,2 s, ζ = 0,041.)")], gap=0.5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ---
    ### Para probar (y entender)
    - **Atrasá el Xcg** hasta 55, 62 y 72 %. El corto período baja en el plano (T crece) y en 71,4 % aparece una raíz real positiva.
    - Poné **Cmθ̇ × 0** y **Cmα̇ × 0**: el corto período se acerca mucho al eje imaginario (casi sin amortiguamiento).
    - **Subí la velocidad**: el período del fugoide crece casi lineal con V. Bajala hasta la pérdida: nunca baja de 25 s.
    - **Subí CD0**: el fugoide se amortigua más (se aleja del eje). El corto período casi no se entera.
    - En **mandos libres**, llevá **Xe a negativo** (contrapeso delante de la charnela): el pico inicial del elevador cambia de signo.
    - Pasá a **mandos libres con V = cte** y mirá θ a largo plazo: se queda clavado (raíz nula).
    """)
    return


@app.cell(hide_code=True)
def _(P, derivativas, mo, modos, np, sistema):
    _d = derivativas(P)
    _M, _i, _ = sistema(P, "fijos")
    _ms = dict(modos(np.linalg.eigvals(_M), "fijos"))
    _cp, _fu = _ms.get("Corto período"), _ms.get("Fugoide")

    def _fila(nombre, lam):
        if lam is None:
            return f"| {nombre} | — | | | | |"
        s, x, t = lam.real, abs(lam.imag), _d["tau"]
        return (f"| {nombre} | {s:.3f} ± {x:.3f}i | T = 2π·{t:.2f}/{x:.3f} = **{2 * np.pi * t / x:.2f} s** "
                f"| t½ = 0,693·{t:.2f}/{abs(s):.3f} = **{0.693 * t / abs(s):.2f} s** | ζ = {-s / abs(lam):.3f} | ωn = {abs(lam) / t:.3f} rad/s |")

    _mue = P["me"] / (P["rho"] * P["Se"] * P["ce"])
    mo.md(rf"""
    ---
    ### 4.1 Los números de la Fase 6: de dónde sale cada uno

    Las ecuaciones de fuerza se dividen por **ρ·S·V²** y la de momento por **½ρV²·S·c**; el tiempo se mide en unidades de **τ**.
    Así todo queda en coeficientes de orden 1 y en tres escalas: masa (μ), tiempo (τ) e inercia (h). Valores con el avión de la sección 2.

    | Número | Valor | Fórmula | Qué representa |
    |---|---|---|---|
    | **μ** | {_d['mu']:.1f} | m/(ρ·S·c) | Masa del avión frente a la masa de aire de una "caja" S·c. Divide a todos los amortiguamientos |
    | **τ** | {_d['tau']:.2f} s | m/(ρ·S·V) = μ·c/V | Tiempo en barrer una masa de aire igual a la propia. En un τ recorre μ cuerdas: V·τ = {P['V'] * _d['tau']:.0f} m = μ·c |
    | **h** | {_d['h']:.4f} | 2·(kyy/c)²/μ | Iyy = m·kyy² pasado a unidades de τ: la "masa" del resorte en cabeceo |
    | **CL, CL/2** | {_d['CL']:.3f}, {_d['CL'] / 2:.3f} | 2W/(ρV²S) | Sustentación de equilibrio. W/(ρSV²) = CL/2 es el peso en la ecuación X |
    | **CD, CDα** | {_d['CD']:.4f}, {_d['CDa']:.4f} | CD0 + K·CL², 2K·CL·CLα | Resistencia total en el equilibrio y su variación con α (solo la inducida) |
    | **u, α, θ, δe** | — | ΔV/V; rad | Perturbaciones respecto del equilibrio, no valores absolutos. La ráfaga entra como Δα0 = arctan(wg/V) |
    | **Cmθ̇** | {_d['Cmqd']:.4f} | Cmq/(2μ) | De libro, por q·c/2V: Cmq = {_d['Cmqd'] * 2 * _d['mu']:.1f}. Se divide por 2μ porque q·c/2V = θ'/(2μ) |
    | **Cmα̇** | {_d['Cmad']:.4f} | Cmα̇ libro/(2μ) | De libro: {_d['Cmad'] * 2 * _d['mu']:.2f} |
    | **μe** | {_mue:.2f} | me/(ρ·Se·ce) | Lo mismo que μ, para el elevador |
    | **h1, l1, h2** | {_d['h1']:.5f}, {_d['l1']:.6f}, {_d['h2']:.6f} | 2μe·Xe/(μc), h1·lt/(μc), 2μe·ke²/(μ²c²) | Acoples inerciales e inercia del elevador (ver 4.2) |
    | **Chθ̇** | {_d['Chqd']:.5f} | Chαt·lt/(μ·c) | La rotación vista por la charnela: Δαt = θ'·lt/(μc) |

    **De λ a segundos.** Las raíces están en 1/t̂ (t̂ = t/τ): la respuesta es e^(σt/τ)·cos(ξt/τ), así que todo lo que tiene unidades se divide por τ. ζ no, porque es un cociente de la misma raíz.

    | Modo (fijos) | λ = σ ± iξ | Período | Mitad de amplitud | ζ | ωn |
    |---|---|---|---|---|---|
    {_fila('Corto período', _cp)}
    {_fila('Fugoide', _fu)}

    **Ojo con los límites de la cátedra:** σ ≤ −0,5 y σ ≤ −0,01 están **en t/τ**. En segundos, con τ = {_d['tau']:.2f} s, exigen
    t½ ≤ {0.693 * _d['tau'] / 0.5:.1f} s en los cortos períodos y t½ ≤ {0.693 * _d['tau'] / 0.01:.0f} s en el fugoide. Los límites de período sí están en segundos.

    **Dos chequeos que cierran:** el fugoide en t/τ es λ² + CD·λ + CL²/2 = 0 → ξ ≈ CL/√2 = {_d['CL'] / np.sqrt(2):.3f}, y en segundos T = π√2·V/g = {np.pi * np.sqrt(2) * P['V'] / 9.81:.0f} s.
    El corto período es resorte sobre masa: ωn² ≈ −(Cmα + CLα·Cmθ̇/2)/h = {-(_d['Cma'] + _d['CLa'] * _d['Cmqd'] / 2) / _d['h']:.1f} (en t/τ).
    """)
    return


@app.cell(hide_code=True)
def _(cg_widget, mo):
    # Escenas de cada derivativa: dibujos y animación en el navegador; los números salen del mismo modelo JS
    # que el slider del CG (las fórmulas de `derivativas`).
    import anywidget as _aw
    import traitlets as _tl

    _ALG = str(cg_widget._esm).split("function render")[0]

    class _Derivativas(_aw.AnyWidget):
        _esm = _ALG + r'''
// ================= Cómo nace cada derivativa (escenas animadas) =================
const RD = Math.PI / 180;
const rot = (x, y, a) => { const c = Math.cos(a), s = Math.sin(a); return [x * c - y * s, x * s + y * c]; };
const f3 = (v, n = 4) => { if (!isFinite(v)) return "—"; const a = Math.abs(v); return a >= 100 ? v.toFixed(1) : a >= 1 ? v.toFixed(3) : a >= 0.001 ? v.toFixed(n) : v.toExponential(2); };
const CO = { aire: "#5d7fa3", fuerza: "#c0392b", fuerza2: "#147a68", vel: "#e67e22", mom: "#3d4652", iner: "#8e44ad", gris: "#9aa3ad" };

function flecha(x1, y1, x2, y2, col, w = 2.2, cab = 7, extra = "") {
  const L = Math.hypot(x2 - x1, y2 - y1); if (L < 1.5) return "";
  const ux = (x2 - x1) / L, uy = (y2 - y1) / L, c = Math.min(cab, L * 0.6);
  const bx = x2 - ux * c, by = y2 - uy * c, px = -uy * c * 0.5, py = ux * c * 0.5;
  return `<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${bx.toFixed(1)}" y2="${by.toFixed(1)}" stroke="${col}" stroke-width="${w}" ${extra}/>` +
    `<path d="M${x2.toFixed(1)},${y2.toFixed(1)} L${(bx + px).toFixed(1)},${(by + py).toFixed(1)} L${(bx - px).toFixed(1)},${(by - py).toFixed(1)} Z" fill="${col}"/>`;
}
// momento alrededor de un punto: signo > 0 = nariz arriba (horario en pantalla). mag en [0, 1]
function arco(cx, cy, r, signo, mag, col = CO.mom, etiqueta = "") {
  if (Math.abs(mag) < 0.02) return "";
  const sw = (35 + 150 * Math.min(1, Math.abs(mag))) * RD, a0 = -90 * RD - sw / 2, s = signo > 0 ? 1 : -1;
  const p0 = [cx + r * Math.cos(a0), cy + r * Math.sin(a0)], a1 = a0 + sw, p1 = [cx + r * Math.cos(a1), cy + r * Math.sin(a1)];
  const [ini, fin, ang] = s > 0 ? [p0, p1, a1] : [p1, p0, a0];
  const tx = s > 0 ? -Math.sin(ang) : Math.sin(ang), ty = s > 0 ? Math.cos(ang) : -Math.cos(ang);
  const w = 2.6, c = 8, bx = fin[0] - tx * c, by = fin[1] - ty * c;
  return `<path d="M${ini[0].toFixed(1)},${ini[1].toFixed(1)} A${r},${r} 0 ${sw > Math.PI ? 1 : 0} ${s > 0 ? 1 : 0} ${fin[0].toFixed(1)},${fin[1].toFixed(1)}" fill="none" stroke="${col}" stroke-width="${w}"/>` +
    `<path d="M${fin[0].toFixed(1)},${fin[1].toFixed(1)} L${(bx - ty * 4.5).toFixed(1)},${(by + tx * 4.5).toFixed(1)} L${(bx + ty * 4.5).toFixed(1)},${(by - tx * 4.5).toFixed(1)} Z" fill="${col}"/>` +
    (etiqueta ? `<text x="${cx}" y="${cy - r - 8}" font-size="11.5" text-anchor="middle" fill="${col}" font-weight="bold">${etiqueta}</text>` : "");
}
const txt = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.fs || 12}" fill="${o.col || "#333"}" text-anchor="${o.anc || "start"}" font-weight="${o.b ? "bold" : "normal"}">${s}</text>`;
function viento(x, y0, y1, n = 3, col = CO.aire) { let o = ""; for (let i = 0; i < n; i++) { const y = y0 + (y1 - y0) * i / Math.max(1, n - 1); o += flecha(x, y, x + 46, y, col, 1.6, 6); } return o + txt(x, y0 - 8, "V", { col }); }

// avión de costado (nariz a la izquierda, el aire viene de la izquierda). th > 0: nariz arriba
function avion(cx, cy, sc, th) {
  const P = (x, y) => { const [a, b] = rot(x * sc, y * sc, th); return [cx + a, cy + b]; };
  const path = (pts) => "M" + pts.map((q) => P(q[0], q[1]).map((v) => v.toFixed(1)).join(",")).join(" L") + " Z";
  const fus = [[-175, 2], [-168, -9], [-150, -16], [-90, -19], [120, -16], [215, -10], [250, -14], [262, -12], [262, -4], [200, 6], [120, 13], [-90, 14], [-150, 12], [-168, 8]];
  const deriva = [[205, -10], [228, -58], [246, -58], [255, -12]];
  const ala = [[-40, -19], [-28, -23], [10, -22], [40, -19], [10, -17], [-28, -17]];
  const cola = [[222, -14], [232, -17], [258, -15], [268, -14], [258, -12], [232, -12]];
  let o = `<path d="${path(fus)}" fill="#eef1f4" stroke="#5d6d7e" stroke-width="1.3"/>`;
  o += `<path d="${path(deriva)}" fill="#e3e8ed" stroke="#5d6d7e" stroke-width="1.1"/>`;
  o += `<path d="${path(ala)}" fill="#cfd8e1" stroke="#5d6d7e" stroke-width="1.1"/>`;
  o += `<path d="${path(cola)}" fill="#cfd8e1" stroke="#5d6d7e" stroke-width="1.1"/>`;
  const [gx, gy] = P(0, 0);
  o += `<circle cx="${gx}" cy="${gy}" r="6" fill="#fff" stroke="#000"/><path d="M${gx - 6},${gy} A6,6 0 0 1 ${gx},${gy - 6} L${gx},${gy} Z M${gx + 6},${gy} A6,6 0 0 1 ${gx},${gy + 6} L${gx},${gy} Z" fill="#000"/>`;
  return { o, P, ala: P(-10, -20), cola: P(245, -14), charnela: P(258, -14) };
}

// perfil de la cola con elevador. Cuerda 0..1, cuarto de cuerda en (cx, cy). a: ángulo (nariz arriba > 0), d: elevador (borde de fuga abajo > 0)
function perfil(cx, cy, L, a, d, xh = 0.66, bal = 0.18) {
  const t = (x) => 0.55 * 0.6 * (0.2969 * Math.sqrt(Math.max(x, 0)) - 0.126 * x - 0.3516 * x * x + 0.2843 * x ** 3 - 0.1036 * x ** 4);
  const loc = (x, y, mov) => { let px = (x - 0.25) * L, py = -y * L; if (mov) { const hx = (xh - 0.25) * L; const [rx, ry] = rot(px - hx, py, d * RD); px = hx + rx; py = ry; } const [qx, qy] = rot(px, py, a * RD); return [cx + qx, cy + qy]; };
  const xn = xh - bal * (1 - xh), N = 30;
  const fijo = [], mov = [];
  for (let i = 0; i <= N; i++) { const x = (xn - 0.005) * i / N; fijo.push(loc(x, t(x), false)); }
  for (let i = N; i >= 0; i--) { const x = (xn - 0.005) * i / N; fijo.push(loc(x, -t(x), false)); }
  for (let i = 0; i <= N; i++) { const x = xn + (1 - xn) * i / N; mov.push(loc(x, t(x), true)); }
  for (let i = N; i >= 0; i--) { const x = xn + (1 - xn) * i / N; mov.push(loc(x, -t(x), true)); }
  const pth = (ps) => "M" + ps.map((q) => q[0].toFixed(1) + "," + q[1].toFixed(1)).join(" L") + " Z";
  const [hx, hy] = loc(xh, 0, false);
  const o = `<path d="${pth(fijo)}" fill="#dfe6ee" stroke="#5d6d7e" stroke-width="1.3"/><path d="${pth(mov)}" fill="#fbe3d6" stroke="#c0392b" stroke-width="1.3"/><circle cx="${hx}" cy="${hy}" r="3.5" fill="#000"/>`;
  // punto y normal (hacia arriba del perfil) en la fracción de cuerda x
  const pto = (x) => { const m = x >= xn; const p = loc(x, 0, m), n = rot(0, -1, (a + (m ? d : 0)) * RD); return { p, n, m }; };
  return { o, pto, hinge: [hx, hy], xn, loc };
}
function cargas(pf, xs, carga, k, colAde, colAtr, xh) {
  let o = ""; xs.forEach((x) => { const v = carga(x); if (Math.abs(v) < 0.02) return; const { p, n, m } = pf.pto(x);
    const col = !m ? CO.gris : (x < xh ? colAde : colAtr); o += flecha(p[0], p[1], p[0] + n[0] * v * k, p[1] + n[1] * v * k, col, 1.6, 5); }); return o;
}
const placaA = (x) => Math.sqrt(Math.max(0, 1 - x) / Math.max(x, 0.035));
const placaD = (xh) => (x) => 0.35 * placaA(x) + 1.5 * Math.exp(-(((x - xh) / 0.09) ** 2)) + (x > xh ? 0.5 * Math.sqrt(Math.max(0, 1 - x) / (1 - xh)) : 0);
const XS = Array.from({ length: 24 }, (_, i) => 0.03 + 0.94 * i / 23);

// ---------------- escenas ----------------
// cada escena: dibujo(t, d, p) → svg; cadena(d, p) → html. t en segundos; ω = 2π/4
const W = 2 * Math.PI / 4;

// h1: movimiento vertical de la charnela por tramos de aceleración constante (sube, se detiene, baja, se detiene).
// El elevador responde a la ACELERACIÓN (no a la velocidad), con un pequeño retardo para que se vea natural.
const H1 = (() => {
  // media vuelta hacia arriba (quieto, acelera, velocidad constante, frena) y la bajada como espejo exacto
  const seg = [[0.6, 0], [0.7, 1], [0.9, 0], [0.7, -1]];
  const dt = 1 / 120, Tm = seg.reduce((s, q) => s + q[0], 0), y = [], v = [], a = [], de = [];
  let yy = 0, vv = 0, dd = 0;
  for (let t = 0; t < Tm; t += dt) {
    let acc = 0, s0 = 0; for (const [du, ac] of seg) { if (t < s0 + du) { acc = ac; break; } s0 += du; }
    const v0 = vv; vv += acc * dt; yy += 0.5 * (v0 + vv) * dt; dd += (acc - dd) * dt / 0.12;
    y.push(yy); v.push(vv); a.push(acc); de.push(dd);
  }
  const ymax = yy, n = y.length;
  for (let k = 0; k < n; k++) { y.push(ymax - y[k]); v.push(-v[k]); a.push(-a[k]); de.push(-de[k]); }
  return { T: 2 * n * dt, dt, y, v, a, de, ymax };
})();
const ESC = {
  Cma: { def: "Cmα es la variación del <b>coeficiente de momento de cabeceo respecto del CG</b> con el ángulo de ataque. Representa la <b>estabilidad estática longitudinal a mandos fijos</b>: es la ecuación de estabilidad multiplicada por la pendiente de sustentación, Cmα = CLα·(∂Cm/∂CL)fijos = −CLα·(N0 − Xcg). Tiene que ser negativa para que el avión sea estáticamente estable y se anula en el punto neutro. En la dinámica es la <b>rigidez</b> del movimiento de cabeceo.", g: "Rigidez y control", n: "Cmα", tit: "Cmα: la rigidez (el resorte en cabeceo)",
    causa: "Sube α con el CG fijo (el avión se clava un poco más contra el viento).",
    dibujo(t, d, p) {
      const al = Math.sin(W * t), th = 7 * al * RD, A = avion(300, 170, 0.95, th);
      let o = viento(20, 120, 220) + A.o;
      const kt = p.at * d.VH * p.eta * (1 - p.deda), kw = d.Cma + kt;
      o += flecha(A.ala[0], A.ala[1], A.ala[0], A.ala[1] - 70 * al, CO.fuerza2, 2.6) + txt(A.ala[0] - 8, A.ala[1] - 70 * al - 8 * Math.sign(al || 1), "ΔL ala", { col: CO.fuerza2, anc: "end", fs: 11.5 });
      o += flecha(A.cola[0], A.cola[1], A.cola[0], A.cola[1] - 70 * al * (1 - p.deda) * p.at / p.aw * 0.55, CO.fuerza, 2.6) + txt(A.cola[0] + 8, A.cola[1] - 34 * al - 6, "ΔL cola", { col: CO.fuerza, fs: 11.5 });
      o += arco(300, 170, 42, -al, Math.abs(al) * 0.9, CO.mom);
      o += txt(470, 40, `α = ${(5 * al).toFixed(1)}° (ilustrativo, ángulos exagerados)`, { fs: 11.5, col: "#555" });
      o += txt(470, 60, `ala + fuselaje: ${f3(kw, 3)}·α (desestabiliza)`, { fs: 11.5, col: CO.fuerza2 });
      o += txt(470, 78, `cola: ${f3(-kt, 3)}·α (estabiliza)`, { fs: 11.5, col: CO.fuerza });
      o += txt(470, 96, `total: Cmα·α = ${f3(d.Cma, 3)}·α`, { fs: 12, b: true });
      return o;
    },
    cadena(d, p) { const kt = p.at * d.VH * p.eta * (1 - p.deda);
      return [["Causa", "Δα (el avión gira contra el viento, la trayectoria no cambia)"],
        ["Qué ve el aire", `El ala ve Δα completo; la cola ve Δαt = Δα·(1 − dε/dα) = ${f3(1 - p.deda, 3)}·Δα, porque el downwash también crece`],
        ["Fuerzas", `ΔL ala ∝ CLα·Δα, aplicada en el CA del ala (delante del CG): empuja la nariz arriba. ΔL cola ∝ at·(1 − dε/dα)·Δα, a lt = ${f3(d.lt, 2)} m detrás del CG: la baja`],
        ["Momento", `Cmα = (ala + fus.) + cola = ${f3(d.Cma + kt, 3)} − ${f3(kt, 3)} = <b>${f3(d.Cma, 3)} 1/rad</b>. Es −(N0 − Xcg)·aw: se anula en N0`],
        ["Qué hace en la dinámica", "Es el resorte: fija la frecuencia del corto período (ωn² ≈ −Cmα/h). Si se hace positivo, aparece la divergencia"]]; } },

  Cmde: { def: "Cmδ es la variación del <b>coeficiente de momento de cabeceo respecto del CG</b> con la deflexión del elevador: la <b>potencia del elevador</b>. Vale Cmδ = −at·VH·ηt·τe, donde τe es la efectividad del elevador (de la relación de superficies Se/St). Es negativa: borde de fuga abajo da nariz abajo. A mandos fijos no interviene (δ = 0); aparece a mandos libres, porque el elevador pasa a ser una variable.", g: "Rigidez y control", n: "Cmδ", tit: "Cmδ: la potencia del elevador",
    causa: "El elevador baja el borde de fuga (δ > 0).",
    dibujo(t, d, p) {
      const de = Math.sin(W * t), A = avion(170, 115, 0.62, 0);
      let o = viento(10, 80, 150) + A.o;
      o += flecha(A.cola[0], A.cola[1], A.cola[0], A.cola[1] - 50 * de, CO.fuerza, 2.6) + arco(170, 115, 30, -de, Math.abs(de) * 0.8);
      const pf = perfil(540, 205, 260, 0, 18 * de, 0.66, 0.15);
      o += `<rect x="370" y="105" width="380" height="180" rx="6" fill="#fafbfc" stroke="#d6dade"/>` + txt(380, 124, "Zoom: perfil de la cola", { fs: 11.5, col: "#555" });
      o += pf.o + cargas(pf, XS, placaD(0.66), 16 * de, CO.fuerza2, CO.fuerza, 0.66);
      o += txt(380, 278, `δ = ${(15 * de).toFixed(1)}° (exagerado): más curvatura, más sustentación`, { fs: 11, col: "#555" });
      return o;
    },
    cadena(d, p) { return [["Causa", "Δδ: el elevador baja el borde de fuga"],
      ["Qué ve el aire", `Un perfil más curvado: equivale a subir el ángulo de la cola τe·Δδ (τe = ${f3(p.taue, 3)}, de la curva τ(Se/St) de la Fase 2)`],
      ["Fuerza", "ΔCLt = at·τe·Δδ, en toda la cola (no solo en el elevador): la carga se concentra cerca de la charnela"],
      ["Momento", `ΔCm = −at·VH·ηt·τe·Δδ → <b>Cmδ = ${f3(d.Cmde, 3)} 1/rad</b> (${f3(d.Cmde * RD, 4)} por grado)`],
      ["Qué hace en la dinámica", "Solo entra a mandos libres: el elevador que flota es una entrada de momento más. A mandos fijos δ = 0"]]; } },

  CLa: { def: "CLα es la <b>pendiente de la curva de sustentación</b> del avión: la variación del coeficiente de sustentación con el ángulo de ataque, en la zona lineal. CDα es la variación del <b>coeficiente de resistencia total del avión</b> (no solo del ala) con el ángulo de ataque. Con la polar parabólica de Eiffel, CDα = 2K·CL·CLα evaluado en el <b>CL de equilibrio</b>: la parásita no depende de α y solo varía la inducida.", g: "Rigidez y control", n: "CLα, CDα", tit: "CLα y CDα: lo que le pasa a las fuerzas cuando cambia α",
    causa: "Sube α con la velocidad constante.",
    dibujo(t, d, p) {
      const al = Math.sin(W * t), th = 7 * al * RD, A = avion(250, 175, 0.85, th);
      let o = viento(10, 130, 220) + A.o;
      const L = 80 + 45 * al, D = 16 + 9 * al + 6 * al * al;
      o += flecha(A.ala[0], A.ala[1], A.ala[0], A.ala[1] - L, CO.fuerza2, 2.6) + txt(A.ala[0] + 6, A.ala[1] - L, "L", { col: CO.fuerza2, b: true });
      o += flecha(A.ala[0], A.ala[1], A.ala[0] + D * 2, A.ala[1], CO.fuerza, 2.4) + txt(A.ala[0] + D * 2 + 4, A.ala[1] + 4, "D", { col: CO.fuerza, b: true });
      // polar
      const x0 = 520, y0 = 60, w = 210, h = 190, X = (cd) => x0 + (cd - 0.02) / 0.09 * w, Y = (cl) => y0 + h - cl / 1.4 * h;
      o += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="5" fill="#fafbfc" stroke="#d6dade"/>` + txt(x0, y0 - 8, "Polar: CD = CD0 + K·CL²", { fs: 11.5, b: true });
      let pts = ""; for (let i = 0; i <= 40; i++) { const cl = 1.4 * i / 40; pts += `${X(p.CD0 + p.K * cl * cl).toFixed(1)},${Y(cl).toFixed(1)} `; }
      o += `<polyline points="${pts}" fill="none" stroke="#5d6d7e" stroke-width="1.6"/>`;
      const cl = d.CL * (1 + 0.45 * al), cd = p.CD0 + p.K * cl * cl, pend = 2 * p.K * cl;
      o += `<line x1="${X(cd - 0.008)}" y1="${Y(cl - 0.008 / pend)}" x2="${X(cd + 0.008)}" y2="${Y(cl + 0.008 / pend)}" stroke="${CO.vel}" stroke-width="1.5" stroke-dasharray="4,3"/>`;
      o += `<circle cx="${X(cd)}" cy="${Y(cl)}" r="5" fill="${CO.vel}"/>` + txt(x0 + 6, y0 + h + 16, "CD →", { fs: 11, col: "#555" }) + txt(x0 - 4, y0 + 10, "CL", { fs: 11, col: "#555", anc: "end" });
      return o;
    },
    cadena(d, p) { return [["CLα", `Pendiente de sustentación: ΔCL = CLα·Δα, con <b>CLα = ${f3(d.CLa, 3)} 1/rad</b> (zona lineal). En la ecuación Z aparece como ½CLα porque se dividió por ρSV²`],
      ["CDα", `Al subir CL sube la inducida: CDα = 2K·CL·CLα = 2 · ${f3(p.K, 4)} · ${f3(d.CL, 3)} · ${f3(d.CLa, 3)} = <b>${f3(d.CDa, 4)} 1/rad</b>. La parásita no cambia con α (es la pendiente de la polar en el punto naranja)`],
      ["El término ½(CDα − CL) en X", "Al cambiar α no solo cambia la resistencia: la sustentación se inclina respecto de la trayectoria, y su componente hacia atrás es el −CL"],
      ["Qué hace en la dinámica", "CLα amortigua el corto período (aparece en el σ de la aproximación) y CD/CL fija el amortiguamiento del fugoide"]]; } },

  u: { def: "Son las derivativas respecto de la velocidad: la variación de los coeficientes con la velocidad, a ángulo de ataque constante (CLu, CDu, Cmu). Se toman <b>nulas por debajo del Mach crítico y con el avión rígido</b>: sin compresibilidad ni aeroelasticidad, los coeficientes no cambian con V. Igual aparecen CL·u y CD·u en las ecuaciones porque las <b>fuerzas</b> son proporcionales a V²: ΔL = ρSV²·CL·u.", g: "Rigidez y control", n: "CL·u, CD·u", tit: "La velocidad: CL·u y CD·u",
    causa: "Sube la velocidad con α constante (u = ΔV/V > 0).",
    dibujo(t, d, p) {
      const u = 0.25 * Math.sin(W * t), A = avion(260, 175, 0.85, 0);
      let o = A.o;
      for (let i = 0; i < 3; i++) o += flecha(10, 130 + 45 * i, 10 + 46 * (1 + u), 130 + 45 * i, CO.aire, 1.6 + 2 * u, 6);
      o += txt(10, 120, `V·(1 + u), u = ${u.toFixed(2)}`, { col: CO.aire, fs: 11.5 });
      const L = 80 * (1 + u) ** 2, D = 18 * (1 + u) ** 2;
      o += flecha(A.ala[0], A.ala[1], A.ala[0], A.ala[1] - L, CO.fuerza2, 2.6) + txt(A.ala[0] + 6, A.ala[1] - L, `L ∝ V² → ${(100 * ((1 + u) ** 2 - 1)).toFixed(0)} %`, { col: CO.fuerza2, b: true, fs: 11.5 });
      o += flecha(A.ala[0], A.ala[1], A.ala[0] + D * 2, A.ala[1], CO.fuerza, 2.4) + txt(A.ala[0] + D * 2 + 4, A.ala[1] + 14, "D ∝ V²", { col: CO.fuerza, fs: 11.5 });
      o += flecha(260, 175, 260, 260, "#555", 2) + txt(266, 255, "W (no cambia)", { fs: 11, col: "#555" });
      return o;
    },
    cadena(d, p) { return [["Causa", "u = ΔV/V: el avión va más rápido sin cambiar α"],
      ["Fuerzas", "L = ½ρV²S·CL: si V crece, ΔL = ½ρS·(2V·ΔV)·CL = ρSV²·CL·u. Igual con la resistencia: ΔD = ρSV²·CD·u"],
      ["En las ecuaciones", `Divididas por ρSV² quedan <b>CL·u = ${f3(d.CL, 3)}·u</b> en Z y <b>CD·u = ${f3(d.CD, 4)}·u</b> en X (sin el ½: el 2 de la derivada de V² lo cancela)`],
      ["Qué hace en la dinámica", "Es el corazón del fugoide: más velocidad → más sustentación → la trayectoria se curva hacia arriba → pierde velocidad. CD·u lo amortigua"]]; } },

  Cmqd: { def: "Cmθ̇ (Cmq) es la variación del <b>coeficiente de momento de cabeceo respecto del CG</b> con la <b>velocidad angular de cabeceo</b> q = dθ/dt. Es el <b>amortiguamiento en cabeceo</b>: al rotar, la cola describe una trayectoria curva y ve un incremento de ángulo de ataque Δαt = q·lt/V, que genera un momento que se opone a la rotación. Es el término de la <b>q del vuelo en maniobra</b> (Fase 4). Debe ser negativa (positiva sería inestable) y es la que más aporta al amortiguamiento del corto período; el factor 1,1 agrega el aporte de ala y fuselaje.", g: "Amortiguamientos", n: "Cmθ̇", tit: "Cmθ̇: el amortiguamiento en cabeceo (la cola barre el aire)",
    causa: "El avión rota con velocidad angular q = θ̇.",
    dibujo(t, d, p) {
      const th = 6 * Math.sin(W * t) * RD, q = Math.cos(W * t), A = avion(215, 165, 0.8, th);
      let o = viento(10, 110, 210) + A.o;
      o += flecha(A.cola[0], A.cola[1], A.cola[0], A.cola[1] + 42 * q, CO.vel, 2.6) + txt(A.cola[0] + 10, A.cola[1] + 42 * q + (q > 0 ? 12 : -4), "q·lt (la cola baja)", { col: CO.vel, fs: 11 });
      o += flecha(A.cola[0] - 18, A.cola[1], A.cola[0] - 18, A.cola[1] - 46 * q, CO.fuerza, 2.6) + txt(A.cola[0] - 24, A.cola[1] - 46 * q, "ΔL cola", { col: CO.fuerza, fs: 11, anc: "end" });
      o += arco(215, 165, 40, q, Math.abs(q) * 0.55, CO.vel, "") + arco(215, 165, 56, -q, Math.abs(q) * 0.8, CO.mom);
      // triángulo de velocidades
      const x0 = 520, y0 = 200, Vx = 160, w = -55 * q;
      o += `<rect x="500" y="60" width="250" height="230" rx="6" fill="#fafbfc" stroke="#d6dade"/>` + txt(510, 80, "Lo que ve la cola", { fs: 11.5, b: true });
      o += flecha(x0, y0, x0 + Vx, y0, CO.aire, 2) + txt(x0 + Vx / 2, y0 + 16, "V", { col: CO.aire, anc: "middle" });
      o += flecha(x0 + Vx, y0, x0 + Vx, y0 + w, CO.vel, 2) + txt(x0 + Vx + 6, y0 + w / 2, "−q·lt", { col: CO.vel, fs: 11 });
      o += flecha(x0, y0, x0 + Vx, y0 + w, "#333", 2.2) + txt(x0, y0 - 70, `Δαt = q·lt/V (ángulo entre V y la flecha negra)`, { fs: 11, b: true });
      o += txt(510, 280, "el aire le llega a la cola desde abajo", { fs: 11, col: "#555" });
      return o;
    },
    cadena(d, p) { return [["Causa", "q = θ̇: el avión gira alrededor del CG (por ejemplo, en un pull-up)"],
      ["Qué ve el aire", `La cola, a lt = ${f3(d.lt, 2)} m, se mueve con velocidad q·lt hacia abajo: el aire le llega desde abajo y ve Δαt = q·lt/V. Es la curvatura del vuelo de la Fase 4`],
      ["Fuerza", "ΔLt = at·Δαt (hacia arriba si la nariz sube): siempre se opone a la rotación"],
      ["Momento", `De libro (por q·c/2V): Cmq = −2·1,1·at·VH·ηt·lt/c = ${f3(d.Cmqd * 2 * d.mu, 2)}. En t/τ se divide por 2μ: <b>Cmθ̇ = ${f3(d.Cmqd, 4)}</b> (el 1,1 es el aporte de ala y fuselaje)`],
      ["Qué hace en la dinámica", "Es el amortiguador principal del corto período. En la Fase 4 era lo que corría N0 a Nm"]]; } },

  Cmad: { def: "Cmα̇ es la variación del <b>coeficiente de momento de cabeceo respecto del CG</b> con la <b>velocidad de cambio del ángulo de ataque</b>, dα/dt. Se debe al <b>retardo del downwash</b> (retraso de la señal): el cambio de downwash que produce el ala tarda lt/V en llegar a la cola, que mientras tanto ve un ángulo de ataque distinto del de régimen. Es un término de <b>amortiguamiento</b>: depende de la velocidad con que varía α, no de α. No confundir con Cmα.", g: "Amortiguamientos", n: "Cmα̇", tit: "Cmα̇: el retardo del downwash",
    causa: "α está cambiando (α̇ ≠ 0): el downwash que nace en el ala tarda lt/V en llegar a la cola.",
    dibujo(t, d, p) {
      const lag = 1.1, xw = 200, xt = 520, al = (s) => Math.sin(W * s), A = avion(240, 150, 0.95, 0);
      let o = viento(10, 100, 200);
      // estela: flechitas hacia abajo, con el downwash del momento en que salieron del ala
      for (let i = 0; i <= 13; i++) {
        const x = xw + (xt - xw) * i / 13, te = t - lag * (x - xw) / (xt - xw), e = p.deda * al(te) / 0.0933;
        o += flecha(x, 128, x, 128 + 22 * e, CO.aire, 1.6, 5);
      }
      o += A.o;
      const eAhora = p.deda * al(t), eLlega = p.deda * al(t - lag), dif = (eAhora - eLlega) / 0.0933;
      o += txt(xw, 100, "el downwash nace en el ala…", { fs: 11, col: CO.aire });
      o += txt(xt, 100, "…y llega tarde a la cola", { fs: 11, col: CO.aire, anc: "end" });
      o += flecha(A.cola[0] - 10, A.cola[1], A.cola[0] - 10, A.cola[1] - 30 * dif, CO.fuerza, 2.6) + arco(240, 150, 40, -dif, Math.abs(dif) * 0.6);
      // barras
      const bx = 560, by = 200;
      o += `<rect x="${bx - 10}" y="${by - 30}" width="200" height="110" rx="6" fill="#fafbfc" stroke="#d6dade"/>`;
      o += txt(bx, by - 12, "downwash en la cola", { fs: 11.5, b: true });
      o += txt(bx, by + 10, "si fuera instantáneo:", { fs: 11 }) + `<rect x="${bx + 120}" y="${by + 1}" width="${Math.abs(60 * eAhora / p.deda)}" height="11" rx="3" fill="${CO.gris}"/>`;
      o += txt(bx, by + 32, "el que llega:", { fs: 11 }) + `<rect x="${bx + 120}" y="${by + 23}" width="${Math.abs(60 * eLlega / p.deda)}" height="11" rx="3" fill="${CO.aire}"/>`;
      o += txt(bx, by + 60, dif > 0.05 ? "llega menos: la cola ve más α" : dif < -0.05 ? "llega más: la cola ve menos α" : "", { fs: 11, col: CO.fuerza });
      o += txt(370, 290, "retardo exagerado: en el avión real es lt/V = " + f3(d.lt / p.V, 3) + " s", { fs: 11, col: "#555", anc: "middle" });
      return o;
    },
    cadena(d, p) { return [["Causa", "α̇: el ángulo de ataque está cambiando"],
      ["Qué ve el aire", `El downwash de la cola es el que produjo el ala hace Δt = lt/V = ${f3(d.lt / p.V, 3)} s. Si α sube, la cola recibe un downwash "viejo", más chico: ve Δαt = (dε/dα)·α̇·lt/V de más`],
      ["Fuerza", "ΔLt hacia arriba mientras α sube (y hacia abajo mientras baja): se opone al cambio de α"],
      ["Momento", `De libro: Cmα̇ = −2·at·VH·ηt·(lt/c)·(dε/dα) = ${f3(d.Cmad * 2 * d.mu, 3)}. En t/τ: <b>Cmα̇ = ${f3(d.Cmad, 4)}</b>. Depende de la velocidad con que cambia α, no de α`],
      ["Qué hace en la dinámica", "Amortigua el corto período, mucho menos que Cmθ̇ (no confundirlas). Con dε/dα = 0 desaparece"]]; } },

  Cmdd: { def: "Cmδ̇ es la variación del <b>coeficiente de momento de cabeceo respecto del CG</b> con la <b>velocidad de deflexión del elevador</b>. Al moverse el elevador, cada punto tiene una velocidad que cambia su ángulo de ataque local y genera una carga adicional en la cola. Tiene el mismo signo que Cmδ: <b>la refuerza</b>, es un momento en el mismo sentido. Se obtiene de las curvas A y B del NACA TR 709.", g: "Amortiguamientos", n: "Cmδ̇", tit: "Cmδ̇: el batido del elevador",
    causa: "El elevador se está moviendo (δ̇ ≠ 0).",
    dibujo(t, d, p) {
      const de = Math.sin(W * t), dd = Math.cos(W * t), pf = perfil(330, 175, 440, 0, 14 * de, 0.62, 0.12);
      let o = viento(10, 120, 230) + pf.o;
      const xs = Array.from({ length: 7 }, (_, i) => 0.66 + 0.34 * i / 6);
      xs.forEach((x) => { const { p: q, n } = pf.pto(x), r = (x - 0.62) / 0.38; o += flecha(q[0], q[1], q[0] - n[0] * 40 * dd * r, q[1] - n[1] * 40 * dd * r, CO.vel, 1.8, 5); });
      o += cargas(pf, XS, (x) => x > 0.62 ? (x - 0.62) / 0.38 * 1.2 + 0.3 : 0.25 * placaA(x) * 0.4, 30 * dd, CO.fuerza2, CO.fuerza, 0.62);
      o += txt(70, 24, "naranja: velocidad de cada punto (δ̇·r)", { fs: 11, col: CO.vel });
      o += txt(70, 40, "rojo: carga extra por esa velocidad", { fs: 11, col: CO.fuerza });
      o += txt(70, 72, dd > 0.2 ? "baja el borde de fuga: el aire le pega desde abajo" : dd < -0.2 ? "sube el borde de fuga: el aire le pega desde arriba" : "", { fs: 11, col: "#333" });
      o += txt(330, 300, "como un perfil que «aletea»: la parte que baja ve más ángulo, y la carga extra va en el mismo sentido que la de Cmδ", { fs: 11, col: "#555", anc: "middle" });
      return o;
    },
    cadena(d, p) { return [["Causa", "δ̇: el elevador está girando alrededor de la charnela"],
      ["Qué ve el aire", "Cada punto del elevador, a distancia r de la charnela, se mueve con δ̇·r. Si baja, el aire le llega desde abajo: ve un ángulo extra δ̇·r/V, mayor hacia el borde de fuga"],
      ["Fuerza", "Una carga extra en la cola, en el mismo sentido que la que produce δ: si δ̇ > 0 empuja la cola hacia arriba"],
      ["Momento", `Cmδ̇ = −(1/2μ)·(A + at·B)·VH·ct/c (curvas A y B del TR 709) = <b>${f3(d.Cmdd, 4)}</b>. Mismo signo que Cmδ = ${f3(d.Cmde, 3)}: <b>la refuerza</b>`],
      ["Qué hace en la dinámica", "Solo a mandos libres. Es chica frente a Cmδ, pero entra en el segundo y el tercer modo"]]; } },

  Cha: { def: "Chα es la variación del <b>coeficiente de momento de charnela</b> (Ch = H/(q·Se·ce)) con el ángulo de ataque de la cola, <b>con el elevador fijo en δ = 0</b>. Representa la <b>tendencia del elevador a flotar</b>. En la dinámica se usa Chα = Chαt·(1 − dε/dα), porque la cola ve el ángulo del ala menos el downwash. Liberado, el elevador flota a δflot = −(Chα/Chδ)·α.", g: "Charnela", n: "Chα", tit: "Chα: por qué el elevador flota",
    causa: "La cola sube su ángulo de ataque con el elevador suelto en δ = 0.",
    dibujo(t, d, p) {
      const at = Math.sin(W * t), pf = perfil(320, 175, 440, 7 * at, 0, 0.66, 0.15);
      let o = viento(10, 120, 230) + pf.o + cargas(pf, XS, placaA, 15 * at, CO.fuerza2, CO.fuerza, 0.66);
      const fl = -p.Chat * (1 - p.deda) / p.Chd * 7 * at * 20;
      const pf2 = perfil(320, 175, 440, 7 * at, -Math.abs(fl) * Math.sign(at), 0.66, 0.15);
      o += `<g opacity="0.45" stroke-dasharray="5,3">${pf2.o.replace(/fill="#fbe3d6"/, 'fill="none"').replace(/fill="#dfe6ee"/, 'fill="none"')}</g>`;
      o += arco(pf.hinge[0], pf.hinge[1], 26, -at, Math.abs(at) * 0.6, CO.mom);
      o += txt(70, 24, "rojo: carga sobre el elevador (detrás de la charnela)", { fs: 11, col: CO.fuerza });
      o += txt(70, 40, "verde: balance (delante de la charnela)", { fs: 11, col: CO.fuerza2 });
      o += txt(70, 56, "punteado: hacia dónde flota (exagerado)", { fs: 11, col: "#555" });
      return o;
    },
    cadena(d, p) { return [["Causa", "Δαt con el elevador en cero"],
      ["Qué ve el aire", "Toda la cola sube su ángulo: aparece carga en todo el perfil, también sobre el elevador"],
      ["Fuerza y brazo", "La carga del elevador está detrás de la charnela: lo empuja con el borde de fuga hacia arriba (Ch < 0). La parte de balance, delante, empuja al revés"],
      ["Coeficiente", `Chα = Chαt·(1 − dε/dα) = ${f3(p.Chat, 4)} · ${f3(1 - p.deda, 3)} = <b>${f3(d.Cha, 4)} 1/rad</b>. Suelto, flota a δflot = −(Chα/Chδ)·α = ${f3(-d.Cha / d.Chd, 4)}·α`],
      ["Qué hace", "En la estática, la flotación corre N0 a N0'. En la dinámica, acopla el elevador con α (segundo y tercer modo)"]]; } },

  Chd: { def: "Chδ es la variación del <b>coeficiente de momento de charnela</b> con la deflexión del elevador, <b>con αt = 0</b>. Es la <b>tendencia restauradora</b>: el momento de charnela se opone a la deflexión y tiende a llevar el elevador a cero. Es el coeficiente que se modifica con el <b>balanceo aerodinámico</b> (posición de la charnela, cuerno, gap, forma de la nariz, borde de fuga angulado). Conviene que sea chico para que el piloto pueda mover el mando en todo su recorrido.", g: "Charnela", n: "Chδ", tit: "Chδ: el resorte del elevador",
    causa: "El elevador se deflecta δ con la cola en αt = 0.",
    dibujo(t, d, p) {
      const de = Math.sin(W * t), pf = perfil(320, 175, 440, 0, 16 * de, 0.66, 0.15);
      let o = viento(10, 120, 230) + pf.o + cargas(pf, XS, placaD(0.66), 15 * de, CO.fuerza2, CO.fuerza, 0.66);
      o += arco(pf.hinge[0], pf.hinge[1], 26, -de, Math.abs(de) * 0.7, CO.mom);
      o += txt(70, 24, "la carga se concentra en la charnela,", { fs: 11, col: "#333" });
      o += txt(70, 40, "pero la mayor parte queda detrás:", { fs: 11, col: "#333" });
      o += txt(70, 56, "el momento lo devuelve a cero", { fs: 11, col: CO.mom, b: true });
      return o;
    },
    cadena(d, p) { return [["Causa", "Δδ con αt fijo"],
      ["Fuerza y brazo", "La deflexión carga sobre todo la zona de la charnela. La parte detrás (rojo) gana a la del balance (verde): el momento se opone a la deflexión"],
      ["Coeficiente", `<b>Chδ = ${f3(d.Chd, 4)} 1/rad</b> (de las cartas NACA de la Fase 3: depende de cb/cf, del gap y de la nariz)`],
      ["Qué hace", "Es la rigidez del elevador: su frecuencia propia (tercer modo) crece con √|Chδ|. Más balance da menos |Chδ|: menos fuerza en el bastón, tercer modo más lento y más flotación"]]; } },

  Chqd: { def: "Chθ̇ es la variación del <b>coeficiente de momento de charnela</b> con la <b>velocidad angular de cabeceo</b>. Al rotar el avión, la cola ve Δαt = q·lt/V y eso, a través de Chαt, genera momento de charnela: Chθ̇ = Chαt·lt/(μ·c). Es el mismo efecto que Cmθ̇, pero visto desde la charnela.", g: "Charnela", n: "Chθ̇", tit: "Chθ̇: la rotación del avión también carga la charnela",
    causa: "El avión rota con q: la cola ve Δαt = q·lt/V (igual que en Cmθ̇).",
    dibujo(t, d, p) {
      const q = Math.cos(W * t), pf = perfil(330, 180, 430, 0, 0, 0.66, 0.15);
      let o = pf.o;
      for (let i = 0; i < 3; i++) o += flecha(10, 130 + 45 * i, 10 + 50, 130 + 45 * i - 16 * q, CO.aire, 1.8, 6);
      o += txt(10, 118, "aire relativo a la cola: desde abajo si la nariz sube", { fs: 11, col: CO.aire });
      o += cargas(pf, XS, placaA, 12 * q, CO.fuerza2, CO.fuerza, 0.66) + arco(pf.hinge[0], pf.hinge[1], 26, -q, Math.abs(q) * 0.6, CO.mom);
      return o;
    },
    cadena(d, p) { return [["Causa", "q = θ̇ (el avión rota)"],
      ["Qué ve el aire", `La cola baja con q·lt: Δαt = q·lt/V. En t/τ: Δαt = θ'·lt/(μ·c), porque V·τ = μ·c`],
      ["Coeficiente", `<b>Chθ̇ = Chαt·lt/(μ·c) = ${f3(d.Chqd, 5)}</b>. Es el mismo Chα, alimentado por la rotación en vez de por α`],
      ["Qué hace", "Muy chica (está dividida por μ). Acopla un poco el elevador con la rotación del avión"]]; } },

  Chdd: { def: "Chδ̇ es la variación del <b>coeficiente de momento de charnela</b> con la <b>velocidad de deflexión del elevador</b>: el <b>amortiguamiento aerodinámico propio del timón</b>. Se opone a la velocidad de giro del elevador. Se obtiene de las curvas C y D del NACA TR 709.", g: "Charnela", n: "Chδ̇", tit: "Chδ̇: el amortiguador del elevador",
    causa: "El elevador se está moviendo (δ̇ ≠ 0).",
    dibujo(t, d, p) {
      const de = Math.sin(W * t), dd = Math.cos(W * t), pf = perfil(330, 175, 440, 0, 14 * de, 0.62, 0.12);
      let o = viento(10, 120, 230) + pf.o;
      const xs = Array.from({ length: 7 }, (_, i) => 0.66 + 0.34 * i / 6);
      xs.forEach((x) => { const { p: q, n } = pf.pto(x), r = (x - 0.62) / 0.38; o += flecha(q[0], q[1], q[0] - n[0] * 40 * dd * r, q[1] - n[1] * 40 * dd * r, CO.vel, 1.8, 5); });
      o += cargas(pf, xs, (x) => (x - 0.62) / 0.38 + 0.2, 30 * dd, CO.fuerza, CO.fuerza, 0.62);
      o += arco(pf.hinge[0], pf.hinge[1], 26, -dd, Math.abs(dd) * 0.6, CO.mom);
      o += txt(70, 24, "naranja: cómo se mueve el elevador", { fs: 11, col: CO.vel });
      o += txt(70, 40, "rojo: el aire se opone a ese movimiento", { fs: 11, col: CO.fuerza });
      return o;
    },
    cadena(d, p) { return [["Causa", "δ̇: el elevador gira"],
      ["Qué ve el aire", "La misma carga extra que en Cmδ̇ (δ̇·r/V en cada punto), pero ahora mirada respecto de la charnela"],
      ["Coeficiente", `Chδ̇ = −(1/2μ)·(C + D·at)·ct/c (curvas C y D del TR 709) = <b>${f3(d.Chdd, 4)}</b>`],
      ["Qué hace", "Se opone siempre a la velocidad de giro del elevador: es su amortiguador. Por eso el tercer modo, aunque rápido, está bien amortiguado"]]; } },

  h1: { def: "h1 es el término <b>inercial</b> que acopla la aceleración de la charnela con el elevador. Como el <b>CG del elevador está a una distancia Xe detrás de la charnela</b> (desbalance de masa), cuando la charnela acelera junto con el avión la masa del elevador se queda atrás y genera un momento de charnela de inercia: h1 = 2μe·Xe/(μ·c), con μe = me/(ρ·Se·ce). Explica que el elevador se mueva al principio al revés de lo que indica la aerodinámica. Se anula con <b>balanceo de masa</b> (contrapeso delante de la charnela, Xe = 0).", g: "Inerciales del elevador", n: "h1", tit: "h1: la charnela acelera hacia arriba y la masa del elevador se queda atrás",
    causa: "La charnela acelera junto con el avión (cuando cambia α, la trayectoria se curva). Mirá qué pasa al arrancar, a velocidad constante y al frenar.",
    dibujo(t, d, p) {
      const i = Math.floor(((t % H1.T) + H1.T) % H1.T / H1.dt) % H1.y.length;
      const a = H1.a[i], v = H1.v[i], sg = Math.sign(p.Xe || 1);
      const yb = 250, ya = 140, y = yb - (yb - ya) * H1.y[i] / H1.ymax;
      const de = 14 * H1.de[i] * sg;                                  // borde de fuga abajo (> 0) si acelera hacia arriba
      let o = `<line x1="150" y1="${yb}" x2="720" y2="${yb}" stroke="#c9ced4" stroke-dasharray="4,4"/>` +
        `<line x1="150" y1="${ya}" x2="720" y2="${ya}" stroke="#c9ced4" stroke-dasharray="4,4"/>` +
        txt(725, yb + 4, "abajo", { fs: 10.5, col: "#888" }) + txt(725, ya + 4, "arriba", { fs: 10.5, col: "#888" });
      // perfil fantasma sin deflexión, para comparar
      const pf0 = perfil(330, y, 440, 0, 0, 0.62, 0.12);
      o += `<g opacity="0.35">${pf0.o.replace(/fill="#fbe3d6"/, 'fill="none"').replace(/fill="#dfe6ee"/, 'fill="none"')}</g>`;
      const pf = perfil(330, y, 440, 0, de, 0.62, 0.12);
      o += pf.o;
      if (Math.abs(v) > 0.05) o += flecha(150, y, 150, y - 46 * Math.sign(v) * Math.min(1, Math.abs(v) / 0.7), "#7d8791", 1.8) + txt(142, y - 50 * Math.sign(v), "velocidad", { fs: 10.5, col: "#7d8791", anc: "end" });
      if (a !== 0) {
        o += flecha(pf.hinge[0], pf.hinge[1], pf.hinge[0], pf.hinge[1] - 44 * a, CO.vel, 2.6) + txt(pf.hinge[0] - 8, pf.hinge[1] - 46 * a, "aceleración", { fs: 11, col: CO.vel, anc: "end", b: true });
        const xg = 0.62 + 0.38 * Math.max(-0.2, Math.min(0.9, (p.Xe / 0.45) * 0.6));
        const { p: g } = pf.pto(xg);
        o += flecha(g[0], g[1], g[0], g[1] + 40 * a, CO.iner, 2.4) + txt(g[0] + 9, g[1] + 42 * a, "inercia −me·a", { fs: 11, col: CO.iner });
      }
      const { p: g2 } = pf.pto(0.62 + 0.38 * Math.max(-0.2, Math.min(0.9, (p.Xe / 0.45) * 0.6)));
      o += `<circle cx="${g2[0]}" cy="${g2[1]}" r="5.5" fill="${CO.iner}"/>`;
      let fase;
      if (a > 0 && v >= 0) fase = ["Arranca hacia arriba: la charnela acelera para arriba.", "La masa del elevador se queda atrás → el borde de fuga baja."];
      else if (a < 0 && v > 0) fase = ["Frena arriba: la charnela desacelera.", "La masa del elevador sigue de largo → el borde de fuga sube."];
      else if (a < 0 && v <= 0) fase = ["Arranca hacia abajo: la charnela acelera para abajo.", "La masa del elevador se queda arriba → el borde de fuga sube."];
      else if (a > 0 && v < 0) fase = ["Frena abajo: la charnela desacelera.", "La masa del elevador sigue de largo → el borde de fuga baja."];
      else if (Math.abs(v) > 0.05) fase = [(v > 0 ? "Sube" : "Baja") + " a velocidad constante: no hay aceleración.", "Sin aceleración no hay fuerza de inercia → el elevador vuelve a su lugar."];
      else fase = ["Quieto.", "Sin aceleración no hay fuerza de inercia."];
      o += txt(20, 24, fase[0], { fs: 12.5, b: true }) + txt(20, 42, fase[1], { fs: 12, col: a !== 0 ? CO.iner : "#555" });
      o += txt(20, 62, "Lo que manda es la aceleración, no la velocidad. Gris punteado: el elevador sin deflectar.", { fs: 11, col: "#666" });
      o += txt(20, 300, `CG del elevador (violeta) a Xe = ${f3(p.Xe, 2)} m detrás de la charnela` + (p.Xe > 0 ? "" : ": con contrapeso delante, todo al revés"), { fs: 11, col: CO.iner });
      return o;
    },
    cadena(d, p) { return [["Causa", "La charnela acelera hacia arriba junto con el avión (ligado a α̇)"],
      ["Fuerza", `La masa del elevador (me = ${f3(p.me, 1)} kg) tiene su CG a Xe = ${f3(p.Xe, 2)} m detrás de la charnela: "se queda atrás" y aparece una fuerza de inercia −me·a en su CG`],
      ["Momento en la charnela", "me·a·Xe: deflecta el elevador aunque no haya ninguna carga aerodinámica"],
      ["Coeficiente", `μe = me/(ρ·Se·ce) = ${f3(p.me / (p.rho * p.Se * p.ce), 2)}; <b>h1 = 2·μe·Xe/(μ·c) = ${f3(d.h1, 5)}</b>`],
      ["Qué hace", "Explica el pico inicial del elevador «al revés» ante la ráfaga. Con contrapeso delante de la charnela (Xe < 0) cambia de signo: es el balanceo de masa"]]; } },

  l1: { def: "l1 es el acople <b>inercial</b> debido a la <b>aceleración angular del avión</b>. La charnela está a lt del CG, así que una aceleración angular θ̈ le produce una aceleración lt·θ̈; por el desbalance de masa Xe, eso genera momento de charnela: l1 = h1·lt/(μ·c). También se anula con balanceo de masa.", g: "Inerciales del elevador", n: "l1", tit: "l1: el avión acelera su rotación y la charnela, a lt del CG, se acelera",
    causa: "El avión tiene aceleración angular θ̈: la cola, lejos del CG, acelera mucho.",
    dibujo(t, d, p) {
      const th = 5 * Math.sin(W * t) * RD, acc = -Math.sin(W * t), A = avion(230, 160, 0.95, th);
      let o = viento(10, 110, 210) + A.o;
      o += flecha(A.charnela[0], A.charnela[1], A.charnela[0], A.charnela[1] + 40 * acc, CO.vel, 2.4) + txt(A.charnela[0] + 8, A.charnela[1] + 40 * acc, "lt·θ̈", { fs: 11.5, col: CO.vel });
      o += flecha(A.charnela[0] + 26, A.charnela[1], A.charnela[0] + 26, A.charnela[1] - 34 * acc, CO.iner, 2.2) + txt(A.charnela[0] + 32, A.charnela[1] - 34 * acc, "inercia del elevador", { fs: 11, col: CO.iner });
      o += arco(230, 160, 40, acc, Math.abs(acc) * 0.6, CO.vel) + txt(230, 108, "θ̈", { fs: 12, col: CO.vel, anc: "middle", b: true });
      return o;
    },
    cadena(d, p) { return [["Causa", "θ̈: el avión acelera su rotación"],
      ["Qué ve la charnela", `Está a lt = ${f3(d.lt, 2)} m del CG: su aceleración vertical es lt·θ̈ (mucho más que cerca del CG)`],
      ["Momento en la charnela", "Igual que h1: la masa del elevador detrás de la charnela se queda atrás y lo deflecta"],
      ["Coeficiente", `<b>l1 = h1·lt/(μ·c) = ${f3(d.l1, 6)}</b> (otra vez el factor lt/(μc) de pasar a t/τ)`],
      ["Qué hace", "Acopla la rotación del avión con el elevador. Se anula con balance de masa (Xe = 0)"]]; } },

  h2: { def: "h2 es la <b>inercia del elevador respecto de la charnela</b>, adimensionalizada igual que h: h2 = 2μe·ke²/(μ²·c²), con ke el radio de giro del elevador respecto de la charnela. Junto con Chδ, que actúa como resorte, define el <b>tercer modo</b> (súper corto período) a mandos libres.", g: "Inerciales del elevador", n: "h2", tit: "h2: la inercia propia del elevador",
    causa: "El elevador acelera su giro alrededor de la charnela (δ̈ ≠ 0).",
    dibujo(t, d, p) {
      const de = Math.sin(W * t), acc = -Math.sin(W * t), pf = perfil(330, 175, 440, 0, 14 * de, 0.62, 0.12);
      let o = pf.o;
      const ke = 70;
      o += `<circle cx="${pf.hinge[0]}" cy="${pf.hinge[1]}" r="${ke}" fill="none" stroke="${CO.iner}" stroke-dasharray="4,3"/>` + txt(pf.hinge[0], pf.hinge[1] - ke - 6, "ke: radio de giro del elevador", { fs: 11, col: CO.iner, anc: "middle" });
      o += arco(pf.hinge[0], pf.hinge[1], 30, acc, Math.abs(acc) * 0.6, CO.vel) + arco(pf.hinge[0], pf.hinge[1], 46, -acc, Math.abs(acc) * 0.6, CO.iner);
      o += txt(70, 24, "naranja: aceleración angular δ̈", { fs: 11, col: CO.vel });
      o += txt(70, 40, "violeta: la inercia se opone (−Ie·δ̈)", { fs: 11, col: CO.iner });
      return o;
    },
    cadena(d, p) { return [["Causa", "δ̈: el elevador acelera su giro"],
      ["Momento", "La inercia del elevador alrededor de la charnela, Ie = me·ke², se opone: −Ie·δ̈"],
      ["Coeficiente", `Dividiendo por ½ρV²·Se·ce y pasando a t/τ: <b>h2 = 2·μe·ke²/(μ²·c²) = ${f3(d.h2, 6)}</b> (el mismo camino que lleva Iyy a h)`],
      ["Qué hace", "Es la «masa» del resorte Chδ: el tercer modo tiene frecuencia ≈ √(|Chδ|/h2). Elevador más pesado o con más ke da un tercer modo más lento"]]; } },
};

function render({ model, el }) {
  let sel = "Cmqd", jugar = true, t0 = performance.now(), visible = true, raf = null;
  el.innerHTML = `<style>
    .dv{font-family:inherit;font-size:13px;color:#222;display:flex;flex-direction:column;gap:8px}
    .dv .gr{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center}
    .dv .gr span.l{font-size:11.5px;color:#666;margin-right:2px}
    .dv button{font:inherit;font-size:12.5px;padding:3px 10px;border:1px solid #b4bcc5;border-radius:4px;background:#f6f7f8;cursor:pointer}
    .dv button:hover{background:#eceef1}.dv button.on{background:#3d4652;color:#fff;border-color:#262a31}
    .dv .caja{border:1px solid #e1e4e8;border-radius:6px;padding:8px 10px;background:#fff}
    .dv table{border-collapse:collapse;width:100%}.dv td{padding:5px 8px;vertical-align:top;border-top:1px solid #eef0f2;font-size:12.5px}
    .dv td.k{color:#666;white-space:nowrap;width:150px}
    .dv .def{border-left:4px solid #3d4652;background:#f4f6f8;border-radius:0 6px 6px 0;padding:8px 12px}
    .dv .def-t{font-size:11.5px;color:#666;text-transform:uppercase;letter-spacing:0.03em;margin-bottom:4px}
    .dv .def-c{font-size:13.5px;line-height:1.5}
  </style><div class="dv"><div class="grupos"></div>
  <div class="caja"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:10px"><b class="tit"></b><button class="play">Pausa</button></div>
  <div class="causa" style="color:#555;margin:2px 0 4px"></div><svg viewBox="0 0 760 310" style="width:100%"></svg></div>
  <div class="def"><div class="def-t">Definición de cátedra (para responder textual)</div><div class="def-c"></div></div>
  <div class="caja"><table class="cad"></table></div></div>`;
  const $ = (s) => el.querySelector(s), svg = $("svg");
  const grupos = {}; Object.entries(ESC).forEach(([k, e]) => { (grupos[e.g] = grupos[e.g] || []).push(k); });
  function botones() {
    $(".grupos").innerHTML = Object.entries(grupos).map(([g, ks]) => `<div class="gr" style="margin-bottom:4px"><span class="l">${g}:</span>${ks.map((k) => `<button data-k="${k}" class="${k === sel ? "on" : ""}">${ESC[k].n}</button>`).join("")}</div>`).join("");
    el.querySelectorAll(".grupos button").forEach((b) => b.onclick = () => { sel = b.dataset.k; botones(); cadena(); cuadro(); });
  }
  const datos = () => { const p = model.get("p"); return p && p.m ? [deriv(p, model.get("xcg")), p] : [null, null]; };
  function cadena() {
    const [d, p] = datos(); const e = ESC[sel];
    $(".tit").textContent = e.tit; $(".causa").textContent = e.causa; $(".def-c").innerHTML = e.def || "";
    $(".cad").innerHTML = d ? e.cadena(d, p).map(([k, v]) => `<tr><td class="k">${k}</td><td>${v}</td></tr>`).join("") : "";
  }
  function cuadro() { const [d, p] = datos(); if (!d) return; const t = (performance.now() - t0) / 1000; svg.innerHTML = ESC[sel].dibujo(t, d, p); }
  function bucle() { raf = null; if (jugar && visible) { cuadro(); raf = requestAnimationFrame(bucle); } }
  const arrancar = () => { if (!raf && jugar && visible) raf = requestAnimationFrame(bucle); };
  $(".play").onclick = () => { jugar = !jugar; $(".play").textContent = jugar ? "Pausa" : "Seguir"; if (jugar) { arrancar(); } };
  new IntersectionObserver((es) => { visible = es[0].isIntersecting; arrancar(); }).observe(el);
  model.on("change:p", () => { cadena(); cuadro(); });
  model.on("change:xcg", () => { cadena(); cuadro(); });
  botones(); cadena(); cuadro(); arrancar();
}
export default { render };
'''
        p = _tl.Dict({}).tag(sync=True)
        xcg = _tl.Float(40.5).tag(sync=True)

    deriv_widget = _Derivativas()
    deriv_ui = mo.ui.anywidget(deriv_widget)
    return deriv_ui, deriv_widget


@app.cell(hide_code=True)
def _(P, deriv_widget):
    deriv_widget.p = {k: float(v) for k, v in P.items() if k != "xcg"}
    deriv_widget.xcg = float(P["xcg"])
    return


@app.cell(hide_code=True)
def _(deriv_ui, mo):
    mo.vstack([
        mo.md(r"""
    ### 4.2 Cómo nace cada derivativa

    Elegí una derivativa. El dibujo muestra la **causa** (un ángulo, una velocidad de giro, una deflexión o una aceleración),
    **qué ve el aire** (la velocidad relativa y el ángulo que cambia), **qué fuerza aparece** y **con qué brazo** termina en un momento.
    Abajo está la misma cadena con los números del avión de la sección 2 (cambian con el Xcg y con los datos de arriba).
    Los ángulos y los retardos están **exagerados** para que se vean.

    Colores: azul, el aire; naranja, una velocidad o aceleración del avión o del elevador; rojo y verde, fuerzas (rojo detrás de la charnela,
    verde delante); gris oscuro, el momento resultante; violeta, la inercia.
        """),
        deriv_ui,
    ], gap=0.6)
    return


@app.cell(hide_code=True)
def _(mo):
    # Cmα̇ paso a paso: tres vistas sincronizadas (el retardo en el tiempo, la diferencia ∝ α̇, resorte y amortiguador)
    import anywidget as _aw
    import traitlets as _tl

    class _CmadPasoAPaso(_aw.AnyWidget):
        _esm = r'''
// Cmα̇ paso a paso: el retardo del downwash en el tiempo, la diferencia ∝ α̇ y la analogía resorte / amortiguador
function render({ model, el }) {
  el.innerHTML = `<style>
    .ca{font-family:inherit;font-size:13px;color:#222;display:flex;flex-direction:column;gap:8px}
    .ca .fila{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
    .ca button{font:inherit;font-size:12.5px;padding:3px 10px;border:1px solid #b4bcc5;border-radius:4px;background:#f6f7f8;cursor:pointer}
    .ca .caja{border:1px solid #e1e4e8;border-radius:6px;padding:6px 8px;background:#fff}
    .ca .pasos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
    .ca .paso{border:1px solid #e1e4e8;border-radius:6px;padding:8px 10px;background:#fafbfc;font-size:12.5px;line-height:1.45}
    .ca .paso b.n{display:inline-block;width:20px;height:20px;border-radius:50%;background:#3d4652;color:#fff;text-align:center;font-size:11.5px;line-height:20px;margin-right:6px}
    .ca input[type=range]{accent-color:#3d4652;vertical-align:middle;width:160px}
  </style>
  <div class="ca">
    <div class="fila"><button class="pp">Pausa</button>
      <label>Retardo Δt (exagerado): <input type="range" class="rt" min="0.1" max="1.2" step="0.05" value="0.5"> <b class="rtv"></b></label>
      <span class="real" style="font-size:12px;color:#666"></span></div>
    <div class="caja"><svg viewBox="0 0 760 530" style="width:100%"></svg></div>
    <div class="pasos"></div>
  </div>`;
  const $ = (s) => el.querySelector(s), svg = $("svg"), rt = $(".rt");
  const W = 2 * Math.PI / 4, A = (t) => Math.sin(W * t), Ad = (t) => W * Math.cos(W * t);
  const CB = "#246bce", CN = "#e67e22", CR = "#c0392b", CV = "#147a68", CI = "#8e44ad", CG = "#7d8791";
  const f = (v, n = 3) => (isFinite(v) ? v.toFixed(n) : "—");
  const txt = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.fs || 12}" fill="${o.c || "#333"}" text-anchor="${o.a || "start"}" font-weight="${o.b ? "bold" : "normal"}">${s}</text>`;
  function flecha(x1, y1, x2, y2, c, w = 2.4) {
    const L = Math.hypot(x2 - x1, y2 - y1); if (L < 2) return "";
    const ux = (x2 - x1) / L, uy = (y2 - y1) / L, k = Math.min(8, L * 0.5), bx = x2 - ux * k, by = y2 - uy * k;
    return `<line x1="${x1}" y1="${y1}" x2="${bx}" y2="${by}" stroke="${c}" stroke-width="${w}"/><path d="M${x2},${y2} L${bx - uy * k * 0.5},${by + ux * k * 0.5} L${bx + uy * k * 0.5},${by - ux * k * 0.5} Z" fill="${c}"/>`;
  }
  function pasos() {
    const p = model.get("p") || {};
    $(".real").textContent = p.lt ? `En el avión real: Δt = lt/V = ${f(p.lt, 2)}/${f(p.V, 0)} = ${f(p.lt / p.V, 3)} s` : "";
    $(".pasos").innerHTML = [
      [1, "α empieza a subir", "En el instante en que sube α, el ala produce más downwash: ε = (dε/dα)·α" + (p.deda ? ` (dε/dα = ${f(p.deda, 4)})` : "") + ". Ese aire «bajado» sale hacia atrás."],
      [2, "El aire tarda en llegar", "Ese aire viaja con la corriente y tarda <b>Δt = lt/V</b> en llegar a la cola. Mientras tanto, la cola sigue recibiendo el downwash viejo, el que el ala producía cuando α era más chico."],
      [3, "La cola ve más ángulo", "Con menos downwash del que le «corresponde», la cola ve un ángulo de ataque mayor que en régimen: <b>Δαt = (dε/dα)·α̇·Δt</b>. Es la zona sombreada del primer gráfico."],
      [4, "Aparece una fuerza extra", "Ese Δαt da una sustentación extra en la cola, a lt del CG: un momento que baja la nariz <b>mientras α sube</b> (y la sube mientras α baja)."],
      [5, "Depende de α̇, no de α", "La diferencia es grande cuando α cambia rápido y cero cuando α está quieto, aunque α sea grande (segundo gráfico). Por eso es una derivativa <b>respecto de α̇</b>."],
      [6, "Es un amortiguador", "Siempre se opone al cambio de α: frena el movimiento, no lo devuelve a una posición. Quita energía al corto período sin cambiar casi su frecuencia" + (p.Cmad ? ` (Cmα̇ = ${f(p.Cmad, 4)}; de libro, ×2μ: ${f(p.Cmad * 2 * p.mu, 2)})` : "") + "."],
    ].map(([n, t, d]) => `<div class="paso"><b class="n">${n}</b><b>${t}</b><br>${d}</div>`).join("");
  }
  function cuadro(T) {
    const dt = parseFloat(rt.value); $(".rtv").textContent = dt.toFixed(2) + " s";
    const x0 = 80, x1 = 690, tw = 6, X = (t) => x0 + (t - (T - tw)) / tw * (x1 - x0);
    let o = "";
    // ---------- panel A: lo que produce el ala y lo que llega a la cola ----------
    const yA = 138, hA = 60, YA = (v) => yA - v * hA;
    o += txt(10, 18, "1. En el tiempo: el downwash que produce el ala ahora y el que llega a la cola", { fs: 12.5, b: true });
    o += `<line x1="${x0}" y1="${yA}" x2="${x1}" y2="${yA}" stroke="#ddd"/>`;
    let pa = "", pb = "", relleno = "";
    const ts = []; for (let t = T - tw; t <= T + 1e-9; t += 0.03) ts.push(t);
    ts.forEach((t, i) => { pa += (i ? "L" : "M") + X(t).toFixed(1) + "," + YA(A(t)).toFixed(1); pb += (i ? "L" : "M") + X(t).toFixed(1) + "," + YA(A(t - dt)).toFixed(1); });
    relleno = "M" + ts.map((t) => X(t).toFixed(1) + "," + YA(A(t)).toFixed(1)).join(" L") + " L" + ts.slice().reverse().map((t) => X(t).toFixed(1) + "," + YA(A(t - dt)).toFixed(1)).join(" L") + " Z";
    o += `<path d="${relleno}" fill="${CR}" opacity="0.13"/>`;
    o += `<path d="${pa}" fill="none" stroke="${CB}" stroke-width="2.4"/><path d="${pb}" fill="none" stroke="${CN}" stroke-width="2.4" stroke-dasharray="6,4"/>`;
    o += `<line x1="${x1}" y1="${yA - hA - 8}" x2="${x1}" y2="${yA + hA + 8}" stroke="#333" stroke-dasharray="3,3"/>` + txt(x1, yA + hA + 22, "ahora", { a: "middle", fs: 11, c: "#333" });
    const va = A(T), vb = A(T - dt);
    o += `<circle cx="${x1}" cy="${YA(va)}" r="5" fill="${CB}"/><circle cx="${x1}" cy="${YA(vb)}" r="5" fill="${CN}"/>`;
    o += `<line x1="${x1 + 12}" y1="${YA(va)}" x2="${x1 + 12}" y2="${YA(vb)}" stroke="${CR}" stroke-width="3"/>` + txt(x1 + 18, (YA(va) + YA(vb)) / 2 + 4, "Δε", { c: CR, b: true });
    // flecha "Δt" entre la curva azul y la naranja
    const tp = T - 1.2; o += flecha(X(tp - dt), YA(A(tp - dt)) - 10, X(tp), YA(A(tp - dt)) - 10, "#555", 1.4) + txt(X(tp - dt / 2), YA(A(tp - dt)) - 15, "Δt", { a: "middle", fs: 11, c: "#555" });
    o += `<line x1="14" y1="40" x2="38" y2="40" stroke="${CB}" stroke-width="2.4"/>` + txt(44, 44, "downwash que produce el ala ahora (∝ α)", { fs: 11.5, c: CB });
    o += `<line x1="14" y1="58" x2="38" y2="58" stroke="${CN}" stroke-width="2.4" stroke-dasharray="6,4"/>` + txt(44, 62, "el que llega a la cola: el de hace Δt", { fs: 11.5, c: CN });
    o += txt(14, 76, "sombreado: lo que le falta de downwash a la cola", { fs: 11, c: CR });
    // ---------- panel B: la diferencia es α̇·Δt ----------
    const yB = 300, sB = 46 / (2 * Math.sin(W * dt / 2) + 1e-9), YB = (v) => yB - v * sB;   // escala ajustada a Δt: se ve la forma
    o += txt(10, 228, "2. La diferencia: la cola ve Δαt = (dε/dα)·[α(t) − α(t − Δt)] ≈ (dε/dα)·α̇·Δt", { fs: 12.5, b: true });
    o += `<line x1="${x0}" y1="${yB}" x2="${x1}" y2="${yB}" stroke="#bbb"/>` + txt(x0 - 6, yB + 4, "0", { a: "end", fs: 11, c: "#888" });
    let pd = "", pv = "", fd = "M" + X(ts[0]).toFixed(1) + "," + yB;
    ts.forEach((t, i) => { const d = A(t) - A(t - dt); pd += (i ? "L" : "M") + X(t).toFixed(1) + "," + YB(d).toFixed(1); fd += " L" + X(t).toFixed(1) + "," + YB(d).toFixed(1); pv += (i ? "L" : "M") + X(t).toFixed(1) + "," + YB(Ad(t - dt / 2) * dt).toFixed(1); });
    fd += " L" + X(ts[ts.length - 1]).toFixed(1) + "," + yB + " Z";
    o += `<path d="${fd}" fill="${CR}" opacity="0.13"/><path d="${pd}" fill="none" stroke="${CR}" stroke-width="2.4"/><path d="${pv}" fill="none" stroke="#222" stroke-width="1.3" stroke-dasharray="3,3"/>`;
    o += `<line x1="${x1}" y1="${yB - 52}" x2="${x1}" y2="${yB + 52}" stroke="#333" stroke-dasharray="3,3"/><circle cx="${x1}" cy="${YB(va - vb)}" r="5" fill="${CR}"/>`;
    o += txt(x0, yB - 50, "rojo: Δαt extra en la cola", { fs: 11.5, c: CR }) + txt(x0 + 200, yB - 50, "negro punteado: α̇·Δt (la misma curva)", { fs: 11.5, c: "#222" });
    o += txt(x0, yB + 58, "Es máxima cuando α pasa por cero subiendo rápido, y nula en los picos de α (ahí α está quieto, aunque sea máximo).", { fs: 11, c: "#555" }) + txt(x0, yB + 72, "Escala ajustada a Δt: en valor, crece con Δt.", { fs: 11, c: "#888" });
    // ---------- panel C: resorte (Cmα) y amortiguador (Cmα̇) ----------
    const yC = 455, xc = 430 + 120 * va, vel = Ad(T);
    o += txt(10, 388, "3. Resorte y amortiguador: Cmα empuja según α (dónde está), Cmα̇ según α̇ (qué tan rápido se mueve)", { fs: 12.5, b: true });
    o += `<rect x="150" y="${yC - 40}" width="10" height="80" fill="#9aa3ad"/>`;
    // resorte
    let rz = `M160,${yC - 14}`; const n = 10, L = xc - 40 - 160; for (let i = 1; i <= n; i++) rz += ` L${160 + L * (i - 0.5) / n},${yC - 14 + (i % 2 ? -9 : 9)}`; rz += ` L${xc - 40},${yC - 14}`;
    o += `<path d="${rz}" fill="none" stroke="${CV}" stroke-width="2"/>` + txt(165, yC - 30, "resorte = Cmα", { fs: 11, c: CV });
    // amortiguador
    const xm = 160 + (xc - 40 - 160) * 0.45;
    o += `<line x1="160" y1="${yC + 16}" x2="${xm}" y2="${yC + 16}" stroke="${CI}" stroke-width="2"/><rect x="${xm}" y="${yC + 6}" width="46" height="20" fill="none" stroke="${CI}" stroke-width="2"/>`;
    o += `<line x1="${xm + 30}" y1="${yC + 9}" x2="${xm + 30}" y2="${yC + 23}" stroke="${CI}" stroke-width="3"/><line x1="${xm + 30}" y1="${yC + 16}" x2="${xc - 40}" y2="${yC + 16}" stroke="${CI}" stroke-width="2"/>` + txt(165, yC + 42, "amortiguador = Cmα̇", { fs: 11, c: CI });
    o += `<rect x="${xc - 40}" y="${yC - 28}" width="80" height="56" rx="5" fill="#eef1f4" stroke="#5d6d7e"/>` + txt(xc, yC + 4, "α", { a: "middle", fs: 14, b: true });
    o += `<line x1="430" y1="${yC - 46}" x2="430" y2="${yC + 46}" stroke="#bbb" stroke-dasharray="3,3"/>` + txt(430, yC + 58, "equilibrio", { a: "middle", fs: 10.5, c: "#888" });
    o += flecha(xc, yC - 34, xc - 70 * va, yC - 34, CV, 2.6) + flecha(xc, yC + 34, xc - 32 * vel, yC + 34, CI, 2.6);
    o += txt(610, yC - 16, "verde: −k·α (según α)", { fs: 11.5, c: CV }) + txt(610, yC + 2, "violeta: −c·α̇ (según α̇)", { fs: 11.5, c: CI });
    o += txt(610, yC + 22, Math.abs(vel) > 1.2 ? "pasa rápido: frena fuerte" : (Math.abs(va) > 0.9 ? "en el pico: casi no frena" : ""), { fs: 11, c: "#555" });
    svg.innerHTML = o;
  }
  let jugar = true, visible = true, t0 = performance.now(), tPausa = 0, raf = null;
  const tAhora = () => (jugar ? (performance.now() - t0) / 1000 : tPausa) + 6;
  const bucle = () => { raf = null; if (jugar && visible) { cuadro(tAhora()); raf = requestAnimationFrame(bucle); } };
  const arrancar = () => { if (!raf && jugar && visible) raf = requestAnimationFrame(bucle); };
  $(".pp").onclick = () => { if (jugar) { tPausa = (performance.now() - t0) / 1000; jugar = false; $(".pp").textContent = "Seguir"; } else { t0 = performance.now() - tPausa * 1000; jugar = true; $(".pp").textContent = "Pausa"; arrancar(); } };
  rt.oninput = () => cuadro(tAhora());
  new IntersectionObserver((es) => { visible = es[0].isIntersecting; arrancar(); }).observe(el);
  model.on("change:p", pasos);
  pasos(); cuadro(tAhora()); arrancar();
}
export default { render };
'''
        p = _tl.Dict({}).tag(sync=True)

    cmad_widget = _CmadPasoAPaso()
    cmad_ui = mo.ui.anywidget(cmad_widget)
    return cmad_ui, cmad_widget


@app.cell(hide_code=True)
def _(P, cmad_widget, derivativas):
    _d = derivativas(P)
    cmad_widget.p = {"lt": float(_d["lt"]), "V": float(P["V"]), "deda": float(P["deda"]), "Cmad": float(_d["Cmad"]), "mu": float(_d["mu"])}
    return


@app.cell(hide_code=True)
def _(cmad_ui, mo):
    mo.vstack([
        mo.md(r"""
    #### Cmα̇ paso a paso: el retardo del downwash

    Cmα̇ es un efecto **en el tiempo**: no depende de cuánto vale α sino de **qué tan rápido cambia**. Las tres vistas se mueven juntas.
    En la primera, el ala produce downwash según el α de **ahora** (azul), pero a la cola le llega el de **hace Δt** (naranja):
    la diferencia (sombreada) es el ángulo de más que ve la cola. La segunda muestra que esa diferencia es **la misma curva que α̇**.
    La tercera es la analogía mecánica: Cmα es el resorte (empuja según dónde está α) y Cmα̇ un amortiguador (frena según qué tan rápido se mueve).
    Agrandá el retardo para ver mejor el desfase; en el avión real es de centésimas de segundo.
        """),
        cmad_ui,
    ], gap=0.6)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md(r"""
    ---
    ### 4.3 Deducciones y procedimientos para el escrito

    Números del informe G04 (Rev. 25/11). Las raíces λ están en unidades de t/τ; los períodos y tiempos, en segundos.
    Abrí cada bloque para estudiarlo; conviene escribir cada deducción a mano, sin mirar.
        """),
        mo.accordion({
            "Hipótesis y deducciones (D0 a D13)": mo.md(r"""
    ### D0. Hipótesis del análisis (MDV20, son 7, en orden)

    Antes de aplicar Newton se plantean siete hipótesis. Conviene saberlas en orden y saber **qué pasa si no se cumple** cada una.

    **1. Cuerpo rígido.** La distancia entre dos puntos cualesquiera del avión no cambia: el movimiento es la traslación del CG más la rotación alrededor de él.
    *Si no se cumple:* el avión se deforma (aeroelasticidad), las derivativas cambian con la deformación, dejan de ser constantes y el sistema no se puede resolver como está planteado.

    **2. Tierra fija.** La terna tierra (geodésica) se toma como **inercial**, que es donde vale Newton.
    *Por qué vale:* el análisis dura poco y la rotación de la Tierra es despreciable frente a las velocidades angulares de la perturbación. Para vehículos que salen de la atmósfera o van muy lejos hay que usar ternas estelares.

    **3. Atmósfera fija a la Tierra.** No hay viento medio y las propiedades del aire son constantes durante el análisis.

    **4. Masa y distribución de masa constantes.** La masa, la posición del CG y los momentos de inercia no cambian.
    *Por qué vale:* el combustible que se quema en el tiempo del análisis (un fugoide dura alrededor de un minuto) es ínfimo.

    **5. Plano de simetría.** El plano de simetría **geométrico** (de forma), el **aerodinámico** (mismas fuerzas a cada lado) y el **inercial** (misma masa a cada lado) coinciden. Entonces el CG está en ese plano y los productos de inercia se anulan:

    $$
    I_{xy} = I_{yz} = 0
    $$

    El eje $y$ es principal de inercia, y por eso el movimiento longitudinal se **desacopla** del lateral.
    *Si no se cumple:* por ejemplo, al soltar una carga de un ala el plano inercial se corre del geométrico, aparecen productos de inercia y el sistema planteado deja de valer.

    **6. Equilibrio previo de fuerzas y momentos.** El avión vuela en equilibrio estacionario antes de la perturbación (en la fase, el crucero):

    $$
    \sum F = 0, \qquad \sum M_{cg} = 0 \qquad \text{(antes de la perturbación)}
    $$

    *Ojo:* el equilibrio **dinámico** no puede ser hipótesis, porque es justamente lo que se estudia.
    *Para qué sirve:* para **linealizar con Taylor** alrededor de ese punto. Cada fuerza y momento se escribe como su valor de equilibrio más las variaciones, con derivativas evaluadas en el equilibrio, que quedan **constantes**:

    $$
    F = F_0 + \frac{\partial F}{\partial u}\,\Delta u + \frac{\partial F}{\partial \alpha}\,\Delta\alpha + \frac{\partial F}{\partial \theta}\,\Delta\theta + \cdots
    $$

    **7. Pequeñas perturbaciones.** Las variaciones respecto del equilibrio son chicas: alrededor del **10 % en velocidad** y del **5 % en ángulos**. Se aproxima:

    $$
    \sin\theta \approx \theta, \qquad \cos\theta \approx 1, \qquad \Delta a \cdot \Delta b \approx 0
    $$

    *Para qué sirve:* junto con la anterior, deja el sistema **lineal, homogéneo y a coeficientes constantes**, que se resuelve con la solución exponencial de Euler (D5).

    **Para responder "¿por qué se fija un punto de equilibrio?":** porque se linealiza con Taylor alrededor de ese punto; las derivativas se evalúan ahí y quedan constantes.

    ### D1. Adimensionalización: τ, μ, h y el CL/2

    **Paso 1.** Ecuación de fuerzas en X para la perturbación:

    $$
    m\,\frac{d\,\Delta V}{dt} = \Delta F_x
    $$

    **Paso 2.** Se divide todo por $\rho S V^2$ y se escribe la velocidad relativa $u = \Delta V / V$:

    $$
    \frac{m}{\rho S V^2}\,\frac{d\,\Delta V}{dt} = \frac{m}{\rho S V}\,\frac{d}{dt}\!\left(\frac{\Delta V}{V}\right) = \tau\,\frac{du}{dt} = \frac{du}{d(t/\tau)}
    $$

    **Paso 3.** Queda definido el tiempo aerodinámico:

    $$
    \tau = \frac{m}{\rho S V} = 4{,}40\ \text{s}
    $$

    **Paso 4.** El peso, dividido por $\rho S V^2$, da el término de la ecuación X:

    $$
    \frac{W}{\rho S V^2} = \frac{1}{2}\,\frac{W}{\tfrac{1}{2}\rho V^2 S} = \frac{C_L}{2}
    $$

    **Paso 5.** Ecuación de momentos. Se divide por $\tfrac{1}{2}\rho V^2 S c$ y se pasa a $t/\tau$ ($\ddot\theta = \theta''/\tau^2$):

    $$
    I_{yy}\,\ddot\theta = \tfrac{1}{2}\rho V^2 S c\; C_m \quad\Longrightarrow\quad \frac{I_{yy}}{\tfrac{1}{2}\rho V^2 S c\,\tau^2}\;\theta'' = C_m
    $$

    **Paso 6.** Con $I_{yy} = m\,k_{yy}^2$ y $\tau = m/(\rho S V)$, el coeficiente de $\theta''$ es $h$:

    $$
    h = \frac{2\,m\,k_{yy}^2\,\rho^2 S^2 V^2}{\rho V^2 S c\; m^2} = \frac{2}{\mu}\left(\frac{k_{yy}}{c}\right)^2, \qquad \mu = \frac{m}{\rho S c}
    $$

    **Paso 7.** Identidad que se usa en todas las derivativas:

    $$
    V\,\tau = \frac{m}{\rho S} = \mu\,c
    $$

    Valores: $\tau = 4{,}40$ s, $\mu = 243{,}7$, $h = 0{,}0203$, $C_L/2 = 0{,}337$.

    ### D2. Cmθ̇: amortiguamiento en cabeceo

    **Paso 1.** El avión rota con $q$. La cola, a $l_t$ del CG, ve un ángulo de ataque extra (curvatura del vuelo, Fase 4):

    $$
    \Delta\alpha_t = \frac{q\,l_t}{V}
    $$

    **Paso 2.** Ese ángulo genera un momento de la cola:

    $$
    \Delta C_m = -a_t\,V_H\,\eta_t\;\Delta\alpha_t = -a_t\,V_H\,\eta_t\,\frac{l_t}{V}\;q
    $$

    **Paso 3.** Se pasa a tiempo adimensional ($q = \theta'/\tau$) y se usa $V\tau = \mu c$:

    $$
    \Delta C_m = -a_t\,V_H\,\eta_t\,\frac{l_t}{V\,\tau}\;\theta' = -a_t\,V_H\,\eta_t\,\frac{l_t}{\mu\,c}\;\theta'
    $$

    **Paso 4.** Se multiplica por 1,1 para sumar el aporte de ala y fuselaje:

    $$
    C_{m\dot\theta} = -1{,}1\;a_t\,V_H\,\eta_t\,\frac{l_t}{c\,\mu} = -0{,}0701
    $$

    ### D3. Cmα̇: retardo del downwash

    **Paso 1.** El downwash que llega a la cola lo produjo el ala hace $\Delta t = l_t / V$:

    $$
    \varepsilon(t) = \frac{d\varepsilon}{d\alpha}\left(\alpha - \dot\alpha\,\frac{l_t}{V}\right)
    $$

    **Paso 2.** La cola ve $\alpha_t = \alpha - \varepsilon$, así que aparece un ángulo extra:

    $$
    \Delta\alpha_t = +\,\frac{d\varepsilon}{d\alpha}\,\frac{l_t}{V}\;\dot\alpha
    $$

    **Paso 3.** Momento de la cola y paso a $t/\tau$:

    $$
    \Delta C_m = -a_t\,V_H\,\eta_t\,\frac{d\varepsilon}{d\alpha}\,\frac{l_t}{V}\;\dot\alpha = -a_t\,V_H\,\eta_t\,\frac{d\varepsilon}{d\alpha}\,\frac{l_t}{\mu\,c}\;\alpha'
    $$

    **Paso 4.** Resultado (depende de la velocidad con que cambia α, no de α):

    $$
    C_{m\dot\alpha} = -a_t\,V_H\,\eta_t\,\frac{l_t}{c\,\mu}\,\frac{d\varepsilon}{d\alpha} = -0{,}0059
    $$

    ### D4. Cmα y CDα

    **Rigidez:** es la ecuación de estabilidad de la Fase 2 por la pendiente de sustentación.

    $$
    C_{m\alpha} = \frac{dC_m}{dC_L}\,\frac{dC_L}{d\alpha} = C_{L\alpha}\left(\frac{dC_m}{dC_L}\right)_{\!fijos} = -C_{L\alpha}\,(N_0 - x_{cg}) = -1{,}283
    $$

    **Resistencia:** se deriva la polar; la parásita no depende de α.

    $$
    C_D = C_{D0} + K\,C_L^2 \quad\Longrightarrow\quad C_{D\alpha} = 2K\,C_L\,C_{L\alpha} = 0{,}2247
    $$

    ### D5. De las ecuaciones a la cuártica (Euler)

    **Paso 1.** Se propone una solución exponencial. Derivar respecto de $t/\tau$ pasa a ser multiplicar por λ:

    $$
    u = u_1\,e^{\lambda t/\tau},\qquad \alpha = \alpha_1\,e^{\lambda t/\tau},\qquad \theta = \theta_1\,e^{\lambda t/\tau}
    $$

    **Paso 2.** El sistema queda algebraico y homogéneo en $u_1, \alpha_1, \theta_1$. Para que haya solución distinta de la trivial (sin perturbación), el determinante tiene que ser nulo. Filas: X, Z y M; columnas: u, α y θ.

    $$
    \begin{vmatrix} \lambda + C_D & \tfrac{1}{2}\left(C_{D\alpha} - C_L\right) & \tfrac{1}{2}C_L \\[4pt] C_L & \lambda + \tfrac{1}{2}C_{L\alpha} & -\lambda \\[4pt] 0 & C_{m\alpha} + C_{m\dot\alpha}\,\lambda & C_{m\dot\theta}\,\lambda - h\,\lambda^2 \end{vmatrix} = 0
    $$

    **Paso 3.** Al desarrollar el determinante sale la cuártica de estabilidad:

    $$
    A\lambda^4 + B\lambda^3 + C\lambda^2 + D\lambda + E = 0
    $$

    ### D6. Aproximación del corto período (u = 0)

    **Paso 1.** Se parte del determinante completo de mandos fijos (D5). En el corto período la velocidad no llega a cambiar: **u = 0**, así que se elimina la **columna de u**. Como queda una incógnita menos, sobra una ecuación y se elimina la **fila X** (fuerzas a lo largo de la trayectoria), que es la que gobierna la velocidad.

    $$
    \begin{array}{c|ccc|l} & \color{#c0392b}{u} & \alpha & \theta & \\ \hline \color{#c0392b}{X} & {\color{#c0392b}\cancel{\color{#a3aab2}{\lambda + C_D}}} & {\color{#c0392b}\cancel{\color{#a3aab2}{\tfrac{1}{2}\left(C_{D\alpha} - C_L\right)}}} & {\color{#c0392b}\cancel{\color{#a3aab2}{\tfrac{1}{2}C_L}}} & \color{#c0392b}{\;\leftarrow\ \text{fila eliminada}} \\[6pt] Z & {\color{#c0392b}\cancel{\color{#a3aab2}{C_L}}} & \lambda + \tfrac{1}{2}C_{L\alpha} & -\lambda &  \\[6pt] M & {\color{#c0392b}\cancel{\color{#a3aab2}{0}}} & C_{m\alpha} + C_{m\dot\alpha}\,\lambda & C_{m\dot\theta}\,\lambda - h\,\lambda^2 &  \end{array}
    $$

    **Paso 2.** Lo que queda es el determinante 2×2 de las ecuaciones **Z y M**, en las incógnitas **α y θ**:

    $$
    \begin{vmatrix} \lambda + \tfrac{1}{2}C_{L\alpha} & -\lambda \\[6pt] C_{m\alpha} + C_{m\dot\alpha}\,\lambda & C_{m\dot\theta}\,\lambda - h\,\lambda^2 \end{vmatrix} = 0
    $$

    **Paso 3.** Se desarrolla el determinante:

    $$
    \left(\lambda + \tfrac{1}{2}C_{L\alpha}\right)\left(C_{m\dot\theta}\,\lambda - h\,\lambda^2\right) + \lambda\left(C_{m\alpha} + C_{m\dot\alpha}\,\lambda\right) = 0
    $$

    **Paso 4.** Se divide por $-h\lambda$ (se descarta la raíz nula):

    $$
    \lambda^2 + \left[\frac{C_{L\alpha}}{2} - \frac{C_{m\dot\theta} + C_{m\dot\alpha}}{h}\right]\lambda - \frac{C_{m\alpha} + \tfrac{1}{2}\,C_{L\alpha}\,C_{m\dot\theta}}{h} = 0
    $$

    **Paso 5.** Se compara con $\lambda^2 + 2\zeta\omega_n\,\lambda + \omega_n^2 = 0$:

    $$
    \omega_n^2 = -\,\frac{C_{m\alpha} + \tfrac{1}{2}\,C_{L\alpha}\,C_{m\dot\theta}}{h} \qquad\qquad 2\zeta\omega_n = \frac{C_{L\alpha}}{2} - \frac{C_{m\dot\theta} + C_{m\dot\alpha}}{h}
    $$

    La rigidez ($C_{m\alpha}$) fija la frecuencia; los amortiguamientos ($C_{m\dot\theta}$, $C_{m\dot\alpha}$) fijan σ. Da $\lambda = -2{,}91 \pm 7{,}86\,i$.

    ### D7. Fugoide de Lanchester (α = cte)

    **Paso 1.** Se parte del mismo determinante completo (D5). En el fugoide el ángulo de ataque casi no cambia: **α = cte (Δα = 0)**, así que se elimina la **columna de α**. Además el movimiento es tan lento que el avión se mantiene equilibrado en cabeceo: se desprecian los momentos y se elimina la **fila M**.

    $$
    \begin{array}{c|ccc|l} & u & \color{#c0392b}{\alpha} & \theta & \\ \hline X & \lambda + C_D & {\color{#c0392b}\cancel{\color{#a3aab2}{\tfrac{1}{2}\left(C_{D\alpha} - C_L\right)}}} & \tfrac{1}{2}C_L &  \\[6pt] Z & C_L & {\color{#c0392b}\cancel{\color{#a3aab2}{\lambda + \tfrac{1}{2}C_{L\alpha}}}} & -\lambda &  \\[6pt] \color{#c0392b}{M} & {\color{#c0392b}\cancel{\color{#a3aab2}{0}}} & {\color{#c0392b}\cancel{\color{#a3aab2}{C_{m\alpha} + C_{m\dot\alpha}\,\lambda}}} & {\color{#c0392b}\cancel{\color{#a3aab2}{C_{m\dot\theta}\,\lambda - h\,\lambda^2}}} & \color{#c0392b}{\;\leftarrow\ \text{fila eliminada}} \end{array}
    $$

    **Paso 2.** Lo que queda es el determinante 2×2 de las ecuaciones **X y Z**, en las incógnitas **u y θ**. Al desarrollarlo sale la ecuación del fugoide:

    $$
    \begin{vmatrix} \lambda + C_D & \tfrac{1}{2}C_L \\[6pt] C_L & -\lambda \end{vmatrix} = 0 \quad\Longrightarrow\quad -\lambda\left(\lambda + C_D\right) - \frac{C_L^2}{2} = 0
    $$

    Cambiando el signo:

    $$
    \lambda^2 + C_D\,\lambda + \frac{C_L^2}{2} = 0
    $$

    **Paso 3.** Frecuencia y período:

    $$
    \xi \approx \frac{C_L}{\sqrt{2}} \qquad\Longrightarrow\qquad T = \frac{2\pi\,\tau}{\xi} = \frac{2\sqrt{2}\,\pi\,\tau}{C_L}
    $$

    **Paso 4.** Como $\tau / C_L = V/(2g)$, el período depende solo de la velocidad:

    $$
    \frac{\tau}{C_L} = \frac{m}{\rho S V}\cdot\frac{\rho V^2 S}{2\,m\,g} = \frac{V}{2g} \qquad\Longrightarrow\qquad T = \pi\sqrt{2}\;\frac{V}{g} = 58\ \text{s}
    $$

    **Paso 5.** Amortiguamiento (depende de la eficiencia aerodinámica):

    $$
    \zeta = \frac{C_D / 2}{C_L / \sqrt{2}} = \frac{C_D}{\sqrt{2}\,C_L} = 0{,}048
    $$

    ### D8. De λ a valores físicos

    **Paso 1.** Con $\lambda = \sigma \pm i\,\xi$ (en $t/\tau$), cada modo responde:

    $$
    x(t) = x_0\;e^{\sigma t/\tau}\cos\!\left(\xi\,\frac{t}{\tau} + \varphi\right)
    $$

    **Paso 2.** Tiempo a mitad de amplitud ($e^{\sigma t/\tau} = 1/2$):

    $$
    t_{1/2} = \frac{\tau\,\ln(0{,}5)}{\sigma} = \frac{0{,}693\;\tau}{|\sigma|}
    $$

    **Paso 3.** Período, amortiguamiento relativo y frecuencia natural:

    $$
    T = \frac{2\pi\,\tau}{\xi} \qquad\quad \zeta = \frac{-\sigma}{\sqrt{\sigma^2 + \xi^2}} \qquad\quad \omega_n = \frac{|\lambda|}{\tau}
    $$

    Corto período: $T = 3{,}52$ s, $t_{1/2} = 1{,}05$ s, $\zeta = 0{,}347$. Fugoide: $T = 61$ s, $\zeta = 0{,}041$.

    ### D9. Routh y la estática

    **Condición de estabilidad** (cuártica con $A = 1$):

    $$
    A,\ B,\ C,\ D,\ E > 0 \qquad\text{y}\qquad R = B\,C\,D - A\,D^2 - B^2\,E > 0
    $$

    $R = 0$ es la frontera (oscilación de amplitud constante); $R < 0$ da un par complejo con $\sigma > 0$.

    **El término independiente** (Perkins 10-95):

    $$
    E = -\,\frac{C_L^2}{2h}\;C_{m\alpha}
    $$

    Si $C_{m\alpha} < 0$, $E > 0$. En $N_0$, $C_{m\alpha} = 0$ y $E = 0$: una raíz pasa por cero. Detrás de $N_0$ aparece la divergencia. La estática es el límite de la dinámica.

    ### D10. Mandos libres con V = cte

    **Paso 1.** Con V constante: $u = 0$ (se borra la columna de u) y $\sum F_x = m\,a_x = 0$ (se borra la fila X).

    **Paso 2.** Sin la ecuación X se pierde el término del peso; θ queda solo con sus derivadas y aparece $\lambda = 0$. Se descarta dividiendo la columna de θ por λ (así lo escribe Perkins, 10-109). Columnas: α, θ y δe.

    $$
    \begin{vmatrix} \tfrac{1}{2}C_{L\alpha} + \lambda & -1 & 0 \\[4pt] C_{m\alpha} + C_{m\dot\alpha}\,\lambda & C_{m\dot\theta} - h\,\lambda & C_{m\delta} + C_{m\dot\delta}\,\lambda \\[4pt] C_{h\alpha} - h_1\,\lambda & C_{h\dot\theta} + h_1 - (h_2 + l_1)\,\lambda & C_{h\delta} + C_{h\dot\delta}\,\lambda - h_2\,\lambda^2 \end{vmatrix} = 0
    $$

    **Paso 3.** Sale una cuártica con dos modos: el segundo y el tercero. Los modos rápidos difieren menos del 0,2 % de los del sistema completo (séxtica).

    ### D11. Flotación del elevador

    Con el bastón suelto el momento de charnela es nulo:

    $$
    C_h = C_{h\alpha}\,\alpha + C_{h\delta}\,\delta = 0 \qquad\Longrightarrow\qquad \delta_{flot} = -\,\frac{C_{h\alpha}}{C_{h\delta}}\;\alpha
    $$

    Con $C_{h\alpha}$ y $C_{h\delta}$ negativos, al subir α el elevador flota con el borde de fuga hacia arriba.

    ### D12. Modos a mandos libres

    **Paso 1.** Al soltar el bastón aparece un grado de libertad nuevo, $\delta_e$, con su propia ecuación: la de charnela (momento de charnela total nulo en todo instante). Filas: X, Z, M y Ch; columnas: u, α, θ y δe.

    $$
    \begin{vmatrix} \lambda + C_D & \tfrac{1}{2}\left(C_{D\alpha} - C_L\right) & \tfrac{1}{2}C_L & 0 \\[6pt] C_L & \lambda + \tfrac{1}{2}C_{L\alpha} & -\lambda & 0 \\[6pt] 0 & C_{m\alpha} + C_{m\dot\alpha}\,\lambda & C_{m\dot\theta}\,\lambda - h\,\lambda^2 & C_{m\delta} + C_{m\dot\delta}\,\lambda \\[6pt] 0 & C_{h\alpha} - h_1\,\lambda & \left(C_{h\dot\theta} + h_1\right)\lambda - \left(h_2 + l_1\right)\lambda^2 & C_{h\delta} + C_{h\dot\delta}\,\lambda - h_2\,\lambda^2 \end{vmatrix} = 0
    $$

    **Paso 2.** Cuenta de grados: u y α entran con derivada primera; θ y δe con derivada segunda (inercias $h$ y $h_2$). El orden total es 1 + 1 + 2 + 2 = 6, así que sale una **séxtica**:

    $$
    a_6\,\lambda^6 + a_5\,\lambda^5 + a_4\,\lambda^4 + a_3\,\lambda^3 + a_2\,\lambda^2 + a_1\,\lambda + a_0 = 0
    $$

    **Paso 3.** Sus seis raíces forman **tres pares complejos**, es decir, tres modos oscilatorios:

    | Modo | Raíz (t/τ) | T | Se corresponde con |
    |---|---|---|---|
    | Fugoide | −0,017 ± 0,41i | 67 s | El fugoide de mandos fijos (casi igual) |
    | Segundo modo | −3,13 ± 9,05i | 3,05 s | El corto período, modificado por el elevador suelto |
    | Tercer modo | −12,8 ± 54,0i | 0,51 s | Ninguno: es nuevo, es el modo propio del elevador |

    **Qué representa cada uno:**

    - **Fugoide:** el mismo intercambio lento de energía cinética y potencial a α casi constante; varían V, θ y la altura. Queda un 10 % más lento (67 s frente a 61 s) y con ζ casi igual: como el elevador flota, el avión sostiene un poco menos su α.
    - **Segundo modo:** el corto período con el elevador libre; oscilación rápida de α y θ alrededor del CG, con V casi constante. Lo modifican la **flotación** (baja la rigidez efectiva: $C_{m\alpha}$ de −1,283 a −1,164) y el **desbalance de masa** del elevador ($X_e$). Es el modo que puede quedar poco amortiguado o inestable: el **porpoising** (D13).
    - **Tercer modo (súper corto período):** el aleteo del elevador alrededor de su charnela. Su rigidez es $C_{h\delta}$, su inercia $h_2$ y su amortiguamiento $C_{h\dot\delta}$. No depende del CG, es muy rápido y está muy amortiguado. Se corrige con el diseño del elevador (balanceo de masa, charnela, compensación), no con el centrado.

    **Paso 4.** Si además se supone **V = cte** (D10), desaparece el fugoide: queda una cuártica con el segundo y el tercer modo, más una raíz $\lambda = 0$ que se descarta.

    ### D13. Porpoising (delfineo)

    **Definición.** El porpoising es la **oscilación del segundo modo a mandos libres cuando su amortiguamiento se vuelve nulo o negativo**. Es una oscilación de cabeceo y de factor de carga, de período corto (del orden de 1 a 3 s), en la que el avión "delfinea": sube y baja la nariz como un delfín mientras el elevador, suelto, oscila acoplado con el movimiento. El piloto la siente como un bombeo de la columna de mando y una oscilación de la aceleración normal.

    **Ojo: no es el tercer modo.** El tercer modo (el aleteo rápido del elevador alrededor de la charnela) está siempre muy amortiguado y no es el problema. El porpoising es el **segundo modo**, el del avión: el elevador también oscila, pero acoplado al cabeceo del avión, no como un modo propio.

    **Por qué es el modo que importa.** El fugoide es tan lento que el piloto lo corrige sin darse cuenta; el corto período a mandos fijos y el tercer modo están muy amortiguados. El segundo modo, en cambio, tiene un período justo en el rango en que el piloto puede entrar en fase con él, y su amortiguamiento puede volverse muy chico (Perkins, sección 10-6).

    **Qué lo gobierna.** Los coeficientes de charnela del elevador y el avión:

    - $C_{h\alpha}$ (tendencia a flotar) y $C_{h\delta}$ (tendencia restauradora);
    - el desbalance estático del elevador, $\mu_e X_e / c$;
    - la densidad relativa del avión, $\mu$;
    - el amortiguamiento propio del elevador, $C_{h\dot\delta}$.

    **Cuándo aparece.** Se busca la frontera con Routh, igualando a cero el discriminante de la cuártica de mandos libres con V = cte:

    $$
    R = B\,C\,D - A\,D^2 - B^2\,E = 0
    $$

    Graficada en el plano $C_{h\delta}$ – $C_{h\alpha_t}$ (Perkins, Fig. 10-16), la zona inestable aparece con $C_{h\alpha_t}$ positivo (el elevador flota "a favor") y $C_{h\delta}$ cercano a cero (casi sin resorte): un **elevador muy balanceado aerodinámicamente**. Con $\mu$ grande (avión pesado o que vuela alto) la frontera se corre y la inestabilidad aparece aun con $C_{h\delta}$ negativo.

    **El plano Chδ – Chαt calculado para el avión del informe** (mandos libres con V = cte, μ = 243,7). Cada punto es un elevador distinto, con el resto del avión igual:

    <svg viewBox="0 0 640 380" width="100%" style="max-width:640px;font-family:sans-serif" xmlns="http://www.w3.org/2000/svg"><rect x="264.2" y="318.6" width="335.8" height="1.4" fill="#bfc7d1"/><rect x="268.5" y="315.6" width="331.5" height="2.9" fill="#bfc7d1"/><rect x="277.2" y="312.8" width="322.8" height="2.9" fill="#bfc7d1"/><rect x="281.5" y="309.8" width="318.5" height="2.9" fill="#bfc7d1"/><rect x="290.2" y="306.9" width="309.8" height="2.9" fill="#bfc7d1"/><rect x="294.5" y="304.1" width="305.5" height="2.9" fill="#bfc7d1"/><rect x="303.2" y="301.1" width="296.8" height="2.9" fill="#bfc7d1"/><rect x="307.5" y="298.2" width="292.5" height="2.9" fill="#bfc7d1"/><rect x="316.2" y="295.4" width="283.8" height="2.9" fill="#bfc7d1"/><rect x="320.5" y="292.4" width="279.5" height="2.9" fill="#bfc7d1"/><rect x="324.8" y="289.6" width="275.2" height="2.9" fill="#bfc7d1"/><rect x="333.5" y="286.6" width="266.5" height="2.9" fill="#bfc7d1"/><rect x="337.8" y="283.8" width="262.2" height="2.9" fill="#bfc7d1"/><rect x="346.5" y="280.9" width="253.5" height="2.9" fill="#bfc7d1"/><rect x="350.8" y="277.9" width="249.2" height="2.9" fill="#bfc7d1"/><rect x="359.5" y="275.1" width="240.5" height="2.9" fill="#bfc7d1"/><rect x="363.8" y="272.1" width="236.2" height="2.9" fill="#bfc7d1"/><rect x="372.5" y="269.2" width="227.5" height="2.9" fill="#bfc7d1"/><rect x="376.8" y="266.4" width="223.2" height="2.9" fill="#bfc7d1"/><rect x="381.2" y="263.4" width="218.8" height="2.9" fill="#bfc7d1"/><rect x="389.8" y="260.6" width="210.2" height="2.9" fill="#bfc7d1"/><rect x="394.2" y="257.6" width="205.8" height="2.9" fill="#bfc7d1"/><rect x="402.8" y="254.8" width="197.2" height="2.9" fill="#bfc7d1"/><rect x="407.2" y="251.8" width="192.8" height="2.9" fill="#bfc7d1"/><rect x="415.8" y="248.9" width="184.2" height="2.9" fill="#bfc7d1"/><rect x="420.2" y="246.1" width="179.8" height="2.9" fill="#bfc7d1"/><rect x="428.8" y="243.1" width="171.2" height="2.9" fill="#bfc7d1"/><rect x="433.2" y="240.2" width="166.8" height="2.9" fill="#bfc7d1"/><rect x="437.5" y="237.3" width="162.5" height="2.9" fill="#bfc7d1"/><rect x="428.8" y="234.4" width="17.3" height="2.9" fill="#f4cfc3"/><rect x="446.2" y="234.4" width="153.8" height="2.9" fill="#bfc7d1"/><rect x="424.5" y="231.6" width="26.0" height="2.9" fill="#f4cfc3"/><rect x="450.5" y="231.6" width="149.5" height="2.9" fill="#bfc7d1"/><rect x="415.8" y="228.7" width="43.3" height="2.9" fill="#f4cfc3"/><rect x="459.2" y="228.7" width="140.8" height="2.9" fill="#bfc7d1"/><rect x="415.8" y="225.8" width="47.7" height="2.9" fill="#f4cfc3"/><rect x="463.5" y="225.8" width="136.5" height="2.9" fill="#bfc7d1"/><rect x="411.5" y="222.8" width="56.3" height="2.9" fill="#f4cfc3"/><rect x="467.8" y="222.8" width="132.2" height="2.9" fill="#bfc7d1"/><rect x="407.2" y="219.9" width="65.0" height="2.9" fill="#f4cfc3"/><rect x="472.2" y="219.9" width="127.8" height="2.9" fill="#bfc7d1"/><rect x="407.2" y="217.0" width="69.3" height="2.9" fill="#f4cfc3"/><rect x="476.5" y="217.0" width="123.5" height="2.9" fill="#bfc7d1"/><rect x="402.8" y="214.2" width="73.7" height="2.9" fill="#f4cfc3"/><rect x="476.5" y="214.2" width="123.5" height="2.9" fill="#bfc7d1"/><rect x="402.8" y="211.2" width="78.0" height="2.9" fill="#f4cfc3"/><rect x="480.8" y="211.2" width="119.2" height="2.9" fill="#bfc7d1"/><rect x="398.5" y="208.3" width="86.7" height="2.9" fill="#f4cfc3"/><rect x="485.2" y="208.3" width="114.8" height="2.9" fill="#bfc7d1"/><rect x="398.5" y="205.4" width="86.7" height="2.9" fill="#f4cfc3"/><rect x="485.2" y="205.4" width="114.8" height="2.9" fill="#bfc7d1"/><rect x="398.5" y="202.6" width="91.0" height="2.9" fill="#f4cfc3"/><rect x="489.5" y="202.6" width="110.5" height="2.9" fill="#bfc7d1"/><rect x="394.2" y="199.6" width="95.3" height="2.9" fill="#f4cfc3"/><rect x="489.5" y="199.6" width="110.5" height="2.9" fill="#bfc7d1"/><rect x="394.2" y="196.8" width="99.7" height="2.9" fill="#f4cfc3"/><rect x="493.8" y="196.8" width="106.2" height="2.9" fill="#bfc7d1"/><rect x="394.2" y="193.8" width="99.7" height="2.9" fill="#f4cfc3"/><rect x="493.8" y="193.8" width="106.2" height="2.9" fill="#bfc7d1"/><rect x="389.8" y="190.9" width="108.3" height="2.9" fill="#f4cfc3"/><rect x="498.2" y="190.9" width="101.8" height="2.9" fill="#bfc7d1"/><rect x="389.8" y="188.0" width="108.3" height="2.9" fill="#f4cfc3"/><rect x="498.2" y="188.0" width="101.8" height="2.9" fill="#bfc7d1"/><rect x="389.8" y="185.2" width="112.7" height="2.9" fill="#f4cfc3"/><rect x="502.5" y="185.2" width="97.5" height="2.9" fill="#bfc7d1"/><rect x="389.8" y="182.2" width="112.7" height="2.9" fill="#f4cfc3"/><rect x="502.5" y="182.2" width="97.5" height="2.9" fill="#bfc7d1"/><rect x="385.5" y="179.3" width="121.3" height="2.9" fill="#f4cfc3"/><rect x="506.8" y="179.3" width="93.2" height="2.9" fill="#bfc7d1"/><rect x="385.5" y="176.4" width="121.3" height="2.9" fill="#f4cfc3"/><rect x="506.8" y="176.4" width="93.2" height="2.9" fill="#bfc7d1"/><rect x="385.5" y="173.6" width="121.3" height="2.9" fill="#f4cfc3"/><rect x="506.8" y="173.6" width="93.2" height="2.9" fill="#bfc7d1"/><rect x="381.2" y="170.7" width="130.0" height="2.9" fill="#f4cfc3"/><rect x="511.2" y="170.7" width="88.8" height="2.9" fill="#bfc7d1"/><rect x="381.2" y="167.8" width="130.0" height="2.9" fill="#f4cfc3"/><rect x="511.2" y="167.8" width="88.8" height="2.9" fill="#bfc7d1"/><rect x="381.2" y="164.8" width="134.3" height="2.9" fill="#f4cfc3"/><rect x="515.5" y="164.8" width="84.5" height="2.9" fill="#bfc7d1"/><rect x="381.2" y="161.9" width="134.3" height="2.9" fill="#f4cfc3"/><rect x="515.5" y="161.9" width="84.5" height="2.9" fill="#bfc7d1"/><rect x="381.2" y="159.0" width="134.3" height="2.9" fill="#f4cfc3"/><rect x="515.5" y="159.0" width="84.5" height="2.9" fill="#bfc7d1"/><rect x="376.8" y="156.1" width="143.0" height="2.9" fill="#f4cfc3"/><rect x="519.8" y="156.1" width="80.2" height="2.9" fill="#bfc7d1"/><rect x="376.8" y="153.2" width="143.0" height="2.9" fill="#f4cfc3"/><rect x="519.8" y="153.2" width="80.2" height="2.9" fill="#bfc7d1"/><rect x="376.8" y="150.4" width="147.3" height="2.9" fill="#f4cfc3"/><rect x="524.2" y="150.4" width="75.8" height="2.9" fill="#bfc7d1"/><rect x="376.8" y="147.5" width="147.3" height="2.9" fill="#f4cfc3"/><rect x="524.2" y="147.5" width="75.8" height="2.9" fill="#bfc7d1"/><rect x="376.8" y="144.6" width="147.3" height="2.9" fill="#f4cfc3"/><rect x="524.2" y="144.6" width="75.8" height="2.9" fill="#bfc7d1"/><rect x="372.5" y="141.7" width="156.0" height="2.9" fill="#f4cfc3"/><rect x="528.5" y="141.7" width="71.5" height="2.9" fill="#bfc7d1"/><rect x="372.5" y="138.8" width="156.0" height="2.9" fill="#f4cfc3"/><rect x="528.5" y="138.8" width="71.5" height="2.9" fill="#bfc7d1"/><rect x="372.5" y="135.8" width="156.0" height="2.9" fill="#f4cfc3"/><rect x="528.5" y="135.8" width="71.5" height="2.9" fill="#bfc7d1"/><rect x="372.5" y="132.9" width="160.3" height="2.9" fill="#f4cfc3"/><rect x="532.8" y="132.9" width="67.2" height="2.9" fill="#bfc7d1"/><rect x="372.5" y="130.0" width="160.3" height="2.9" fill="#f4cfc3"/><rect x="532.8" y="130.0" width="67.2" height="2.9" fill="#bfc7d1"/><rect x="368.2" y="127.1" width="164.7" height="2.9" fill="#f4cfc3"/><rect x="532.8" y="127.1" width="67.2" height="2.9" fill="#bfc7d1"/><rect x="368.2" y="124.2" width="164.7" height="2.9" fill="#f4cfc3"/><rect x="532.8" y="124.2" width="67.2" height="2.9" fill="#bfc7d1"/><rect x="368.2" y="121.3" width="169.0" height="2.9" fill="#f4cfc3"/><rect x="537.2" y="121.3" width="62.8" height="2.9" fill="#bfc7d1"/><rect x="368.2" y="118.4" width="169.0" height="2.9" fill="#f4cfc3"/><rect x="537.2" y="118.4" width="62.8" height="2.9" fill="#bfc7d1"/><rect x="368.2" y="115.5" width="169.0" height="2.9" fill="#f4cfc3"/><rect x="537.2" y="115.5" width="62.8" height="2.9" fill="#bfc7d1"/><rect x="363.8" y="112.7" width="177.7" height="2.9" fill="#f4cfc3"/><rect x="541.5" y="112.7" width="58.5" height="2.9" fill="#bfc7d1"/><rect x="363.8" y="109.8" width="177.7" height="2.9" fill="#f4cfc3"/><rect x="541.5" y="109.8" width="58.5" height="2.9" fill="#bfc7d1"/><rect x="363.8" y="106.8" width="177.7" height="2.9" fill="#f4cfc3"/><rect x="541.5" y="106.8" width="58.5" height="2.9" fill="#bfc7d1"/><rect x="363.8" y="103.9" width="182.0" height="2.9" fill="#f4cfc3"/><rect x="545.8" y="103.9" width="54.2" height="2.9" fill="#bfc7d1"/><rect x="363.8" y="101.1" width="182.0" height="2.9" fill="#f4cfc3"/><rect x="545.8" y="101.1" width="54.2" height="2.9" fill="#bfc7d1"/><rect x="363.8" y="98.2" width="182.0" height="2.9" fill="#f4cfc3"/><rect x="545.8" y="98.2" width="54.2" height="2.9" fill="#bfc7d1"/><rect x="359.5" y="95.2" width="186.3" height="2.9" fill="#f4cfc3"/><rect x="545.8" y="95.2" width="54.2" height="2.9" fill="#bfc7d1"/><rect x="359.5" y="92.3" width="190.7" height="2.9" fill="#f4cfc3"/><rect x="550.2" y="92.3" width="49.8" height="2.9" fill="#bfc7d1"/><rect x="359.5" y="89.4" width="190.7" height="2.9" fill="#f4cfc3"/><rect x="550.2" y="89.4" width="49.8" height="2.9" fill="#bfc7d1"/><rect x="359.5" y="86.5" width="190.7" height="2.9" fill="#f4cfc3"/><rect x="550.2" y="86.5" width="49.8" height="2.9" fill="#bfc7d1"/><rect x="359.5" y="83.6" width="195.0" height="2.9" fill="#f4cfc3"/><rect x="554.5" y="83.6" width="45.5" height="2.9" fill="#bfc7d1"/><rect x="359.5" y="80.7" width="195.0" height="2.9" fill="#f4cfc3"/><rect x="554.5" y="80.7" width="45.5" height="2.9" fill="#bfc7d1"/><rect x="359.5" y="77.8" width="195.0" height="2.9" fill="#f4cfc3"/><rect x="554.5" y="77.8" width="45.5" height="2.9" fill="#bfc7d1"/><rect x="355.2" y="75.0" width="199.3" height="2.9" fill="#f4cfc3"/><rect x="554.5" y="75.0" width="45.5" height="2.9" fill="#bfc7d1"/><rect x="355.2" y="72.1" width="203.7" height="2.9" fill="#f4cfc3"/><rect x="558.8" y="72.1" width="41.2" height="2.9" fill="#bfc7d1"/><rect x="355.2" y="69.2" width="203.7" height="2.9" fill="#f4cfc3"/><rect x="558.8" y="69.2" width="41.2" height="2.9" fill="#bfc7d1"/><rect x="355.2" y="66.2" width="203.7" height="2.9" fill="#f4cfc3"/><rect x="558.8" y="66.2" width="41.2" height="2.9" fill="#bfc7d1"/><rect x="355.2" y="63.4" width="203.7" height="2.9" fill="#f4cfc3"/><rect x="558.8" y="63.4" width="41.2" height="2.9" fill="#bfc7d1"/><rect x="355.2" y="60.4" width="208.0" height="2.9" fill="#f4cfc3"/><rect x="563.2" y="60.4" width="36.8" height="2.9" fill="#bfc7d1"/><rect x="355.2" y="57.6" width="208.0" height="2.9" fill="#f4cfc3"/><rect x="563.2" y="57.6" width="36.8" height="2.9" fill="#bfc7d1"/><rect x="350.8" y="54.6" width="212.3" height="2.9" fill="#f4cfc3"/><rect x="563.2" y="54.6" width="36.8" height="2.9" fill="#bfc7d1"/><rect x="350.8" y="51.8" width="212.3" height="2.9" fill="#f4cfc3"/><rect x="563.2" y="51.8" width="36.8" height="2.9" fill="#bfc7d1"/><rect x="350.8" y="48.8" width="216.7" height="2.9" fill="#f4cfc3"/><rect x="567.5" y="48.8" width="32.5" height="2.9" fill="#bfc7d1"/><rect x="350.8" y="45.9" width="216.7" height="2.9" fill="#f4cfc3"/><rect x="567.5" y="45.9" width="32.5" height="2.9" fill="#bfc7d1"/><rect x="350.8" y="43.0" width="216.7" height="2.9" fill="#f4cfc3"/><rect x="567.5" y="43.0" width="32.5" height="2.9" fill="#bfc7d1"/><rect x="350.8" y="40.2" width="216.7" height="2.9" fill="#f4cfc3"/><rect x="567.5" y="40.2" width="32.5" height="2.9" fill="#bfc7d1"/><rect x="350.8" y="37.2" width="221.0" height="2.9" fill="#f4cfc3"/><rect x="571.8" y="37.2" width="28.2" height="2.9" fill="#bfc7d1"/><rect x="346.5" y="34.4" width="225.3" height="2.9" fill="#f4cfc3"/><rect x="571.8" y="34.4" width="28.2" height="2.9" fill="#bfc7d1"/><rect x="346.5" y="31.4" width="225.3" height="2.9" fill="#f4cfc3"/><rect x="571.8" y="31.4" width="28.2" height="2.9" fill="#bfc7d1"/><rect x="346.5" y="30.0" width="225.3" height="1.4" fill="#f4cfc3"/><rect x="571.8" y="30.0" width="28.2" height="1.4" fill="#bfc7d1"/><polyline points="263.1,320.0 267.4,318.6 269.6,317.1 273.9,315.6 276.1,314.2 280.4,312.8 282.6,311.3 286.9,309.8 289.1,308.4 291.2,306.9 295.6,305.5 297.8,304.1 302.1,302.6 304.2,301.1 308.6,299.7 310.8,298.2 315.1,296.8 317.3,295.4 319.4,293.9 323.8,292.4 325.9,291.0 330.2,289.6 332.4,288.1 336.8,286.6 338.9,285.2 343.2,283.8 345.4,282.3 347.6,280.9 351.9,279.4 354.1,277.9 358.4,276.5 360.6,275.1 364.9,273.6 367.1,272.1 371.4,270.7 373.6,269.2 375.8,267.8 380.1,266.4 382.2,264.9 386.6,263.4 388.8,262.0 393.1,260.6 395.3,259.1 399.6,257.6 401.8,256.2 403.9,254.8 408.3,253.3 410.4,251.8 414.8,250.4 416.9,248.9 421.3,247.5 423.4,246.1 427.8,244.6 429.9,243.1 432.1,241.7 436.4,240.2 438.6,238.8 442.9,237.3 429.9,235.9 425.6,234.4 423.4,233.0 419.1,231.6 416.9,230.1 416.9,228.7 414.8,227.2 412.6,225.8 410.4,224.3 410.4,222.8 408.3,221.4 408.3,219.9 406.1,218.5 406.1,217.1 403.9,215.6 403.9,214.2 401.8,212.7 401.8,211.2 399.6,209.8 399.6,208.3 399.6,206.9 397.4,205.4 397.4,204.0 397.4,202.6 395.3,201.1 395.3,199.6 395.3,198.2 393.1,196.8 393.1,195.3 393.1,193.8 390.9,192.4 390.9,190.9 390.9,189.5 388.8,188.0 388.8,186.6 388.8,185.2 388.8,183.7 386.6,182.2 386.6,180.8 386.6,179.3 384.4,177.9 384.4,176.4 384.4,175.0 384.4,173.6 382.2,172.1 382.2,170.7 382.2,169.2 382.2,167.8 382.2,166.3 380.1,164.8 380.1,163.4 380.1,161.9 380.1,160.5 377.9,159.0 377.9,157.6 377.9,156.1 377.9,154.7 377.9,153.2 375.8,151.8 375.8,150.4 375.8,148.9 375.8,147.5 375.8,146.0 373.6,144.6 373.6,143.1 373.6,141.7 373.6,140.2 373.6,138.8 371.4,137.3 371.4,135.8 371.4,134.4 371.4,132.9 371.4,131.5 369.2,130.0 369.2,128.6 369.2,127.1 369.2,125.7 369.2,124.2 369.2,122.8 367.1,121.3 367.1,119.9 367.1,118.4 367.1,117.0 367.1,115.6 364.9,114.1 364.9,112.7 364.9,111.2 364.9,109.8 364.9,108.3 364.9,106.8 362.8,105.4 362.8,103.9 362.8,102.5 362.8,101.1 362.8,99.6 362.8,98.2 360.6,96.7 360.6,95.2 360.6,93.8 360.6,92.3 360.6,90.9 360.6,89.4 360.6,88.0 358.4,86.5 358.4,85.1 358.4,83.6 358.4,82.2 358.4,80.7 358.4,79.3 356.2,77.9 356.2,76.4 356.2,75.0 356.2,73.5 356.2,72.1 356.2,70.6 356.2,69.2 354.1,67.7 354.1,66.2 354.1,64.8 354.1,63.4 354.1,61.9 354.1,60.4 354.1,59.0 351.9,57.6 351.9,56.1 351.9,54.6 351.9,53.2 351.9,51.8 351.9,50.3 351.9,48.8 349.8,47.4 349.8,45.9 349.8,44.5 349.8,43.0 349.8,41.6 349.8,40.2 349.8,38.7 349.8,37.2 347.6,35.8 347.6,34.4 347.6,32.9 347.6,31.4 347.6,30.0" fill="none" stroke="#b03a2e" stroke-width="2.2"/><rect x="80" y="30" width="520" height="290" fill="none" stroke="#9aa3ad"/><line x1="123.3" y1="320" x2="123.3" y2="325" stroke="#666"/><text x="123.3" y="338" font-size="11.5" text-anchor="middle" fill="#444">-0,4</text><line x1="210.0" y1="320" x2="210.0" y2="325" stroke="#666"/><text x="210.0" y="338" font-size="11.5" text-anchor="middle" fill="#444">-0,3</text><line x1="296.7" y1="320" x2="296.7" y2="325" stroke="#666"/><text x="296.7" y="338" font-size="11.5" text-anchor="middle" fill="#444">-0,2</text><line x1="383.3" y1="320" x2="383.3" y2="325" stroke="#666"/><text x="383.3" y="338" font-size="11.5" text-anchor="middle" fill="#444">-0,1</text><line x1="470.0" y1="320" x2="470.0" y2="325" stroke="#666"/><text x="470.0" y="338" font-size="11.5" text-anchor="middle" fill="#444">0</text><line x1="556.7" y1="320" x2="556.7" y2="325" stroke="#666"/><text x="556.7" y="338" font-size="11.5" text-anchor="middle" fill="#444">+0,1</text><line x1="75" y1="320.0" x2="80" y2="320.0" stroke="#666"/><text x="71" y="324.0" font-size="11.5" text-anchor="end" fill="#444">-0,2</text><line x1="75" y1="262.0" x2="80" y2="262.0" stroke="#666"/><text x="71" y="266.0" font-size="11.5" text-anchor="end" fill="#444">-0,1</text><line x1="75" y1="204.0" x2="80" y2="204.0" stroke="#666"/><text x="71" y="208.0" font-size="11.5" text-anchor="end" fill="#444">0</text><line x1="75" y1="146.0" x2="80" y2="146.0" stroke="#666"/><text x="71" y="150.0" font-size="11.5" text-anchor="end" fill="#444">+0,1</text><line x1="75" y1="88.0" x2="80" y2="88.0" stroke="#666"/><text x="71" y="92.0" font-size="11.5" text-anchor="end" fill="#444">+0,2</text><line x1="75" y1="30.0" x2="80" y2="30.0" stroke="#666"/><text x="71" y="34.0" font-size="11.5" text-anchor="end" fill="#444">+0,3</text><line x1="470.0" y1="30" x2="470.0" y2="320" stroke="#777" stroke-dasharray="4.3"/><line x1="80" y1="204.0" x2="600" y2="204.0" stroke="#777" stroke-dasharray="4.3"/><text x="340.0" y="358" font-size="12.5" text-anchor="middle" fill="#222">Chδ, tendencia restauradora [1/rad]</text><text x="22" y="175.0" font-size="12.5" text-anchor="middle" fill="#222" transform="rotate(-90,22,175.0)">Chαt, tendencia a flotar [1/rad]</text><line x1="238.9" y1="213.7" x2="366.0" y2="213.7" stroke="#3d4652" stroke-width="2"/><path d="M374.0,213.7 L366.0,208.7 L366.0,218.7 Z" fill="#3d4652"/><text x="298.0" y="204.7" font-size="11.5" text-anchor="middle" fill="#3d4652">más balance aerodinámico</text><circle cx="229.9" cy="213.7" r="6" fill="#246bce" stroke="#fff" stroke-width="1.5"/><text x="229.9" y="235.7" font-size="11.5" text-anchor="middle" fill="#246bce" font-weight="bold">avión del informe</text><text x="229.9" y="249.7" font-size="11" text-anchor="middle" fill="#246bce">(−0,277; −0,017)</text><text x="123.3" y="53.2" font-size="13" fill="#147a68" font-weight="bold">ESTABLE</text><text x="413.7" y="64.8" font-size="12.5" fill="#8f2f22" font-weight="bold" text-anchor="middle">PORPOISING</text><text x="413.7" y="79.8" font-size="11" fill="#8f2f22" text-anchor="middle">el segundo modo</text><text x="413.7" y="92.8" font-size="11" fill="#8f2f22" text-anchor="middle">oscila y crece (T ≈ 2 s)</text><text x="535.0" y="273.6" font-size="12" fill="#3d4652" font-weight="bold" text-anchor="middle">DIVERGENCIA</text><text x="535.0" y="287.6" font-size="11" fill="#3d4652" text-anchor="middle">elevador</text><text x="535.0" y="300.6" font-size="11" fill="#3d4652" text-anchor="middle">sobrebalanceado</text><text x="596" y="44" font-size="11" text-anchor="end" fill="#b03a2e">línea roja: frontera de estabilidad</text></svg>

    Qué se lee en el gráfico:

    - **Izquierda (blanco): estable.** Con $C_{h\delta}$ bien negativo el elevador tiene "resorte" y el segundo modo está amortiguado. El avión del informe está acá, lejos de la frontera.
    - **Rojo claro: porpoising.** Si se balancea demasiado el elevador ($C_{h\delta} \to 0$), el segundo modo queda con $\sigma > 0$: oscila y crece, con un período de unos 2 s (el valor que menciona Perkins).
    - **Gris: divergencia.** Con $C_{h\delta}$ casi nulo o positivo el elevador está sobrebalanceado: aparece una raíz real positiva y diverge sin oscilar.
    - **La línea roja** es la frontera de estabilidad. Contra la zona de porpoising es $R = 0$ (un par complejo cruza el eje imaginario); contra la de divergencia es $E = 0$ (una raíz real pasa por cero). Se inclina hacia la izquierda al subir $C_{h\alpha_t}$: con el elevador que flota "a favor" hace falta más resorte para no entrar en porpoising.

    **Para dibujarlo a mano en el escrito:** ejes $C_{h\delta}$ (horizontal) y $C_{h\alpha_t}$ (vertical), los dos cruzando en cero; una curva que baja de arriba a la derecha hacia abajo y algo a la izquierda; "estable" a la izquierda e "inestable (porpoising)" a la derecha; y una flecha "más balance aerodinámico" que apunta hacia la zona inestable. Si se quiere mostrar el efecto de μ, se dibujan varias curvas: con μ más grande la curva se corre hacia la izquierda.

    **Qué lo empeora y qué lo corrige.**

    | Lo empeora | Lo corrige |
    |---|---|
    | Balancear mucho el elevador para bajar las fuerzas en el bastón ($C_{h\delta} \to 0$, $C_{h\alpha} > 0$) | Mantener $C_{h\delta}$ suficientemente negativo (no sobrebalancear) |
    | Desbalance de masa con el borde de fuga que tiende a caer ($X_e > 0$) | Balancear en masa el elevador (contrapeso delante de la charnela, $X_e \le 0$) |
    | Avión pesado, alta cota (μ grande) | Más amortiguamiento del elevador ($C_{h\dot\delta}$) |
    | Fricción en el sistema de mando (sostiene la oscilación) | Bajar la fricción del mando |

    **Relación con la estática.** Con el CG atrasado cerca de $N_0'$ la rigidez a mandos libres es chica y el segundo modo pierde amortiguamiento; por eso en la cátedra también se lo describe como una degeneración entre el corto período y el fugoide que aparece al atrasar el CG hacia el punto neutro, con un par complejo de parte real nula o positiva y período intermedio.

    **En el avión del informe** no hay porpoising: el segundo modo es $-3{,}13 \pm 9{,}05\,i$ ($\zeta = 0{,}33$), con $C_{h\delta} = -0{,}277$ y $C_{h\alpha_t} = -0{,}017$ 1/rad, lejos de la zona inestable.

    **Respuesta modelo para el escrito ("Explique el porpoising"):**

    > El porpoising es una oscilación de cabeceo de período corto que aparece a mandos libres cuando el segundo modo (el equivalente al corto período con el elevador suelto) queda con amortiguamiento nulo o negativo. El avión sube y baja la nariz acoplado con la oscilación del elevador, y el piloto lo percibe como un bombeo del mando y una oscilación del factor de carga. Lo gobiernan los coeficientes de charnela $C_{h\alpha}$ y $C_{h\delta}$, el desbalance de masa del elevador y la densidad relativa del avión μ. Aparece con elevadores muy balanceados aerodinámicamente ($C_{h\delta}$ cercano a cero y $C_{h\alpha}$ positivo), y se agrava con desbalance de masa, μ grande y fricción en el mando. La frontera se obtiene con el discriminante de Routh igual a cero en el plano $C_{h\delta}$ – $C_{h\alpha}$. Se evita no sobrebalanceando el elevador, balanceándolo en masa y aumentando su amortiguamiento. Es el único modo que preocupa en el diseño, porque su período cae en el rango en que el piloto puede entrar en fase con él.
            """),
            "Procedimientos: cómo se obtiene cada cosa": mo.md(r"""
    **Cómo se obtienen las derivativas**

    1. Equilibrio previo en crucero (z, V, ρ, W): $C_L$ de equilibrio y $C_D$ de la polar de Eiffel.
    2. Se calculan μ, τ y h. El radio de giro sale por masas puntuales respecto del CG:

    $$
    k_{yy}^2 = \frac{\sum m_i\left(x_i^2 + z_i^2\right)}{\sum m_i}
    $$

    3. $C_{m\alpha}$ con $N_0$ (Fase 2); $C_{m\dot\alpha}$ y $C_{m\dot\theta}$ con la cola ($V_H$, $l_t$, $\eta_t$, $d\varepsilon/d\alpha$).
    4. Mandos libres: $C_{m\delta}$ (Fase 3); $C_{m\dot\delta}$ y $C_{h\dot\delta}$ con las curvas A, B, C, D del NACA TR 709; $C_{h\alpha} = C_{h\alpha_t}(1 - d\varepsilon/d\alpha)$; $C_{h\delta}$; $C_{h\dot\theta} = C_{h\alpha_t}\,l_t/(\mu c)$; $h_1$, $h_2$, $l_1$ con $m_e$, $X_e$, $k_e$.

    **Cómo se obtienen las raíces y los modos**

    1. Se arma la matriz (3×3 a mandos fijos, 4×4 a mandos libres).
    2. Determinante igual a cero: cuártica (o séxtica).
    3. Se calculan las raíces.
    4. Se identifican los modos por $|\xi|$: fugoide cerca del origen, corto lejos, tercero muy lejos.
    5. Se calculan T, $t_{1/2}$ y ζ con τ, y se comparan con los límites de la cátedra.

    **Cómo se obtienen las respuestas temporales**

    1. Condiciones iniciales de la ráfaga, con $\theta_0 = 0$ y $u_0 = 0$:

    $$
    \Delta\alpha_0 = \arctan\frac{w_g}{V} = \arctan\frac{20}{128} = 8{,}88^\circ
    $$

    2. Se superponen los términos $e^{\lambda t/\tau}$ de cada raíz.
    3. α se grafica con el corto período, V con el fugoide y θ con los dos.

    **Cómo se obtiene la nueva limitación del Xcg**

    1. Se barre el Xcg con todo lo demás fijo (cambia sobre todo $C_{m\alpha}$, y algo $l_t$).
    2. Se grafican σ y T de cada modo en función del Xcg (curva de raíces).
    3. Se busca dónde un modo sale de los límites dentro del rango de CG: el corto período pasa $T = 5$ s en **55,8 %**, que es el nuevo límite trasero.
    4. Se verifica que la divergencia cae en $N_0$ (71,5 %) y en $N_0'$ (68,8 %).
            """),
            "Números del informe": mo.md(r"""
    | | |
    |---|---|
    | Crucero | 7620 m, V = 128 m/s, ρ = 0,5488 kg/m³, M = 0,413 |
    | Equilibrio | CL = 0,674, CD = 0,0453 |
    | Escalas | μ = 243,7, τ = 4,40 s, h = 0,0203, kyy = 3,64 m |
    | Puntos neutros | N0 = 71,4 %, N0' = 69,05 %; Xcg = 40,5 % |
    | Mandos fijos | corto −2,91 ± 7,86i (T = 3,5 s, ζ = 0,35); fugoide −0,018 ± 0,45i (T = 61 s, ζ = 0,041) |
    | Mandos libres | segundo modo 3,05 s; tercer modo 0,51 s; fugoide 67 s |
    | Límites de la cátedra | fugoide σ ≤ −0,01; cortos σ ≤ −0,5, con 1,5 < T < 5 s o T < 0,3 s (σ en t/τ) |
    | Resultado | límite trasero de 62,1 % a **55,8 %** (T del corto período > 5 s) |
            """),
        }),
    ], gap=0.6)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.vstack([
        mo.md(r"""
    ---
    ## 5. Cómo se relaciona todo

    La Fase 6 no calcula nada "nuevo" sobre el avión: **arma la dinámica con piezas que salieron de las fases anteriores**.
    Esta sección muestra de dónde viene cada pieza, qué papel mecánico cumple y qué modo mueve.
    Todo usa el avión que armaste en la **sección 2**: si ahí cambiás algo, acá se actualiza.
    (Para ver las Fases 2 a 6 completas encadenadas, está `Herramienta_MDV_Fases2a6.py` en la carpeta `Fases`.)

        """),
        mo.accordion({"5.1 De dónde sale cada dato de la Fase 6 (diagrama y tabla)": mo.vstack([mo.mermaid(r"""
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#f4f6f8", "primaryBorderColor": "#8a96a3", "primaryTextColor": "#222222", "lineColor": "#7d8791", "fontFamily": "inherit", "fontSize": "13px", "edgeLabelBackground": "#ffffff"}, "flowchart": {"curve": "basis"}}}%%
flowchart LR
  F1["<b>Fase 1</b><br/>m, kyy, V, ρ, polar"] --> D1["μ, τ, h, CL, CD"]
  F2["<b>Fase 2</b><br/>N0, aw, at, St, lt, dε/dα, ηt"] --> D2["Cmα = −(N0 − x) aw<br/>Cmθ̇, Cmα̇ (V_H, lt)<br/>Cmδ (τ)"]
  F3["<b>Fase 3</b><br/>cb/cf → Chα, Chδ<br/>Se, ce, τ"] --> D3["Chα(1 − dε/dα), Chδ<br/>Chθ̇ (lt)"]
  F6["<b>Fase 6</b><br/>me, Xe, Ie del elevador"] --> D4["h1, h2, l1<br/>(acople inercial)"]
  D1 --> M["Ecuaciones X, Z, M<br/>(+ charnela)"]
  D2 --> M
  D3 --> M
  D4 --> M
  M --> R["Raíces → modos<br/>fugoide · corto período<br/>segundo · tercer modo"]
  classDef fase fill:#f4f6f8,stroke:#8a96a3,stroke-width:1.2px
  classDef der fill:#ffffff,stroke:#b4bcc5,stroke-width:1px
  classDef fin fill:#3d4652,stroke:#262a31,color:#ffffff
  class F1,F2,F3,F6 fase
  class D1,D2,D3,D4,M der
  class R fin
        """),
        mo.md(r"""
    | Dato de la Fase 6 | Valor | Sale de | Qué es físicamente | Qué modo mueve |
    |---|---|---|---|---|
    | $C_{m\alpha} = -(N_0 - x_{cg})\,a_w$ | −1,283 | **Fase 2** ($N_0$ = 71,42 %) | **Rigidez** en cabeceo (resorte) | Frecuencia del corto período |
    | $C_{m\dot\theta}$ | −0,0701 | Volumen de cola $V_H$, brazo $l_t$ (Fase 2) | **Amortiguador** por rotación (la cola "barre" aire) | Amortiguamiento del corto período |
    | $C_{m\dot\alpha}$ | −0,0059 | $\partial\varepsilon/\partial\alpha$ (Fase 2) | Amortiguador por **retardo del downwash** ($l_t/V$) | Amortiguamiento del corto período |
    | $h = 2(k_{yy}/c)^2/\mu$ | 0,0203 | Pesos (Fase 1) | **Inercia** en cabeceo | Período del corto período |
    | $C_{m\delta} = -a_tV_H\eta_t\tau$ | −2,18 /rad (en 40,5 %) | **Fase 2** ($S_e/S_t$ → τ) | Potencia del elevador | Acople M ↔ charnela (libres) |
    | $C_{h\alpha}(1-\partial\varepsilon/\partial\alpha)$ | −0,0151 /rad | **Fase 3** ($c_b/c_f$) | Cuánto "empuja" el flujo al elevador al cambiar α | Segundo modo, divergencia libre en $N_0'$ |
    | $C_{h\delta}$ | −0,277 /rad | **Fase 3** ($c_b/c_f$) | **Resorte** aerodinámico del elevador | Frecuencia del tercer modo |
    | $C_{h\dot\delta}$ | (A, B, C, D) | Cartas de amortiguamiento | **Amortiguador** del elevador | Amortiguamiento del tercer modo |
    | $h_2 \propto I_e$ | 7,6·10⁻⁵ | Inercia del elevador | **Inercia** del elevador | Período del tercer modo |
    | $h_1, l_1 \propto m_e X_e$ | | **Balance de masa** | Acople **inercial** α̈, θ̈ → δ | Segundo y tercer modo (no la estática) |
    | $C_L$, $C_D$ | 0,674 / 0,045 | Polar y peso | "Resorte" gravitatorio y amortiguador por resistencia | Fugoide (Lanchester) |
        """)])}),
    ], gap=0.6)
    return


@app.cell(hide_code=True)
def _(mo):
    _ops = {"Xcg (+2 % CAM)": "xcg", "V: velocidad": "V", "kyy: radio de giro": "kyy", "CD0": "CD0", "St: superficie de cola": "St",
            "Lt0: brazo de cola": "Lt0", "aw: pendiente del ala": "aw", "at: pendiente de la cola": "at", "dε/dα: downwash": "deda",
            "N0: punto neutro (Fase 2)": "N0", "τ del elevador": "taue", "Chα (Fase 3)": "Chat", "Chδ (Fase 3)": "Chd",
            "Xe: balance de masa": "Xe", "Ie: inercia del elevador": "muke2", "me: masa del elevador": "me", "m: masa del avión": "m",
            "factor sobre Cmθ̇": "kq", "factor sobre Cmα̇": "ka"}
    mapa6_ui = mo.ui.dropdown(options=_ops, value="Xcg (+2 % CAM)", label="**Elegí un dato** (se sube un 10 % en módulo):")
    return (mapa6_ui,)


@app.cell(hide_code=True)
def _(P, caracteristicas, derivativas, mapa6_ui, matriz_d, mo, modos, np):
    _DAT = {"xcg": "Xcg", "V": "V", "kyy": "kyy", "CD0": "CD0", "St": "S_t", "Lt0": "Lt0 (brazo)", "aw": "a_w", "at": "a_t",
            "deda": "dε/dα", "N0": "N0 (Fase 2)", "taue": "τ elevador", "Chat": "Chα (Fase 3)", "Chd": "Chδ (Fase 3)",
            "Xe": "Xe balance de masa", "muke2": "Ie elevador", "me": "me", "m": "masa m", "kq": "factor Cmθ̇", "ka": "factor Cmα̇"}
    _INT = {"mu": "μ masa relativa", "tau": "τ = m/(ρSV) [s]", "CL": "CL", "CD": "CD", "CDa": "CDα", "CLa": "CLα",
            "h": "h INERCIA", "lt": "brazo lt", "VH": "V_H", "Cma": "Cmα RIGIDEZ", "Cmad": "Cmα̇ amortig.",
            "Cmqd": "Cmθ̇ amortig.", "Cmde": "Cmδ potencia", "Cmdd": "Cmδ̇", "Cha": "Chα(1−dε/dα)", "Chqd": "Chθ̇",
            "Chdd": "Chδ̇ amortig. elev.", "mue": "μe del elevador", "h1": "h1 acople inercial", "h2": "h2 inercia elev.",
            "l1": "l1 acople inercial"}
    import html as _html
    _DESC = {
        "xcg": "Xcg: posición del CG en % de la CAM. Mueve la rigidez Cmα (distancia a N0) y el brazo de cola l_t.",
        "V": "V: velocidad de vuelo [m/s]. Fija τ = m/(ρSV) y el CL de equilibrio. El período del fugoide es ∝ V (Lanchester).",
        "kyy": "k_yy: radio de giro en cabeceo [m], la inercia del avión. Entra solo en h.",
        "CD0": "CD0: resistencia parásita. Amortigua el fugoide (ζ ≈ CD/(√2·CL)).",
        "St": "S_t: superficie del estabilizador [m²]. Entra en el volumen de cola V_H. (N0 es dato fijo acá: no se recalcula.)",
        "Lt0": "Lt0: distancia de referencia del CA de la cola [m]; con el CG da el brazo l_t.",
        "aw": "a_w: pendiente de sustentación del ala [1/rad]. Entra en Cmα, en CLα y en CDα.",
        "at": "a_t: pendiente de sustentación de la cola [1/rad]. Escala todos los términos de cola (amortiguamientos, Cmδ).",
        "deda": "dε/dα: gradiente de downwash. Entra en Cmα̇ (retardo del downwash) y en Chα(1 − dε/dα).",
        "N0": "N0: punto neutro con mandos fijos de la Fase 2 [% CAM]. Fija la rigidez Cmα = −(N0 − x)·a_w.",
        "taue": "τ del elevador = ∂α_t/∂δ_e (de Se/St). Entra en la potencia del elevador Cmδ.",
        "Chat": "Chα de la Fase 3 [1/rad]: momento de charnela por α de la cola. Acopla el elevador con el avión.",
        "Chd": "Chδ de la Fase 3 [1/rad]: el 'resorte' aerodinámico del elevador. Fija la frecuencia del tercer modo.",
        "Xe": "X_e: CG del elevador detrás de la charnela (balance de masa). Da los acoples inerciales h1 y l1.",
        "muke2": "I_e: inercia del elevador alrededor de la charnela [kg·m²]. Da h2, la 'masa' del tercer modo.",
        "me": "m_e: masa del elevador [kg]. Entra en μe y, con X_e, en los acoples inerciales.",
        "m": "m: masa del avión [kg]. Fija μ, τ y el CL de equilibrio.",
        "kq": "Factor sobre Cmθ̇ (1 = modelo del informe). Sirve para ver qué pasa con más o menos amortiguamiento por rotación.",
        "ka": "Factor sobre Cmα̇ (1 = modelo del informe). Ídem para el amortiguamiento por retardo del downwash.",
        "mu": "μ = m/(ρ·S·c): masa relativa del avión. Divide a casi todas las derivativas de amortiguamiento e inercia.",
        "tau": "τ = m/(ρ·S·V) [s]: tiempo de referencia. Las raíces están en t/τ; los períodos en segundos se multiplican por τ.",
        "CL": "CL = 2W/(ρV²S): coeficiente de sustentación de equilibrio. Es el 'resorte' gravitatorio del fugoide.",
        "CD": "CD = CD0 + K·CL²: resistencia de equilibrio. Amortigua el fugoide.",
        "CDa": "CDα = 2K·CL·a_w: variación de la resistencia con α (ecuación X).",
        "CLa": "CLα = a_w: variación de la sustentación con α (ecuación Z). También amortigua el corto período.",
        "h": "h = (2/μ)·(k_yy/c)²: inercia adimensional en cabeceo. Con Cmα fija el período del corto período.",
        "lt": "l_t = Lt0 − x·c: brazo de cola, del CG al CA de la cola [m]. Se acorta al atrasar el CG.",
        "VH": "V_H = (S_t·l_t)/(S·c): volumen de cola, adimensional. Superficie por brazo: cuánto 'pesa' la cola en momentos.",
        "Cma": "Cmα = −(N0 − x)·a_w: rigidez en cabeceo, el 'resorte' del avión. Fija la frecuencia del corto período; se anula en N0.",
        "Cmad": "Cmα̇ = −a_t·V_H·η·(l_t/c)·(dε/dα)/μ: amortiguamiento por el retardo del downwash.",
        "Cmqd": "Cmθ̇ = −1,1·a_t·V_H·η·(l_t/c)/μ: amortiguamiento por rotación (la cola barre aire). El que más amortigua el corto período.",
        "Cmde": "Cmδ = −a_t·V_H·η·τ: potencia del elevador. Con mandos libres acopla el movimiento del elevador con el cabeceo.",
        "Cmdd": "Cmδ̇: momento de cabeceo por velocidad de giro del elevador.",
        "Cha": "Chα·(1 − dε/dα): cuánto empuja el flujo al elevador cuando cambia α. Mueve el segundo modo y la divergencia libre (N0').",
        "Chqd": "Chθ̇ = Chα·l_t/(μ·c): momento de charnela por velocidad de cabeceo.",
        "Chdd": "Chδ̇: amortiguamiento aerodinámico del elevador (cartas A, B, C, D). Amortigua el tercer modo.",
        "mue": "μe = m_e/(ρ·S_e·c_e): masa relativa del elevador.",
        "h1": "h1 = 2·μe·X_e/(μ·c): acople inercial α̈ → δ (balance de masa). Cero si el elevador está balanceado (X_e = 0).",
        "h2": "h2 = 2·I_e/(μ²·c²): inercia del elevador adimensional, la 'masa' del tercer modo.",
        "l1": "l1 = 2·μe·X_e·l_t/(μ²·c²): acople inercial θ̈ → δ (balance de masa).",
        "Fug": "Fugoide (mandos fijos): oscilación lenta de velocidad y altura. T y ζ salen sobre todo de V, CL y CD.",
        "CP": "Corto período (mandos fijos): oscilación rápida de α y θ. Rigidez Cmα, amortiguamientos Cmθ̇ y Cmα̇, inercia h.",
        "Seg": "Segundo modo (mandos libres): el corto período con el elevador suelto; el elevador flotando le quita rigidez.",
        "Ter": "Tercer modo (mandos libres): oscilación rápida del elevador sobre su charnela. Resorte Chδ, masa h2, amortiguador Chδ̇.",
    }
    _RES = {"Fug": "Fugoide (fijos)", "CP": "Corto período (fijos)", "Seg": "Segundo modo (libres)", "Ter": "Tercer modo (libres)"}
    # aristas que salen de las fórmulas de `derivativas`
    _ed = [("m", "mu"), ("m", "tau"), ("m", "CL"), ("V", "tau"), ("V", "CL"), ("CD0", "CD"), ("CL", "CD"), ("CL", "CDa"),
           ("aw", "CDa"), ("aw", "CLa"), ("kyy", "h"), ("mu", "h"), ("xcg", "lt"), ("Lt0", "lt"), ("St", "VH"), ("lt", "VH"),
           ("xcg", "Cma"), ("N0", "Cma"), ("aw", "Cma"),
           ("at", "Cmad"), ("VH", "Cmad"), ("mu", "Cmad"), ("lt", "Cmad"), ("deda", "Cmad"), ("ka", "Cmad"),
           ("at", "Cmqd"), ("VH", "Cmqd"), ("lt", "Cmqd"), ("mu", "Cmqd"), ("kq", "Cmqd"),
           ("at", "Cmde"), ("VH", "Cmde"), ("taue", "Cmde"), ("mu", "Cmdd"), ("at", "Cmdd"), ("VH", "Cmdd"),
           ("Chat", "Cha"), ("deda", "Cha"), ("Chat", "Chqd"), ("lt", "Chqd"), ("mu", "Chqd"), ("mu", "Chdd"), ("at", "Chdd"),
           ("me", "mue"), ("mue", "h1"), ("Xe", "h1"), ("mu", "h1"), ("muke2", "h2"), ("mu", "h2"),
           ("mue", "l1"), ("Xe", "l1"), ("lt", "l1"), ("mu", "l1")]

    def _modos_de(d):
        out = {}
        for m, nombres in (("fijos", {"Fugoide": "Fug", "Corto período": "CP"}), ("libres", {"Segundo modo": "Seg", "Tercer modo": "Ter"})):
            M, _i = matriz_d(d, m)
            for n, l in modos(np.linalg.eigvals(M), m):
                if n in nombres:
                    c = caracteristicas(n, l, d["tau"])
                    out[nombres[n]] = (c["T"], c["zeta"])
        return out

    def _rel(a, b):
        return abs(b - a) / max(abs(a), 1e-12) if (np.isfinite(a) and np.isfinite(b)) else 0.0

    # aristas derivativa -> modo: se perturba cada término de la matriz un 10 % y se mira si el modo se entera (> 0,3 %)
    _d0 = derivativas(P)
    _m0 = _modos_de(_d0)
    for _k in ("CD", "CDa", "CL", "CLa", "Cma", "Cmad", "h", "Cmqd", "Cmde", "Cmdd", "Cha", "Chqd", "Chd", "Chdd", "h1", "h2", "l1", "tau"):
        _dd = dict(_d0)
        _dd[_k] = _d0[_k] * 1.1
        _mm = _modos_de(_dd)
        for _r in _RES:
            if _r in _mm and _r in _m0 and (_rel(_m0[_r][0], _mm[_r][0]) > 3e-3 or _rel(_m0[_r][1], _mm[_r][1]) > 3e-3):
                _ed.append((_k, _r))

    # el dato elegido, perturbado
    _sel = mapa6_ui.value
    _q = dict(P)
    _q[_sel] = P[_sel] + 2.0 if _sel == "xcg" else P[_sel] * 1.1
    _d1 = derivativas(_q)
    _m1 = _modos_de(_d1)

    def _cambia(k):
        if k in _RES:
            return k in _m0 and k in _m1 and (_rel(_m0[k][0], _m1[k][0]) > 5e-4 or _rel(_m0[k][1], _m1[k][1]) > 5e-4)
        if k in _INT:
            return _rel(_d0[k], _d1[k]) > 5e-4
        return k == _sel

    _alc, _pila = {_sel}, [_sel]
    while _pila:
        _u = _pila.pop()
        for _a, _z in _ed:
            if _a == _u and _z not in _alc:
                _alc.add(_z)
                _pila.append(_z)
    _vis = {k for k in _alc if _cambia(k)}
    _sub = [(a, z) for a, z in _ed if a in _vis and z in _vis]
    _txt = {**_DAT, **_INT, **_RES}

    def _valor(k):
        if k in _RES:
            T, z = _m0.get(k, (float("nan"), float("nan")))
            return f"T {T:.2f} s · ζ {z:.3f}"
        v = _d0[k]
        return f"{v:.2f}" if abs(v) >= 1 else (f"{v:.4f}" if abs(v) >= 1e-3 else f"{v:.2e}")

    def _delta(k):
        if k in _RES:
            (T0, z0), (T1, z1) = _m0[k], _m1[k]
            return f"T {100 * (T1 - T0) / T0:+.1f} % · ζ {100 * (z1 - z0) / max(abs(z0), 1e-12):+.1f} %"
        return f"{100 * (_d1[k] - _d0[k]) / abs(_d0[k]):+.1f} %"


    def _dnum(k):
        """Cambio en % (para los modos, el de T y el de ζ)."""
        if k in _RES:
            (T0, z0), (T1, z1) = _m0[k], _m1[k]
            return 100 * (T1 - T0) / T0, 100 * (z1 - z0) / max(abs(z0), 1e-12)
        return 100 * (_d1[k] - _d0[k]) / abs(_d0[k])

    def _mezcla(v):
        if v is None or abs(v) < 0.05:
            return "#f5f5f4", "#cfcfcf"
        t = min(1.0, np.log10(1 + abs(v)) / np.log10(31))
        base = (38, 98, 170) if v > 0 else (176, 64, 40)
        a = 0.10 + 0.55 * t
        rel = tuple(round(255 + (c - 255) * a) for c in base)
        bor = tuple(round(255 + (c - 255) * min(1.0, a + 0.3)) for c in base)
        return "#%02x%02x%02x" % rel, "#%02x%02x%02x" % bor

    def _leyenda(x, y):
        out = [f'<text x="{x}" y="{y - 6}" font-size="11" fill="#555">cuánto cambia (dato +10 %), en %:</text>']
        for j, v in enumerate((-30, -10, -3, -0.5, 0, 0.5, 3, 10, 30)):
            fi, bo = _mezcla(v)
            out.append(f'<rect x="{x + j * 34}" y="{y}" width="32" height="14" rx="3" fill="{fi}" stroke="{bo}"/>')
            out.append(f'<text x="{x + j * 34 + 16}" y="{y + 26}" font-size="9.5" fill="#666" text-anchor="middle">{"0" if v == 0 else f"{v:+g}"}</text>')
        out.append(f'<text x="{x}" y="{y + 38}" font-size="10" fill="#b04028">baja</text><text x="{x + 9 * 34 - 2}" y="{y + 38}" font-size="10" fill="#2662aa" text-anchor="end">sube</text>')
        return "".join(out)

    def _lineas(txt, n=52):
        out, l = [], ""
        for w in txt.split():
            if len(l) + len(w) + 1 > n:
                out.append(l)
                l = w
            else:
                l = (l + " " + w).strip()
        return out + ([l] if l else [])

    def _cartel(lista, c, x, ytop, ybot, texto, W, H):
        lin = _lineas(texto)
        w = min(390.0, 18 + 6.7 * max(len(z) for z in lin))
        h = 10 + 16 * len(lin)
        tx = min(max(4.0, x - w / 2), W - w - 4)
        ty = ybot + 6 if ybot + 6 + h <= H - 2 else (ytop - h - 6 if ytop - h - 6 >= 2 else max(2.0, H - h - 2))
        lista.append(f'<g class="tip t{c}" transform="translate({tx:.1f},{ty:.1f})"><rect width="{w:.0f}" height="{h}" rx="6" fill="#262a31" opacity="0.97"/>'
                     + "".join(f'<text x="9" y="{17 + 16 * j}" font-size="12" fill="#f4f4f4">{_html.escape(z)}</text>' for j, z in enumerate(lin)) + "</g>")

    def _estilo(svgid, n):
        return ("<style>" + f"#{svgid} .tip{{opacity:0;pointer-events:none}} #{svgid} .hit{{cursor:help}}"
                + "".join(f"#{svgid}:has(.h{c}:hover) .t{c}{{opacity:1}}" for c in range(n)) + "</style>")

    # ---- foco al pasar el mouse: se pintan las flechas que salen y llegan, el resto se atenúa ----
    _SALE, _LLEGA = "#1f8a70", "#7a4fb0"

    def _marcas(svgid):
        return "".join(f'<marker id="{svgid}{s}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
                       f'<path d="M0,0.5 L8,4 L0,7.5 z" fill="{c}"/></marker>' for s, c in (("o", _SALE), ("i", _LLEGA), ("e", "#262a31")))

    def _vecinos(aristas):
        v = {}
        for a, z in aristas:
            v.setdefault(a, set()).add(z)
            v.setdefault(z, set()).add(a)
        return v

    def _clase_nodo(i, k, ix, vec):
        return f"nd n{i}" + "".join(f" v{ix[m]}" for m in sorted(vec.get(k, ()), key=lambda m: ix[m]) if m in ix)

    def _foco(svgid, nn, na, ends):
        s = f"#{svgid}"
        css = [f"{s} .nd,{s} .ar{{transition:opacity .12s,stroke .12s}}"]
        for i in range(nn):
            h = f"{s}:has(.n{i}:hover)"
            css.append(f"{h} .nd{{opacity:.28}}{h} .ar{{opacity:.07}}{h} :is(.n{i},.v{i}){{opacity:1}}"
                       f"{h} .o{i}{{opacity:1;stroke:{_SALE};stroke-width:2.6;marker-end:url(#{svgid}o)}}"
                       f"{h} .i{i}{{opacity:1;stroke:{_LLEGA};stroke-width:2.6;marker-end:url(#{svgid}i)}}")
        for m in range(na):
            h = f"{s}:has(.x{m}:hover)"
            a, b = ends[m]
            css.append(f"{h} .nd{{opacity:.28}}{h} .ar{{opacity:.07}}{h} :is(.n{a},.n{b}){{opacity:1}}"
                       f"{h} .y{m}{{opacity:1;stroke:#262a31;stroke-width:2.6;marker-end:url(#{svgid}e)}}")
        return "<style>" + "".join(css) + "</style>"

    # ---------- capas (camino más largo) y ruteo con carriles ----------
    _capa = {_sel: 0}
    for _it in range(len(_vis) + 1):
        for _a, _z in _sub:
            if _a in _capa and _capa.get(_z, -1) < _capa[_a] + 1:
                _capa[_z] = _capa[_a] + 1
    _ult = max(1, max([_capa[k] for k in _capa if k not in _RES], default=0) + 1)
    for _k in _capa:
        if _k in _RES:
            _capa[_k] = _ult
    _ncap = _ult + 1
    _ncapa = dict(_capa)
    _cad = []
    for _a, _z in _sub:
        _p = [_a]
        for _L in range(_capa[_a] + 1, _capa[_z]):
            _dm = ("carril", _a, _z, _L)
            _ncapa[_dm] = _L
            _p.append(_dm)
        _p.append(_z)
        _cad.append(_p)
    _segs = [(p[i], p[i + 1]) for p in _cad for i in range(len(p) - 1)]
    _pred = {nd: [u for u, v in _segs if v == nd] for nd in _ncapa}
    _succ = {nd: [v for u, v in _segs if u == nd] for nd in _ncapa}
    _orden = list(_DAT) + list(_INT) + list(_RES)
    _capas = [sorted([nd for nd in _ncapa if _ncapa[nd] == i], key=lambda nd: _orden.index(nd) if nd in _orden else 999) for i in range(_ncap)]

    def _rangos(cs):
        return {nd: j - (len(c) - 1) / 2 for c in cs for j, nd in enumerate(c)}

    def _cruces(cs):
        r = _rangos(cs)
        tot = 0
        for i in range(_ncap - 1):
            ss = [(u, v) for u, v in _segs if _ncapa[u] == i]
            for a_ in range(len(ss)):
                for b_ in range(a_ + 1, len(ss)):
                    if (r[ss[a_][0]] - r[ss[b_][0]]) * (r[ss[a_][1]] - r[ss[b_][1]]) < 0:
                        tot += 1
        return tot

    _mejor, _cmin = [list(c) for c in _capas], _cruces(_capas)
    for _barrido in range(8):
        _idx = range(1, _ncap) if _barrido % 2 == 0 else range(_ncap - 2, -1, -1)
        for _i in _idx:
            _r = _rangos(_capas)
            _vec = _pred if _barrido % 2 == 0 else _succ
            _capas[_i].sort(key=lambda nd: np.mean([_r[m] for m in _vec[nd]]) if _vec[nd] else _r[nd])
        _c = _cruces(_capas)
        if _c < _cmin:
            _mejor, _cmin = [list(c) for c in _capas], _c
    _capas = _mejor

    _bw, _pitch, _bh, _top = 172, 230, 38, 44
    _hreal, _hcar = 58, 16
    _alto = [sum(_hcar if isinstance(nd, tuple) else _hreal for nd in c) for c in _capas]
    _Hc = max(_alto)
    _W = 20 + (_ncap - 1) * _pitch + _bw + 190   # lugar para el cambio de T y ζ a la derecha de los modos
    _H = _top + _Hc + 12
    _yy = {}
    for _i, _c in enumerate(_capas):
        _yc = _top + (_Hc - _alto[_i]) / 2
        for nd in _c:
            _h = _hcar if isinstance(nd, tuple) else _hreal
            _yy[nd] = _yc + _h / 2
            _yc += _h
    _xx = {nd: 10 + _ncapa[nd] * _pitch for nd in _ncapa}
    _psal, _pent = {}, {}
    for nd in _ncapa:
        if isinstance(nd, tuple):
            continue
        for _lista, _dic in ((_succ[nd], _psal), (_pred[nd], _pent)):
            _ls = sorted(_lista, key=lambda m: _yy[m])
            _kk = len(_ls)
            _paso = min(8.0, 28.0 / max(1, _kk - 1)) if _kk > 1 else 0
            for _j, _m in enumerate(_ls):
                _dic[(nd, _m)] = _yy[nd] + (_j - (_kk - 1) / 2) * _paso

    def _ruta(p):
        pts = [(_xx[p[0]] + _bw, _psal[(p[0], p[1])])]
        for nd in p[1:-1]:
            pts += [(_xx[nd] - 6, _yy[nd]), (_xx[nd] + _bw + 6, _yy[nd])]
        xd, yd = _xx[p[-1]], _pent[(p[-1], p[-2])]
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
        x0, y0 = pts[0]
        for j, (x1, y1) in enumerate(pts[1:] + [(xd - 10, yd)]):
            if j % 2 == 1:
                d += f" L{x1:.1f},{y1:.1f}"
            else:
                dx = (x1 - x0) * 0.5
                d += f" C{x0 + dx:.1f},{y0:.1f} {x1 - dx:.1f},{y1:.1f} {x1:.1f},{y1:.1f}"
            x0, y0 = x1, y1
        return d + f" L{xd - 1:.1f},{yd:.1f}"

    _H = max(_H + 46, 260)                 # lugar para la leyenda y los carteles
    _S = [f'<svg id="mv6" viewBox="0 0 {_W} {_H}" width="100%" style="max-width:{max(_W, 600)}px;font-family:sans-serif">',
          '<defs><marker id="m6" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0.5 L8,4 L0,7.5 z" fill="#6f7a86"/></marker>' + _marcas("mv6") + '</defs>']
    _tips = []
    _ix6 = {k: i for i, k in enumerate(_capa)}
    _vec6 = _vecinos([(p[0], p[-1]) for p in _cad])
    _ends6 = []
    _S.append(_leyenda(10, _H - 40))
    for _i in range(_ncap):
        _t = "DATO" if _i == 0 else ("MODOS" if _i == _ncap - 1 else f"PASO {_i}")
        _S.append(f'<text x="{10 + _i * _pitch + _bw / 2}" y="22" text-anchor="middle" font-size="13" font-weight="bold" fill="#555">{_t}</text>')
    for _p in _cad:
        _S.append(f'<path d="{_ruta(_p)}" fill="none" stroke="#fff" stroke-width="5" opacity="0.9"/>')
    for _p in _cad:
        _c = len(_tips)
        _m = len(_ends6)
        _ends6.append((_ix6[_p[0]], _ix6[_p[-1]]))
        _S.append(f'<path class="ar o{_ix6[_p[0]]} i{_ix6[_p[-1]]} y{_m}" d="{_ruta(_p)}" fill="none" stroke="#7d8791" stroke-width="1.8" opacity="0.9" marker-end="url(#m6)"/>')
        _S.append(f'<path class="hit h{_c} x{_m}" d="{_ruta(_p)}" fill="none" stroke="#000" stroke-opacity="0" stroke-width="10"/>')
        _xm, _ym = (_xx[_p[0]] + _bw + _xx[_p[-1]]) / 2, (_yy[_p[0]] + _yy[_p[-1]]) / 2
        _cartel(_tips, _c, _xm, _ym - 4, _ym + 4, f"{_txt[_p[0]]} entra en la cuenta de {_txt[_p[-1]]}.", _W, _H)
    for _k in _capa:
        _x, _y = _xx[_k], _yy[_k]
        _es = _k == _sel
        _c = len(_tips)
        _S.append(f'<g class="hit h{_c} {_clase_nodo(_ix6[_k], _k, _ix6, _vec6)}">')
        if _es:
            _fi, _bo = "#3d4652", "#262a31"
        else:
            _v = _dnum(_k)
            _fi, _bo = _mezcla(_v[0] if _k in _RES else _v)   # los modos se pintan por el cambio de T
        _cartel(_tips, _c, _x + _bw / 2, _y - _bh / 2, _y + _bh / 2,
                _DESC.get(_k, _txt[_k]) + ("" if _es else f" Cambio: {_delta(_k)}."), _W, _H)
        _S.append(f'<rect x="{_x}" y="{_y - _bh / 2}" width="{_bw}" height="{_bh}" rx="7" fill="{_fi}" stroke="{_bo}" stroke-width="1.6"/>')
        _tc = "#fff" if _es else "#222"
        _S.append(f'<text x="{_x + 8}" y="{_y - 4}" font-size="13" font-weight="bold" fill="{_tc}">{_txt[_k]}</text>')
        if _es:
            _S.append(f'<text x="{_x + 8}" y="{_y + 12}" font-size="11" fill="#fff">{"se atrasa 2 % CAM" if _k == "xcg" else "se sube un 10 % (en módulo)"}</text>')
        elif _k in _RES:
            _S.append(f'<text x="{_x + 8}" y="{_y + 12}" font-size="11" fill="#222">{_valor(_k)}</text>')
            # dos fichas a la derecha: cambio de T y cambio de ζ, cada una con su color
            for _j, (_nom, _vv) in enumerate((("T", _v[0]), ("ζ", _v[1]))):
                _f2, _b2 = _mezcla(_vv)
                _S.append(f'<rect x="{_x + _bw + 6 + _j * 92}" y="{_y - 10}" width="88" height="20" rx="4" fill="{_f2}" stroke="{_b2}"/>')
                _S.append(f'<text x="{_x + _bw + 50 + _j * 92}" y="{_y + 4}" font-size="11.5" font-weight="bold" fill="#222" text-anchor="middle">{_nom} {_vv:+.1f} %</text>')
        else:
            _S.append(f'<text x="{_x + 8}" y="{_y + 12}" font-size="11.5" fill="#222">{_valor(_k)}  <tspan font-weight="bold">{_delta(_k)}</tspan></text>')
        _S.append("</g>")
    _S += _tips + [_estilo("mv6", len(_tips)), _foco("mv6", len(_ix6), len(_ends6), _ends6), "</svg>"]
    _nada = [_RES[k] for k in _RES if k not in _vis] + [_INT[k] for k in _INT if k not in _vis and k in _alc]
    mo.vstack([
        mo.md(r"""
    ### 5.0 Mapa vivo: de cada dato a cada modo
    Elegí un dato y se ve **por dónde entra** en la Fase 6: primero las magnitudes intermedias ($\mu$, $\tau$, $l_t$, $V_H$…),
    después las derivativas (rigidez, amortiguamientos, inercia, charnela) y al final **qué modos se enteran**.
    Cada casilla dice su valor con el avión de la sección 2 y cuánto cambia si el dato sube un 10 %. A la derecha de cada modo, el cambio de T y de ζ.
    Las flechas de derivativa a modo están **calculadas**: aparecen solo si esa derivativa, sola, mueve el modo más de 0,3 %.
    **Pasá el mouse** por una casilla para ver qué es y su fórmula, o por una flecha para ver qué entra en qué.
    El **color** dice cuánto cambia: azul si sube, terracota si baja, más intenso cuanto más cambia (escala logarítmica). Los modos se pintan por el cambio de T; a la derecha, el de T y el de ζ por separado.
        """),
        mapa6_ui,
        mo.Html("".join(_S)),
        mo.md(("**No cambian:** " + ", ".join(_nada) + ".") if _nada else ""),
    ], gap=0.5)
    return


@app.cell(hide_code=True)
def _(P, mo, modos, np, sistema):
    _M, _i, _d = sistema(P, "libres")
    _Mf, _if, _df = sistema(P, "fijos")
    _ex = {n: l for n, l in modos(np.linalg.eigvals(_Mf), "fijos")}
    _exl = {n: l for n, l in modos(np.linalg.eigvals(_M), "libres")}
    _tau = _d["tau"]

    def _osc(m, c, k):
        if k <= 0 or m <= 0:
            return None, None, "sin resorte (k ≤ 0): no oscila"
        wn = np.sqrt(k / m)
        z = c / (2 * np.sqrt(k * m))
        lam = complex(-z * wn, wn * np.sqrt(max(1 - z * z, 0)))
        return wn, z, f"{lam.real:.3f} ± {lam.imag:.3f} i"

    _sp = (_d["h"], _d["h"] * _d["CLa"] / 2 - (_d["Cmqd"] + _d["Cmad"]), -(_d["Cma"] + _d["CLa"] * _d["Cmqd"] / 2))
    _ph = (1.0, _d["CD"], _d["CL"] ** 2 / 2)
    _t3 = (_d["h2"], -_d["Chdd"], -_d["Chd"])
    _filas = []
    for _nom, (_m, _c, _k), _real in (("Corto período", _sp, _ex.get("Corto período")),
                                     ("Fugoide", _ph, _ex.get("Fugoide")),
                                     ("Tercer modo (elevador)", _t3, _exl.get("Tercer modo"))):
        _wn, _z, _txt = _osc(_m, _c, _k)
        _rt = "—" if _real is None else f"{_real.real:.3f} ± {abs(_real.imag):.3f} i"
        _T = "—" if _wn is None else f"{2 * np.pi * _tau / (_wn * np.sqrt(max(1 - _z * _z, 1e-9))):.2f}"
        _filas.append(f"| {_nom} | {_m:.4g} | {_c:.4g} | {_k:.4g} | {('—' if _z is None else f'{_z:.3f}')} | {_txt} | {_rt} | {_T} |")
    mo.md(r"""
    ### 5.2 Rigidez, amortiguamiento e inercia: cada modo es una masa con resorte

    Cada modo se comporta como $m\,\ddot x + c\,\dot x + k\,x = 0$, con $\omega_n=\sqrt{k/m}$ y $\zeta = c/(2\sqrt{km})$:

    - **Corto período** (aproximación $u = 0$, ecuaciones Z y M):
      $\;\underbrace{h}_{m}\,\ddot\alpha + \underbrace{\left[h\tfrac{C_{L\alpha}}{2} - (C_{m\dot\theta}+C_{m\dot\alpha})\right]}_{c}\dot\alpha + \underbrace{\left[-\left(C_{m\alpha}+\tfrac{C_{L\alpha}}{2}C_{m\dot\theta}\right)\right]}_{k}\alpha = 0$.
      La **rigidez** es la estabilidad estática ($C_{m\alpha}$, o sea la distancia a $N_0$) **más** un aporte del amortiguamiento ($C_{L\alpha}C_{m\dot\theta}/2$).
      Esa suma es el **margen de maniobra** de la Fase 4: el $k$ se anula cerca de $N_m$, no de $N_0$.
      Por eso al atrasar el CG la frecuencia baja (T sube) mientras σ casi no cambia: σ depende de $c/m$, no de $k$.
    - **Fugoide** (Lanchester, α = 0): $\ddot u + C_D\,\dot u + \tfrac{C_L^2}{2}\,u = 0$. El "resorte" es la **gravedad**: el avión cambia altura por velocidad.
      El amortiguador es la **resistencia**. No aparece ninguna derivativa de momento: el CG casi no lo toca.
    - **Tercer modo** (elevador libre): $h_2\,\ddot\delta - C_{h\dot\delta}\,\dot\delta - C_{h\delta}\,\delta = \text{(acoples con }\alpha,\ \theta)$.
      El **resorte** es $C_{h\delta}$, que sale del balance aerodinámico ($c_b/c_f$) de la Fase 3. Si se balancea mucho el elevador para bajar la fuerza en el bastón, **se ablanda el resorte** y el tercer modo baja de frecuencia.

    En unidades de $t/\tau$ con el avión de la sección 2:

    | Modo | m | c | k | ζ aprox. | λ aprox. | λ exacta (modelo completo) | T aprox. [s] |
    |---|---|---|---|---|---|---|---|
    """ + "\n".join(_filas) + r"""

    La aproximación del corto período y la del tercer modo andan muy bien. La de Lanchester da el período del fugoide, pero subestima un poco el amortiguamiento.
    """)
    return


@app.cell(hide_code=True)
def _(P, derivativas, mo, np, sistema):
    def _brentq(f, a, b, it=70):
        fa, fb = f(a), f(b)
        if fa * fb > 0:
            return None
        for _ in range(it):
            m = 0.5 * (a + b)
            fm = f(m)
            if fa * fm <= 0:
                b, fb = m, fm
            else:
                a, fa = m, fm
        return 0.5 * (a + b)

    def _cma_libre(x):
        d = derivativas(dict(P, xcg=x))
        return d["Cma"] - d["Cmde"] * d["Cha"] / d["Chd"]

    def _rigidez_sp(x):
        d = derivativas(dict(P, xcg=x))
        return d["Cma"] + d["CLa"] * d["Cmqd"] / 2

    def _maxre(x, m):
        return float(np.max(np.linalg.eigvals(sistema(dict(P, xcg=x), m)[0]).real))

    _N0 = P["N0"]
    _N0p = _brentq(_cma_libre, 30, 95)
    _Nm = _brentq(_rigidez_sp, 30, 99)
    _divf = _brentq(lambda x: _maxre(x, "fijos") - 1e-9, 60, 95)
    _divl = _brentq(lambda x: _maxre(x, "libres") - 1e-9, 55, 95)
    _f = lambda v: "—" if v is None else f"{v:.2f} %"
    mo.md(f"""
    ### 5.3 La estática es el límite de la dinámica

    Si en las ecuaciones de la Fase 6 se hace $\\lambda \\to 0$ (movimiento infinitamente lento), quedan las condiciones de equilibrio de las fases anteriores.
    Por eso los puntos neutros **estáticos** son los $x_{{cg}}$ donde una raíz **dinámica** pasa por cero:

    | Punto | Condición estática | Fase | Valor | Divergencia dinámica (raíz real que pasa a σ > 0) |
    |---|---|---|---|---|
    | $N_0$ | $C_{{m\\alpha}} = 0$ | 2 | {_f(_N0)} | mandos fijos: **{_f(_divf)}** |
    | $N_0'$ | $C_{{m\\alpha}} - C_{{m\\delta}}\\,\\dfrac{{C_{{h\\alpha}}(1-\\partial\\varepsilon/\\partial\\alpha)}}{{C_{{h\\delta}}}} = 0$ | 3 | {_f(_N0p)} | mandos libres: **{_f(_divl)}** |
    | $N_m$ (aprox.) | $C_{{m\\alpha}} + \\tfrac{{C_{{L\\alpha}}}}{{2}}C_{{m\\dot\\theta}} = 0$ | 4 | {_f(_Nm)} | la rigidez del corto período se anula (ya no oscila desde antes) |

    - El $N_0'$ de esta tabla sale con los datos de la Fase 6 (68,8 %). El informe de la Fase 3 dio 69,05 %: la diferencia es el $\\partial\\varepsilon/\\partial\\alpha$ = 0,0933 que usó la Fase 6 contra el 0,1368 de la Fase 3.
    - **Mandos libres es menos estable que mandos fijos** por la misma razón en la estática y en la dinámica: el elevador flota y le quita efectividad a la cola.
    - Entre $N_0$ y $N_m$ el avión **diverge**, aunque el corto período (aproximado) todavía tenga "resorte". La divergencia es lenta: es la raíz del fugoide que se hace real y positiva, porque el término independiente de la cuártica es proporcional a $C_{{m\\alpha}}$.
    """)
    return


@app.cell(hide_code=True)
def _(TangleLatex, mo):
    _c = lambda l, d: {"light": l, "dark": d}
    rel_charnela = mo.ui.anywidget(
        TangleLatex(
            latex=(
                r"\begin{aligned}"
                r"\htmlData{tip=cha}{C_{h\alpha}} &= \tangle{cha}\times10^{-3}\,\tfrac{1}{^\circ} & \quad \htmlData{tip=chd}{C_{h\delta}} &= \tangle{chd}\times10^{-3}\,\tfrac{1}{^\circ}\\[4pt]"
                r"\htmlData{tip=xe}{X_e} &= \tangle{xe}\ \text{m} & \quad \htmlData{tip=ie}{I_e} &= \tangle{ie}\ \text{kg m}^2"
                r"\end{aligned}"
            ),
            parameters={
                "cha": {"value": -0.29, "min_value": -3, "max_value": 2, "step": 0.01, "digits": 2, "color": _c("#c0392b", "#ff8a7a")},
                "chd": {"value": -4.84, "min_value": -10, "max_value": -0.2, "step": 0.02, "digits": 2, "color": _c("#246bce", "#75a7ff")},
                "xe": {"value": 0.10, "min_value": -0.3, "max_value": 0.5, "step": 0.01, "digits": 2, "color": _c("#a23b78", "#f08bc2")},
                "ie": {"value": 12.0, "min_value": 2, "max_value": 40, "step": 0.5, "digits": 1, "color": _c("#147a68", "#5ed5bd")},
            },
            tips={
                "cha": "<b>Chα</b> [10⁻³ 1/°], arrastrable: tendencia del elevador a flotar cuando cambia α, con δ = 0. Informe: −0,29.",
                "chd": "<b>Chδ</b> [10⁻³ 1/°], arrastrable: tendencia restauradora, el resorte del elevador. Se cambia con el balanceo aerodinámico. Informe: −4,84.",
                "xe": "<b>Xe</b> [m], arrastrable: distancia de la charnela al CG del elevador (desbalance de masa). Negativo = contrapeso delante de la charnela. Informe: 0,10 m.",
                "ie": "<b>Ie</b> [kg·m²], arrastrable: inercia del elevador respecto de la charnela. Junto con Chδ fija el tercer modo. Informe: 12.",
            },
            theme="light",
        )
    )
    return (rel_charnela,)


@app.cell(hide_code=True)
def _(COLORES, ObservablePlot, P, caracteristicas, derivativas, mo, modos, np, rel_charnela, sistema):
    _v = rel_charnela.values
    _R2D = 180 / np.pi
    _Q = dict(P, Chat=_v["cha"] * 1e-3 * _R2D, Chd=_v["chd"] * 1e-3 * _R2D, Xe=_v["xe"], muke2=_v["ie"])

    def _pts(p, tipo):
        M, _i, d = sistema(p, "libres")
        out = []
        for n, l in modos(np.linalg.eigvals(M), "libres"):
            for sg in ((1, -1) if l.imag else (1,)):
                out.append({"s": float(l.real), "x": float(sg * l.imag), "m": n, "t": tipo})
        return out, d

    _a, _d = _pts(_Q, "tu elevador")
    _b, _d0 = _pts(P, "sección 2")
    _rows = []
    for _n, _l in modos(np.linalg.eigvals(sistema(_Q, "libres")[0]), "libres"):
        _c = caracteristicas(_n, _l, _d["tau"])
        _Ttxt = "∞" if not np.isfinite(_c["T"]) else f"{_c['T']:.2f}"
        _rows.append(f"| {_n} | {_l.real:.3f} ± {abs(_l.imag):.3f} i | {_Ttxt} | {_c['zeta']:.3f} |")

    def _brentq(f, a, b, it=60):
        fa, fb = f(a), f(b)
        if fa * fb > 0:
            return None
        for _ in range(it):
            m = 0.5 * (a + b)
            fm = f(m)
            if fa * fm <= 0:
                b, fb = m, fm
            else:
                a, fa = m, fm
        return 0.5 * (a + b)

    def _cmal(x):
        d = derivativas(dict(_Q, xcg=x))
        return d["Cma"] - d["Cmde"] * d["Cha"] / d["Chd"]

    _N0p = _brentq(_cmal, 0, 140)
    _w3 = np.sqrt(-_d["Chd"] / _d["h2"]) if _d["Chd"] < 0 else float("nan")
    _dom = list(COLORES.keys())
    _plano = ObservablePlot(
        """
        Plot.plot({
          title: "Mandos libres completo: cruces = tu elevador, círculos = sección 2",
          x: { grid: true, label: "σ" }, y: { grid: true, label: "ξ" },
          color: { domain: dom, range: rng, legend: true },
          marks: [ Plot.ruleX([0]), Plot.ruleY([0]),
                   Plot.dot(b, { x: "s", y: "x", stroke: "m", r: 7, strokeOpacity: 0.5 }),
                   Plot.dot(a, { x: "s", y: "x", stroke: "m", r: 6, strokeWidth: 3, symbol: "times" }) ],
        })
        """,
        variables={"a": _a, "b": _b, "dom": _dom, "rng": [COLORES[k] for k in _dom]}, width=560, height=300)
    _ratio = _v["cha"] / _v["chd"]
    mo.vstack([
        mo.md(r"""
    ### 5.4 Mandos libres: qué hace cada coeficiente del elevador

    Los coeficientes en **10⁻³ por grado**, como en la Fase 3 (el modelo los pasa a 1/rad). El resto del avión es el de la sección 2.

    - $C_{h\alpha}$ es el **acople**: cuánto flota el elevador cuando cambia α. Mueve $N_0'$ y el segundo modo. Con $C_{h\alpha} = 0$ el elevador no flota y la estabilidad libre es igual a la fija.
    - $C_{h\delta}$ es el **resorte** del elevador. Sale del balance aerodinámico ($c_b/c_f$): más balance da menos $\lvert C_{h\delta}\rvert$, menos fuerza en el bastón, un tercer modo **más lento** y, con mucho balance, un elevador que flota de más.
    - $X_e$ es el **balance de masa**. No cambia nada de la estática (los $C_h$ son aerodinámicos). Cambia cómo las aceleraciones del avión mueven al elevador. Con contrapeso delante de la charnela ($X_e < 0$), el acople inercial cambia de signo.
    - $I_e$ es la **inercia** del elevador: con el mismo resorte, más inercia da menos frecuencia en el tercer modo.
        """),
        rel_charnela,
        mo.md(f"""
    $C_{{h\\alpha}}/C_{{h\\delta}}$ = **{_ratio:.4f}** (informe: 0,0601) → $N_0'$ estático con datos de la Fase 6 = **{('—' if _N0p is None else f'{_N0p:.2f} %')}** (con $N_0$ = {P['N0']:.2f} %).
    Resorte del elevador: $\\sqrt{{-C_{{h\\delta}}/h_2}}$ = **{_w3:.1f}** (en t/τ). Compará con la ξ del tercer modo en la tabla.
        """),
        _plano,
        mo.md("| Modo | λ | T [s] | ζ |\n|---|---|---|---|\n" + "\n".join(_rows)),
    ], gap=0.5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.accordion({"5.5 De qué depende cada cosa (balance aerodinámico, cb, cf y compañía)": mo.md(r"""

    **El elevador visto de costado:** la parte **delante** de la charnela es el balance ($c_b$); la parte **detrás**, la que hace el momento de charnela "normal" ($c_f$).
    El aire que pega en $c_b$ hace momento **contrario** al de $c_f$. Por eso, al aumentar $c_b/c_f$ (retrasar la charnela), baja el momento de charnela neto.

    | Si aumenta… | $C_{h\alpha}$ | $C_{h\delta}$ | Fuerza en el bastón | $N_0'$ | Tercer modo | Ojo con |
    |---|---|---|---|---|---|---|
    | $c_b/c_f$ (balance por overhang) | → 0 (puede pasar a +) | $\lvert\cdot\rvert$ baja | baja | se acerca a $N_0$ (o lo pasa) | más lento | **sobrebalance**: $C_{h\delta}\to 0$, inversión de fuerzas, no linealidad a δ grande |
    | $c_f/c$ (elevador más grande en cuerda) | más negativo | más negativo | sube | | más rápido | también sube τ y $C_{m\delta}$ |
    | $S_e/S_t$ | | | sube ($S_e c_e$) | | | sube τ → sube $C_{m\delta}$ (Fase 2) |
    | Gap sellado | más balance efectivo | más balance efectivo | baja | | | |
    | Nariz roma (vs. aguda) | más balance | más balance | baja | | | no lineal a δ grande |
    | Tab de compensación $\delta_t$ | — | — | la anula en una V | — | — | no cambia pendientes, solo corre $\delta_{flot}$ |
    | $X_e$ (balance de masa) | — | — | — (estática) | — | cambia el acople | flutter, respuesta a ráfagas |
    | $G$ (relación de mando) | — | — | escala toda la fuerza | — | — | límites de 75 lb y gradientes |

    **Y del lado del avión** (sección 2 y Fase 2):

    | Si aumenta… | $C_{m\alpha}$ (rigidez) | $C_{m\dot\theta}$, $C_{m\dot\alpha}$ (amortig.) | Corto período | Fugoide |
    |---|---|---|---|---|
    | $x_{cg}$ (CG atrás) | menos negativa (menos rigidez) | casi igual ($l_t$ se acorta un poco) | T ↑, σ ≈ igual | casi nada |
    | $S_t$, $l_t$ | más negativa ($N_0$ atrás) | más negativas ($\propto V_H\,l_t$) | T ↓, σ más negativa | casi nada |
    | $\partial\varepsilon/\partial\alpha$ | menos negativa ($N_0$ adelante) | $C_{m\dot\alpha}$ más negativa | poco | casi nada |
    | $k_{yy}$ | — | — | T ↑, σ menos negativa | — |
    | $V$ | — | — | T ↓ en segundos ($\tau$ ↓) | T ∝ V (Lanchester) |
    | $C_{D0}$ | — | — | casi nada | ζ ↑ |

    Las filas de $S_t$, $l_t$ y $\partial\varepsilon/\partial\alpha$ suponen que $N_0$ se **recalcula** (Fase 2). En este notebook $N_0$ es un **dato fijo** (71,42 %), así que acá esos tres solo cambian los amortiguamientos.
    En `Herramienta_MDV_Fases2a6.py` el $N_0$ sí se recalcula y se ve el efecto completo.
    """)})
    return


@app.cell(hide_code=True)
def _(P, caracteristicas, mo, modos, np, sistema):
    def _sal(p):
        out = {}
        for m, nombres in (("fijos", ("Corto período", "Fugoide")), ("libres", ("Segundo modo", "Tercer modo"))):
            M, _i, d = sistema(p, m)
            for n, l in modos(np.linalg.eigvals(M), m):
                if n in nombres:
                    c = caracteristicas(n, l, d["tau"])
                    out[f"σ {n}"] = c["sigma"]
                    out[f"T {n}"] = c["T"]
        return out

    _base = _sal(P)
    _cols = list(_base.keys())
    _params = [("xcg", "Xcg"), ("V", "V"), ("kyy", "kyy"), ("CD0", "CD0"), ("St", "St"), ("Lt0", "lt"), ("aw", "aw"),
               ("at", "at"), ("deda", "dε/dα"), ("kq", "Cmθ̇"), ("ka", "Cmα̇"), ("Chat", "Chα"), ("Chd", "Chδ"),
               ("Xe", "Xe"), ("muke2", "Ie elevador"), ("me", "me")]
    _lin = ["| +10 % | " + " | ".join(_cols) + " |", "|---|" + "---|" * len(_cols)]
    for _k, _lab in _params:
        try:
            _o = _sal(dict(P, **{_k: P[_k] * 1.1}))
        except Exception:
            continue
        _cel = []
        for _c in _cols:
            _a, _b = _base.get(_c), _o.get(_c)
            if _a is None or _b is None or not (np.isfinite(_a) and np.isfinite(_b)):
                _cel.append("·")
                continue
            _dd = _b - _a
            _cel.append("" if abs(_dd) < 5e-4 * max(abs(_a), 1e-9) else ("↑ " if _dd > 0 else "↓ ") + (f"{_dd:+.3f}" if abs(_dd) >= 0.001 else f"{_dd:+.5f}"))
        _lin.append(f"| **{_lab}** | " + " | ".join(_cel) + " |")
    mo.vstack([
        mo.md(r"""
    ### 5.6 Matriz de sensibilidad de la Fase 6
    Cada fila aumenta un dato un 10 % (en módulo) sobre el avión de la sección 2 y muestra cuánto cambia cada modo.
    σ en t/τ (más negativo = más amortiguado); T en segundos. Las celdas vacías son cambios menores al 0,05 %.
        """),
        mo.md("Base: " + " · ".join(f"{k} = {v:.3f}" for k, v in _base.items())),
        mo.md("\n".join(_lin)),
        mo.md(r"""
    **Para la defensa, lo que se lee en la tabla:**
    - El **CG** mueve el período del corto período, no su σ. Es la rigidez $C_{m\alpha}$: de ahí sale el nuevo límite trasero (T > 5 s en ≈ 55,8 %).
    - **$C_{m\dot\theta}$** es el que más amortigua el corto período. $C_{m\dot\alpha}$ ayuda mucho menos.
    - El **fugoide** se entera sobre todo de V ($T\propto V$) y de $C_{D0}$ (Lanchester). Las derivativas de momento lo cambian en 1 % o menos.
    - $S_t$, $l_t$ y $a_t$ acá solo mueven amortiguamientos, porque $N_0$ está fijo en 71,42 %. Ver la nota de la tabla 5.5.
    - **$C_{h\delta}$ e $I_e$** fijan el tercer modo (resorte y masa del elevador). **$C_{h\alpha}$ y $X_e$** acoplan el elevador con el avión y mueven el segundo modo.
        """),
    ], gap=0.5)
    return


if __name__ == "__main__":
    app.run()
