import re, subprocess, sys
from pathlib import Path

CLAVE = re.compile(r"AIza[0-9A-Za-z_-]{35}")
NOMBRE_PAT = r"KEY|TOKEN|SECRET|PASSWORD"
AS = re.compile(r"^\s*[A-Z_]*(" + NOMBRE_PAT + r")[A-Z_]*\s*=\s*(.+)$", re.IGNORECASE)
AS_PY = re.compile(r"^\s*[A-Z_]*(" + NOMBRE_PAT + r")[A-Z_]*\s*=\s*['\"](.+)['\"]$", re.IGNORECASE)

def ocultar(t): return t[:4] + "***"

def archivos():
    for r in Path(".").rglob("*"):
        if r.is_file() and not any(p.name.startswith(".") or p.name in ("venv", ".venv", "__pycache__") for p in r.parents):
            if r.name not in (".env",): yield r

def buscar():
    h = []
    for r in archivos():
        t = r.read_text(encoding="utf-8", errors="ignore")
        for n, l in enumerate(t.splitlines(), 1):
            for m in CLAVE.finditer(l): h.append(f"{r}:{n} {ocultar(m.group())}")
            regla = AS_PY if r.suffix == ".py" else AS
            for m in regla.finditer(l):
                if m.group(2).strip(): h.append(f"{r}:{n} valor {ocultar(m.group(2))}")
    return h

def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True)

def f1():
    h = buscar()
    return (False, f"{len(h)} hallazgos") if h else (True, "ningun valor secreto")
def f2(): return git("check-ignore", "-q", ".env").returncode == 0, ".env en .gitignore"
def f3(): return not git("ls-files", ".env").stdout.strip(), "git no sigue .env"
def f4():
    p = Path(".env.example")
    if not p.exists(): return False, "no existe"
    c = [l.partition("=")[0] for l in p.read_text("utf-8").splitlines() if re.search(NOMBRE_PAT, l.partition("=")[0], re.IGNORECASE) and l.partition("=")[2].strip()]
    return (False, f"con valor: {c}") if c else (True, ".env.example limpio")
def f5():
    if len(sys.argv) < 2: return True, "sin imagen"
    img = sys.argv[1]
    o1 = subprocess.run(["docker", "image", "inspect", "-f", "{{range .Config.Env}}{{println .}}{{end}}", img], capture_output=True, text=True).stdout
    o2 = subprocess.run(["docker", "history", "--no-trunc", "--format", "{{.CreatedBy}}", img], capture_output=True, text=True).stdout
    s = [ocultar(m.group(2)) for l in (o1+"\n"+o2).splitlines() for m in [AS.search(l)] if m and m.group(2).strip()]
    return (False, f"{len(s)} valores") if s else (True, "imagen limpia")

C = [("SEC-1", "archivos sin secretos", f1), ("SEC-2", ".env ignorado por git", f2), ("SEC-3", ".env fuera del repositorio", f3), ("SEC-4", ".env.example sin secretos", f4), ("SEC-5", "imagen sin secretos", f5)]
def run():
    o_tot = 0
    for i, d, p in C:
        o, e = p()
        print(f"{'PASA ' if o else 'FALLA'} {i} {d} -> {e}")
        if o: o_tot += 1
    print(f"\n{o_tot} de {len(C)} comprobaciones cumplidas")
    return o_tot == len(C)
if __name__ == "__main__": sys.exit(0 if run() else 1)
