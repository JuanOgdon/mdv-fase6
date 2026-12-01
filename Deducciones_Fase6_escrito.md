# Fase 6: deducciones y procedimientos para el escrito

Números del informe G04 (Rev. 25/11). Las raíces λ están en unidades de t/τ; los períodos y tiempos, en segundos.

## Deducciones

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
