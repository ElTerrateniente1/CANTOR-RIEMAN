#!/usr/bin/env python3
"""Verificación por computadora de las respuestas finitas de los talleres.

Talleres (Universidad de Panamá, FACINET, Topología):
  * «Taller 2» (Módulo 2): partes I, II, III y IV.
  * «Taller de axiomas de separación».

El script recalcula, para cada espacio topológico finito de los talleres, los
cerrados, derivados, clausuras, interiores, fronteras, exteriores, topologías
relativas, sistemas de vecindades, funciones continuas/abiertas/cerradas,
homeomorfismos y el retículo de las 29 topologías de un conjunto de tres puntos.
Sirve para que el estudiante compruebe sus propias soluciones: cada respuesta de
la guía (capítulos 12 a 15) coincide con la salida de este programa.

Uso:  python3 guia/verificar_talleres.py
"""
from __future__ import annotations

from itertools import chain, combinations, permutations

# ---------------------------------------------------------------- utilidades


def F(*xs) -> frozenset:
    return frozenset(xs)


def partes(X):
    X = sorted(X, key=str)
    return [frozenset(c) for c in chain.from_iterable(combinations(X, r) for r in range(len(X) + 1))]


def fmt(A) -> str:
    if isinstance(A, (set, frozenset)):
        if not A:
            return "∅"
        return "{" + ", ".join(str(x) for x in sorted(A, key=str)) + "}"
    return str(A)


def fmt_familia(fam) -> str:
    return "{" + ", ".join(fmt(A) for A in sorted(fam, key=lambda s: (len(s), sorted(map(str, s))))) + "}"


def fallos_topologia(X, tau):
    """Devuelve la lista de axiomas que fallan (vacía si tau es topología)."""
    X = frozenset(X)
    fallos = []
    if X not in tau:
        fallos.append("falta X")
    if frozenset() not in tau:
        fallos.append("falta ∅")
    for A, B in combinations(tau, 2):
        if A | B not in tau:
            fallos.append(f"{fmt(A)} ∪ {fmt(B)} = {fmt(A | B)} no está")
        if A & B not in tau:
            fallos.append(f"{fmt(A)} ∩ {fmt(B)} = {fmt(A & B)} no está")
    return fallos


def es_topologia(X, tau) -> bool:
    return not fallos_topologia(X, tau)


def cerrados(X, tau):
    X = frozenset(X)
    return {X - A for A in tau}


def abierto_minimal(X, tau, x):
    U = frozenset(X)
    for A in tau:
        if x in A:
            U &= A
    return U


def clausura(X, tau, A):
    C = frozenset(X)
    for K in cerrados(X, tau):
        if A <= K:
            C &= K
    return C


def interior(X, tau, A):
    I = frozenset()
    for U in tau:
        if U <= A:
            I |= U
    return I


def derivado(X, tau, A):
    return frozenset(x for x in X if all((U & (A - {x})) for U in tau if x in U))


def frontera(X, tau, A):
    return clausura(X, tau, A) - interior(X, tau, A)


def exterior(X, tau, A):
    return interior(X, tau, frozenset(X) - A)


def relativa(tau, H):
    return {U & H for U in tau}


def vecindades(X, tau, x):
    U = abierto_minimal(X, tau, x)
    return [N for N in partes(X) if U <= N]


def generada(X, subbase):
    """Topología generada por una subbase: intersecciones finitas y luego uniones."""
    X = frozenset(X)
    base = {X}
    for r in range(1, len(subbase) + 1):
        for c in combinations(subbase, r):
            I = X
            for S in c:
                I &= S
            base.add(I)
    # Uniones: se cierra el conjunto bajo uniones de dos en dos (basta en lo finito).
    tau = set(base) | {frozenset()}
    cambio = True
    while cambio:
        nuevos = {A | B for A in tau for B in tau} - tau
        tau |= nuevos
        cambio = bool(nuevos)
    return tau


def continua(fun, tauX, tauY):
    return all(frozenset(x for x in fun if fun[x] in V) in tauX for V in tauY)


def preimagenes_malas(fun, tauX, tauY):
    return [(V, frozenset(x for x in fun if fun[x] in V)) for V in tauY
            if frozenset(x for x in fun if fun[x] in V) not in tauX]


def abierta(fun, tauX, tauY):
    return all(frozenset(fun[x] for x in U) in tauY for U in tauX)


def cerrada(fun, X, tauX, Y, tauY):
    cY = cerrados(Y, tauY)
    return all(frozenset(fun[x] for x in K) in cY for K in cerrados(X, tauX))


def continua_en(fun, X, tauX, tauY, x):
    U = abierto_minimal(X, tauX, x)
    return all(frozenset(fun[u] for u in U) <= V for V in tauY if fun[x] in V)


def homeomorfismos(X, tauX, Y, tauY):
    X, Y = sorted(X, key=str), sorted(Y, key=str)
    if len(X) != len(Y) or len(tauX) != len(tauY):
        return []
    res = []
    for imagen in permutations(Y):
        h = dict(zip(X, imagen))
        if {frozenset(h[x] for x in U) for U in tauX} == set(tauY):
            res.append(h)
    return res


# ------------------------------------------------------------ propiedades T


def T0(X, tau):
    return all(abierto_minimal(X, tau, x) != abierto_minimal(X, tau, y) for x, y in combinations(X, 2))


def T1(X, tau):
    return all(abierto_minimal(X, tau, x) == {x} for x in X)


def T2(X, tau):
    return all(any(x in U and y in V and not (U & V) for U in tau for V in tau) for x, y in combinations(X, 2))


def regular(X, tau):  # sin exigir T1 (convención del curso)
    for K in cerrados(X, tau):
        for x in set(X) - K:
            if not any(x in U and K <= V and not (U & V) for U in tau for V in tau):
                return False
    return True


def normal(X, tau):  # sin exigir T1 (convención del curso)
    cs = list(cerrados(X, tau))
    for A, B in combinations(cs, 2):
        if A & B:
            continue
        if not any(A <= U and B <= V and not (U & V) for U in tau for V in tau):
            return False
    return True


def informe_espacio(nombre, X, tau, extra):
    print(f"\n=== {nombre} ===")
    f = fallos_topologia(X, tau)
    if f:
        print("NO es topología:", "; ".join(f[:4]))
        return
    print("Es topología. Abiertos:", fmt_familia(tau))
    print("Cerrados (co τ):", fmt_familia(cerrados(X, tau)))
    print("Abiertos minimales:", ", ".join(f"U_{x}={fmt(abierto_minimal(X, tau, x))}" for x in sorted(X, key=str)))
    extra(X, tau)


# ------------------------------------------------------------------- talleres


def parte_I():
    X = F("a", "b", "c", "d", "e")
    taus = {
        "τ1": {X, F(), F("a"), F("c", "d"), F("a", "c", "d"), F("b", "c", "d", "e")},
        "τ2": {X, F(), F("a"), F("c", "d"), F("a", "c", "d"), F("b", "c", "d")},
        "τ3": {X, F(), F("a"), F("c", "d"), F("a", "c", "d"), F("a", "b", "d", "e")},
        "τ4": {X, F(), F("a"), F("b", "e"), F("a", "b", "e"), F("b", "c", "d", "e")},
    }

    def extra(X, tau):
        G, H, J = F("b", "e"), F("a", "c", "d"), F("a", "b", "c")
        print("b) G' =", fmt(derivado(X, tau, G)))
        for A in (F("a"), F("b"), F("c", "d")):
            print(f"c) clausura de {fmt(A)} =", fmt(clausura(X, tau, A)))
        print("d) τ_H =", fmt_familia(relativa(tau, H)))
        print("e) abiertos densos:", fmt_familia({U for U in tau if clausura(X, tau, U) == X}))
        for x in ("c", "e"):
            print(f"f) N_{x} ({len(vecindades(X, tau, x))} conjuntos) =", fmt_familia(vecindades(X, tau, x)))
        print("g) interior de J =", fmt(interior(X, tau, J)))
        print("h) frontera de J =", fmt(frontera(X, tau, J)), "| clausura =", fmt(clausura(X, tau, J)),
              "| exterior =", fmt(exterior(X, tau, J)))

    for n, t in taus.items():
        informe_espacio(f"Parte I, {n}", X, t, extra)


def parte_II():
    X = F(1, 2, 3, 4, 6)
    taus = {
        "τ1 (literal, con '{,2}' omitido)": {X, F(), F(1), F(1, 2), F(2, 6), F(1, 6), F(1, 2, 6), F(6)},
        "τ1 (leyendo '{,2}' como {2})": {X, F(), F(1), F(1, 2), F(2, 6), F(1, 6), F(2), F(1, 2, 6), F(6)},
        "τ2": {X, F(), F(2), F(3), F(2, 3), F(2, 4, 6), F(2, 3, 4, 6)},
    }

    def extra(X, tau):
        L, M, P = F(1, 4), F(2, 6), F(1, 3, 4, 6)
        print("b) L' =", fmt(derivado(X, tau, L)), "  M' =", fmt(derivado(X, tau, M)))
        for A in (F(1), F(1, 3), F(2, 6)):
            print(f"c) clausura de {fmt(A)} =", fmt(clausura(X, tau, A)))
        print("d) τ_P =", fmt_familia(relativa(tau, P)))
        for x in (1, 4, 6):
            print(f"e) N_{x}: {len(vecindades(X, tau, x))} conjuntos; abierto minimal {fmt(abierto_minimal(X, tau, x))}")
        print("f) interior de P =", fmt(interior(X, tau, P)))
        LM = L | M
        print("g) L∪M =", fmt(LM), " frontera =", fmt(frontera(X, tau, LM)), "| clausura =",
              fmt(clausura(X, tau, LM)), "| interior =", fmt(interior(X, tau, LM)),
              "| exterior =", fmt(exterior(X, tau, LM)))

    for n, t in taus.items():
        informe_espacio(f"Parte II, {n}", X, t, extra)


def topologias(X):
    X = frozenset(X)
    propios = [A for A in partes(X) if A and A != X]
    res = []
    for r in range(len(propios) + 1):
        for c in combinations(propios, r):
            t = {frozenset(), X, *c}
            if es_topologia(X, t):
                res.append(t)
    return res


def parte_III():
    print("\n=== Parte III ===")
    for X, k in ((F(2, 4, 6), 4), (F(1, 2, 3, 4), 4), (F(2, 4, 5, 6), 5)):
        ts = [t for t in topologias(X) if len(t) == k]
        print(f"Topologías de {k} elementos sobre {fmt(X)}: {len(ts)}")
    X = F("a", "b", "c")
    ts = topologias(X)
    print(f"III.4: hay {len(ts)} topologías sobre {fmt(X)}")
    comparables = sum(1 for s, t in combinations(ts, 2) if s <= t or t <= s)
    print(f"  pares comparables: {comparables} de {len(ts) * (len(ts) - 1) // 2}")
    # III.5
    X = F(*"abcdef")
    t = {X, F(), F("a"), F("c", "d"), F("a", "c", "d"), F("b", "c", "d", "e", "f")}
    print("III.5 es topología:", es_topologia(X, t))
    # III.8 y III.9
    X = F(*"abcde")
    for nombre, sub in (("III.8", [F("a", "b", "c"), F("c", "d"), F("d", "e")]),
                        ("III.9", [F("a"), F("a", "b", "c"), F("c", "d")])):
        g = generada(X, sub)
        print(f"{nombre}: topología generada ({len(g)} abiertos) =", fmt_familia(g), "| ¿topología?", es_topologia(X, g))
    # III.10: dos subbases de la discreta
    disc = set(partes(X))
    for nombre, sub in (("singuletes", [F(x) for x in X]), ("complementos de singuletes", [X - {x} for x in X])):
        print(f"III.10 subbase de {nombre} genera la discreta:", generada(X, sub) == disc)
    # III.13: {X, ∅, A, B} sobre un conjunto de 4 puntos, caracterización
    X = F(1, 2, 3, 4)
    ok = True
    for A in partes(X):
        for B in partes(X):
            t = {X, F(), A, B}
            pred = (A <= B or B <= A) or (not (A & B) and (A | B) == X)
            ok &= es_topologia(X, t) == pred
    print("III.13 caracterización (A⊆B, B⊆A, o bien A∩B=∅ y A∪B=X) verificada en X={1,2,3,4}:", ok)


def parte_IV():
    print("\n=== Parte IV ===")
    X = F(*"abcd")
    tau = {X, F(), F("a"), F("b"), F("a", "b"), F("b", "c", "d")}
    f = {"a": "b", "b": "d", "c": "b", "d": "c"}
    print("IV.1 τ es topología:", es_topologia(X, tau))
    print("IV.1 f continua:", continua(f, tau, tau), "; preimágenes no abiertas:",
          [(fmt(V), fmt(P)) for V, P in preimagenes_malas(f, tau, tau)])
    for x in "abcd":
        print(f"   ¿continua en {x}?", continua_en(f, X, tau, tau, x))
    # IV.3
    X = F(1, 2, 3, 4)
    Y = F(*"abcd")
    t1 = {X, F(), F(2), F(2, 3), F(2, 3, 4), F(3), F(2, 4), F(1, 2, 4), F(1, 2, 3)}
    print("IV.3 τ1 tal como está escrita:", "topología" if es_topologia(X, t1) else "NO es topología: " + "; ".join(fallos_topologia(X, t1)))
    t1c = t1 | {F(1, 2)}
    print("IV.3 τ1 ∪ {{1,2}} es topología:", es_topologia(X, t1c))
    t2 = {Y, F(), F("c"), F("c", "d"), F("a", "b", "c")}
    print("IV.3 τ2 es topología:", es_topologia(Y, t2))
    funcs = {
        "f": ({1: "a", 2: "a", 3: "d", 4: "c"}, X, Y),
        "g": ({1: "b", 2: "c", 3: "c", 4: "d"}, X, Y),
        "h": ({"a": 2, "b": 3, "c": 4, "d": 1}, Y, X),
        "k": ({"a": 2, "b": 4, "c": 3, "d": 3}, Y, X),
    }
    for etiqueta, T1x in (("τ1 corregida", t1c), ("τ1 literal", t1)):
        print(f"  -- con {etiqueta}")
        for n, (fun, A, B) in funcs.items():
            tA = T1x if A == X else t2
            tB = T1x if B == X else t2
            print(f"  {n}: continua={continua(fun, tA, tB)}, abierta={abierta(fun, tA, tB)}, "
                  f"cerrada={cerrada(fun, A, tA, B, tB)}; preimágenes malas:",
                  [(fmt(V), fmt(P)) for V, P in preimagenes_malas(fun, tA, tB)])
    print("IV.3 b) homeomorfismos X→Y:", len(homeomorfismos(X, t1c, Y, t2)), "(|τ1|=", len(t1c), ", |τ2|=", len(t2), ")")
    # IV.4
    X = F(*"abcde")
    Y = F(*"vwxyz")
    Z = F(1, 2, 3, 4, 5)
    tX = {X, F(), F("a"), F("c", "d"), F("a", "c", "d"), F("b", "c", "d", "e")}
    tY = {Y, F(), F("v"), F("w", "z"), F("v", "w", "z"), F("w", "x", "y", "z")}
    tZ = {Z, F(), F(1), F(1, 2), F(1, 3, 4), F(1, 2, 3, 4), F(1, 2, 5)}
    for n, (A, tA) in {"X": (X, tX), "Y": (Y, tY), "Z": (Z, tZ)}.items():
        print(f"IV.4 τ en {n} es topología:", es_topologia(A, tA), f"({len(tA)} abiertos)")
    esp = {"X": (X, tX), "Y": (Y, tY), "Z": (Z, tZ)}
    for a, b in (("X", "X"), ("X", "Y"), ("Y", "Z"), ("Z", "X"), ("Z", "Z")):
        hs = homeomorfismos(*esp[a], *esp[b])
        print(f"IV.4 {a} ≅ {b}: {bool(hs)} ({len(hs)} homeomorfismos)", ("ej. " + str(hs[0])) if hs else "")


def taller_separacion():
    print("\n=== Taller de axiomas de separación (comprobaciones finitas) ===")
    S = F("a", "b")
    sier = {S, F(), F("a")}
    ind = {S, F()}
    print("Sierpiński: T0", T0(S, sier), "T1", T1(S, sier), "regular", regular(S, sier), "normal", normal(S, sier))
    print("Indiscreto de 2 puntos: T0", T0(S, ind), "T1", T1(S, ind), "regular", regular(S, ind), "normal", normal(S, ind))
    X = F(1, 2, 3)
    t = {X, F(), F(1), F(2)}
    print("Ej. 4: {X,∅,{1},{2}} es topología:", es_topologia(X, t), fallos_topologia(X, t))
    # Todas las topologías de 3 puntos: ¿alguna T4 que no sea T3? (no debe haber)
    for t in topologias(X):
        t4 = normal(X, t) and T1(X, t)
        t3 = regular(X, t) and T1(X, t)
        assert not (t4 and not t3)
    print("En las 29 topologías de 3 puntos: T4 ⇒ T3 comprobado.")
    cuenta = sum(1 for t in topologias(X) if normal(X, t) and not regular(X, t))
    print(f"Topologías de 3 puntos normales y no regulares: {cuenta}")
    cuenta = sum(1 for t in topologias(X) if regular(X, t) and not T1(X, t))
    print(f"Topologías de 3 puntos regulares y no T1: {cuenta}")
    # Práctica 3 del capítulo 15: topologías T0 de 3 puntos y cuáles son normales.
    t0 = [t for t in topologias(X) if T0(X, t)]
    t0n = [t for t in t0 if normal(X, t)]
    print(f"Topologías T0 de 3 puntos: {len(t0)}; de ellas normales: {len(t0n)}")
    for t in t0:
        print("  ", fmt_familia(t), "normal" if normal(X, t) else "NO normal")

    # Comprobaciones citadas en el solucionario (guia/Solucionario_Taller_Axiomas_de_separacion.pdf)
    print("\n--- Solucionario: comprobaciones en todas las topologías de 1 a 4 puntos ---")
    cuenta = sum(1 for t in topologias(X) if T0(X, t) and not T1(X, t))
    print(f"Ej. 1: topologías de 3 puntos T0 y no T1: {cuenta}")
    disc = set(partes(X))
    print("Ej. 2: discreta T1:", T1(X, disc), "| indiscreta T1:", T1(X, {X, F()}),
          "| punto particular 1 T1:", T1(X, {F()} | {A for A in partes(X) if 1 in A}))
    ok4 = ok_t0 = ok_t2 = ok_t4 = True
    for n in range(1, 5):
        Y = frozenset(range(1, n + 1))
        for A in partes(Y):
            for B in partes(Y):
                if A & B:
                    continue
                pred = (A | B) == Y or not A or not B
                ok4 &= es_topologia(Y, {Y, F(), A, B}) == pred
        for t in topologias(Y):
            if regular(Y, t) and T0(Y, t):
                ok_t0 &= T2(Y, t)
            if T2(Y, t):
                ok_t2 &= t == set(partes(Y))
            if normal(Y, t) and T1(Y, t):
                ok_t4 &= regular(Y, t)
    print("Ej. 4: con A∩B=∅, {X,∅,A,B} es topología ⇔ A∪B=X o A=∅ o B=∅:", ok4)
    print("Ej. 5: normal + T1 ⇒ regular:", ok_t4)
    print("Ej. 6: todo espacio finito T2 es discreto:", ok_t2)
    print("Ej. 7: regular + T0 ⇒ T2:", ok_t0)


if __name__ == "__main__":
    parte_I()
    parte_II()
    parte_III()
    parte_IV()
    taller_separacion()
