# Fase 6: deducciones y procedimientos para el escrito

Números del informe G04 (Rev. 25/11). λ siempre en t/τ; períodos y tiempos en segundos.

## Deducciones

### D1. Adimensionalización: τ, μ, h y el CL/2
- **Fuerzas:** se divide por ρSV². En X: m·dΔV/dt = …  →  m/(ρSV²)·dΔV/dt = (m/ρSV)·d(ΔV/V)/dt. Aparece sola **τ = m/(ρSV)** y la ecuación queda en **du/d(t/τ)**, con u = ΔV/V.
- **El peso en X:** W/(ρSV²) = ½·W/(½ρSV²) = **CL/2**.
- **Momento:** Iyy·θ̈ = ½ρV²Sc·Cm. Se divide por ½ρV²Sc y se pasa a t/τ (θ̈ = θ''/τ²). El coeficiente de θ'' es Iyy/(½ρV²Sc·τ²) = **h = 2(kyy/c)²/μ**, con **μ = m/(ρSc)**.
- **Identidad clave:** **V·τ = μ·c**.
- Valores: τ = 4,40 s, μ = 243,7, h = 0,0203, CL/2 = 0,337.

### D2. Cmθ̇ (amortiguamiento en cabeceo)
1. El avión rota con q: la cola, a lt del CG, ve **Δαt = q·lt/V** (curvatura del vuelo, Fase 4).
2. ΔCm = −at·VH·ηt·Δαt = −at·VH·ηt·(lt/V)·q.
3. En t/τ (q = θ'/τ y V·τ = μ·c): Cmθ̇ = −at·VH·ηt·lt/(c·μ).
4. Por 1,1 (aporte de ala y fuselaje): **Cmθ̇ = −1,1·at·VH·ηt·lt/(c·μ) = −0,0701** (de libro, por q·c/2V: Cmq = Cmθ̇·2μ ≈ −34).

### D3. Cmα̇ (retardo del downwash)
1. El downwash que llega a la cola lo produjo el ala hace **Δt = lt/V**: ε = (dε/dα)·(α − α̇·lt/V).
2. La cola ve αt = α − ε: aparece un término extra **+(dε/dα)·α̇·lt/V**.
3. ΔCm = −at·VH·ηt·(dε/dα)·(lt/V)·α̇. En t/τ: **Cmα̇ = −at·VH·ηt·(lt/(c·μ))·(dε/dα) = −0,0059**.
4. Depende de la velocidad con que cambia α, no de α.

### D4. Cmα y CDα
- **Cmα = (dCm/dCL)·(dCL/dα) = CLα·(dCm/dCL)fijos = −CLα·(N0 − Xcg) = −1,283 1/rad** (ecuación de estabilidad de la Fase 2 por la pendiente).
- **CDα:** CD = CD0 + K·CL²  →  dCD/dα = 2K·CL·CLα = **0,2247 1/rad**, con el CL de equilibrio (la parásita no depende de α).

### D5. De las ecuaciones a la cuártica (Euler)
1. Se propone u = u₁·e^(λt/τ), α = α₁·e^(λt/τ), θ = θ₁·e^(λt/τ): derivar pasa a ser multiplicar por λ.
2. Queda un sistema **algebraico homogéneo** en u₁, α₁, θ₁.
3. Para que haya solución distinta de la trivial (sin perturbación), **el determinante tiene que ser nulo**.
4. Al desarrollarlo sale **Aλ⁴ + Bλ³ + Cλ² + Dλ + E = 0** (cuártica de estabilidad).

```
| λ + CD     ½(CDα − CL)      CL/2        |
| CL         λ + ½CLα         −λ          |  = 0
| 0          Cmα + Cmα̇·λ      Cmθ̇·λ − hλ² |
```
Filas: X (fuerzas sobre la trayectoria), Z (normal) y M (cabeceo). Columnas: u, α, θ.

### D6. Aproximación del corto período (u = 0)
- La velocidad no llega a cambiar: se sacan la ecuación X y la columna de u, y queda el 2×2 de Z y M.
- **λ² + [CLα/2 − (Cmθ̇ + Cmα̇)/h]·λ − (Cmα + CLα·Cmθ̇/2)/h = 0**
- El coeficiente de λ (= −2σ) **tiene los amortiguamientos**; el término independiente (= ωn²) **tiene la rigidez**: resorte sobre masa, ωn² ≈ −Cmα/h.
- Da −2,91 ± 7,86i (igual que la cuártica completa).

### D7. Fugoide de Lanchester (α = cte)
- Se toman X y Z con α = 0 y sin momentos: **λ² + CD·λ + CL²/2 = 0**.
- ξ ≈ CL/√2  →  **T = 2πτ√2/CL = π√2·V/g = 58 s** (solo depende de V; usa τ/CL = V/2g).
- **ζ ≈ CD/(√2·CL) = 0,048** (depende de la eficiencia aerodinámica).

### D8. De λ a valores físicos (λ = σ ± iξ en t/τ)
- **T = 2πτ/ξ**   ·   **t½ = 0,693·τ/|σ|** (ln 0,5 = −0,693)   ·   **ζ = −σ/√(σ² + ξ²)**   ·   **ωn = |λ|/τ**
- Corto período: T = 3,52 s, t½ = 1,05 s, ζ = 0,347. Fugoide: T = 61 s, ζ = 0,041.

### D9. Routh y la estática
- Estable si **todos los coeficientes > 0** y **R = BCD − AD² − B²E > 0**. R = 0: oscilación neutra (frontera); R < 0: un par complejo con σ > 0.
- **E = −(CL²/2h)·Cmα**  →  E > 0 si y solo si Cmα < 0.
- En **N0**: Cmα = 0 → E = 0 → una raíz nula. Detrás de N0: raíz real positiva (divergencia). La estática es el límite de la dinámica.
- Con el avión: λ⁴ + 5,862λ³ + 70,674λ² + 3,770λ + 14,343 = 0, R ≈ 1055 > 0.

### D10. Mandos libres con V = cte
- u = 0 → se borra **la primera columna**; ΣFx = m·a = 0 → se borra **la primera fila**.
- Se pierde el término del peso (CL/2·θ): θ queda solo con sus derivadas y aparece **λ = 0** (indiferente en actitud), que se descarta.
- Los modos rápidos difieren menos del 0,2 % del sistema completo (séxtica).

### D11. Flotación
- Bastón suelto: Ch = Chα·α + Chδ·δ = 0  →  **δflot = −(Chα/Chδ)·α**.
- Con Chα y Chδ negativos, al subir α el elevador flota con el borde de fuga hacia arriba.

## Procedimientos

**Cómo se obtienen las derivativas**
1. Equilibrio previo: crucero (z, V, ρ, W) → CL de equilibrio y CD de la polar de Eiffel.
2. μ, τ y h. kyy por masas puntuales respecto del CG: kyy² = Σmᵢdᵢ²/Σmᵢ.
3. Cmα con N0 (Fase 2). Cmα̇ y Cmθ̇ con la cola (VH, lt, ηt, dε/dα).
4. Mandos libres: Cmδ (Fase 3), Cmδ̇ y Chδ̇ (curvas A, B, C, D del TR 709), Chα = Chαt·(1 − dε/dα), Chδ, Chθ̇ = Chαt·lt/(μc), h1, h2, l1 (me, Xe, ke).

**Cómo se obtienen las raíces y los modos**
1. Matriz 3×3 (fijos) o 4×4 (libres).
2. Determinante = 0 → cuártica (o séxtica).
3. Raíces.
4. Identificar los modos por |ξ|: fugoide cerca del origen, corto lejos, tercero muy lejos.
5. T, t½ y ζ con τ, y comparar con los límites de la cátedra.

**Cómo se obtienen las respuestas temporales**
1. Condiciones iniciales de la ráfaga: Δα₀ = arctan(20/128) = 8,88°, θ₀ = 0, u₀ = 0.
2. Superponer los términos e^(λt/τ).
3. α con el corto período, V con el fugoide, θ con los dos.

**Cómo se obtiene la nueva limitación del Xcg**
1. Barrer el Xcg con todo lo demás fijo (cambia sobre todo Cmα, y algo lt).
2. Graficar σ y T de cada modo en función del Xcg (curva de raíces).
3. Buscar dónde un modo sale de los límites dentro del rango de CG: el corto período pasa T = 5 s en **55,8 %** → nuevo límite trasero.
4. Verificar que la divergencia cae en N0 (71,5 %) y en N0' (68,8 %).

## Números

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
