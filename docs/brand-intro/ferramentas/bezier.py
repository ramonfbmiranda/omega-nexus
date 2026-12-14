# Ajuste de curvas Bézier cúbicas a pontos digitalizados (algoritmo de Schneider, Graphics Gems I)
import numpy as np
def bez(c, t):
    t = np.asarray(t)[:, None]; mt = 1 - t
    return mt**3*c[0] + 3*mt*mt*t*c[1] + 3*mt*t*t*c[2] + t**3*c[3]
def bez1(c, t):
    t = np.asarray(t)[:, None]; mt = 1 - t
    return 3*mt*mt*(c[1]-c[0]) + 6*mt*t*(c[2]-c[1]) + 3*t*t*(c[3]-c[2])
def bez2(c, t):
    t = np.asarray(t)[:, None]
    return 6*(1-t)*(c[2]-2*c[1]+c[0]) + 6*t*(c[3]-2*c[2]+c[1])
def chord(P):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    return d / d[-1]
def gen(P, u, t1, t2):
    A1 = (3*(1-u)**2*u)[:, None]*t1; A2 = (3*(1-u)*u**2)[:, None]*t2
    C = np.array([[(A1*A1).sum(), (A1*A2).sum()], [(A1*A2).sum(), (A2*A2).sum()]])
    tmp = P - bez(np.array([P[0], P[0], P[-1], P[-1]]), u)
    X = np.array([(A1*tmp).sum(), (A2*tmp).sum()])
    det = C[0, 0]*C[1, 1] - C[0, 1]*C[1, 0]
    seg = np.hypot(*(P[-1]-P[0]))
    if abs(det) > 1e-12:
        a1 = (X[0]*C[1, 1] - X[1]*C[0, 1]) / det; a2 = (C[0, 0]*X[1] - C[1, 0]*X[0]) / det
    else: a1 = a2 = seg/3
    if a1 < 1e-6*seg or a2 < 1e-6*seg: a1 = a2 = seg/3
    return np.array([P[0], P[0]+a1*t1, P[-1]+a2*t2, P[-1]])
def reparam(c, P, u):
    d = bez(c, u) - P; d1 = bez1(c, u); d2 = bez2(c, u)
    num = (d*d1).sum(1); den = (d1*d1).sum(1) + (d*d2).sum(1)
    un = u - np.where(np.abs(den) > 1e-12, num/den, 0)
    return np.clip(un, 0, 1)
def maxerr(c, P, u):
    e = np.hypot(*(bez(c, u) - P).T); i = int(np.argmax(e)); return e[i], i
def unit(v): return v/np.hypot(*v)
def fit(P, t1, t2, tol):
    if len(P) == 2:
        s = np.hypot(*(P[1]-P[0]))/3; return [np.array([P[0], P[0]+s*t1, P[1]+s*t2, P[1]])]
    u = chord(P); c = gen(P, u, t1, t2); e, i = maxerr(c, P, u)
    if e < tol: return [c]
    if e < tol*4:
        for _ in range(20):
            u = reparam(c, P, u); c = gen(P, u, t1, t2); e, i = maxerr(c, P, u)
            if e < tol: return [c]
    i = min(max(i, 2), len(P)-3)
    tc = unit(P[i-1] - P[i+1])
    return fit(P[:i+1], t1, tc, tol) + fit(P[i:], -tc, t2, tol)
def fit_open(P, tol, k=4):
    t1 = unit(P[min(k, len(P)-1)] - P[0]); t2 = unit(P[-1-min(k, len(P)-1)] - P[-1])
    return fit(P, t1, t2, tol)
