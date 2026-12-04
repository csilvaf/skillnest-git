import json, subprocess, sys, httpx2
from casos import CASOS, ejecutar_caso

def c(*a):
    r = subprocess.run(["docker", "compose", *a], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()
def err(t):
    l = [x for x in t.splitlines() if x.strip()]
    return l[-1][:150] if l else "error"

def f1():
    rc, t = c("config", "--quiet")
    return (True, "valido") if rc == 0 else (False, err(t))
def f2():
    rc, t = c("up", "-d", "--build", "--wait")
    return (True, "arrancan") if rc == 0 else (False, err(t))
def f3():
    _, t = c("ps", "--format", "json")
    try:
        f = [json.loads(x) for x in t.splitlines() if x.strip()]
        s = {x["Service"]: x.get("Health", x.get("State")) for x in f}
        return bool(s) and set(s.values()) == {"healthy"}, str(s)
    except Exception as e: return False, str(e)
def f4():
    try:
        r = httpx2.get("http://127.0.0.1:8000/salud", timeout=5)
        return r.status_code == 200, r.text
    except Exception as e: return False, str(e)
def f5():
    try:
        r = httpx2.get("http://127.0.0.1:8080/preguntar", params={"texto": "test"}, timeout=5)
        return r.status_code == 200 and "fuentes" in r.text, r.text[:60]
    except Exception as e: return False, str(e)
def f6():
    try:
        with httpx2.Client(base_url="http://127.0.0.1:8000", timeout=10) as cl:
            res = [ejecutar_caso(cl, x) for x in CASOS]
        b = sum(1 for o,_,_ in res if o)
        return b == len(CASOS), f"{b} de {len(CASOS)}"
    except Exception as e: return False, str(e)
def f7():
    c("down")
    _, t = c("ps", "-q")
    return t == "", "limpio"

C = [("STK-1", "config", f1), ("STK-2", "arranca", f2), ("STK-3", "salud", f3), ("STK-4", "api", f4), ("STK-5", "interfaz", f5), ("STK-6", "casos", f6), ("STK-7", "baja", f7)]
def run():
    o_tot = 0
    try:
        for i, d, p in C:
            o, e = p()
            print(f"{'PASA ' if o else 'FALLA'} {i} {d} -> {e}")
            if o: o_tot += 1
    finally: c("down")
    print(f"\n{o_tot} de {len(C)} comprobaciones cumplidas")
    return o_tot == len(C)
if __name__ == "__main__": sys.exit(0 if run() else 1)
