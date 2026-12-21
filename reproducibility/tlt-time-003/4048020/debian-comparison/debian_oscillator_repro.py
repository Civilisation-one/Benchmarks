import math
# TLT-TIME-003A replication: velocity-Verlet, m=1, omega=1, x0=1, p0=0, t=100
def run(dt, steps):
    x, p = 1.0, 0.0
    H0 = 0.5*p*p + 0.5*x*x
    maxrel = 0.0; xmax = 0.0; pmax = 0.0
    for n in range(steps):
        p += -0.5*dt*x          # half kick
        x += dt*p               # drift
        p += -0.5*dt*x          # half kick
        H = 0.5*p*p + 0.5*x*x
        rel = abs(H-H0)/abs(H0)
        if rel > maxrel: maxrel = rel
        ae = abs(x - math.cos((n+1)*dt)); pe = abs(p + math.sin((n+1)*dt))
        if ae > xmax: xmax = ae
        if pe > pmax: pmax = pe
    return maxrel, xmax, pmax

for dt, steps in [(0.04,2500),(0.02,5000),(0.01,10000),(0.005,20000)]:
    rel, xmax, pmax = run(dt, steps)
    print(f"dt={dt:6} steps={steps:6} relE={rel:.16e} x_err={xmax:.16e} p_err={pmax:.16e}")
