# Fase 6: deducciones y procedimientos para el escrito

Números del informe G04 (Rev. 25/11). Las raíces λ están en unidades de t/τ; los períodos y tiempos, en segundos.

## Deducciones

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

## Procedimientos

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
