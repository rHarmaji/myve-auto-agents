"""AGENT LEAD: mengatur & menghubungkan semua agent, retry, log, dan memori riwayat topik."""
import datetime, json, pathlib, sys, time, traceback
from agents import ideator, coder, animator, uploader

ROOT = pathlib.Path(__file__).parent
HIST = ROOT / "state" / "history.json"
LOG = ROOT / "state" / "run_log.txt"

def log(msg):
    line = f"[{datetime.datetime.utcnow():%Y-%m-%d %H:%M:%S}Z] {msg}"
    print(line, flush=True)
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a") as f: f.write(line + "\n")

def step(name, fn, ctx, tries=3, critical=True):
    for i in range(1, tries + 1):
        try:
            return fn(ctx)
        except Exception as e:
            log(f"{name} gagal percobaan {i}/{tries}: {e}")
            if i == tries:
                if critical: raise
                return ctx
            time.sleep(5 * i)

def main():
    HIST.parent.mkdir(exist_ok=True)
    history = json.loads(HIST.read_text()) if HIST.exists() else []
    ctx = {"history": history, "log": log, "stamp": f"{datetime.datetime.utcnow():%Y%m%d-%H%M%S}"}
    log("=== LEAD mulai ===")
    ctx = step("ideator", ideator.run, ctx)
    log(f"topik: {ctx['idea']['topic']}")
    ctx = step("coder", coder.run, ctx, tries=1, critical=False)   # gagal = pakai animasi default
    ctx = step("animator", animator.run, ctx, tries=2)
    ctx = step("uploader", uploader.run, ctx, tries=1)             # uploader punya retry sendiri
    history.append(ctx["idea"]["topic"])
    HIST.write_text(json.dumps(history[-300:], ensure_ascii=False, indent=1))
    log("=== LEAD selesai ===")

if __name__ == "__main__":
    try: main()
    except Exception:
        log("FATAL: " + traceback.format_exc()[-400:]); sys.exit(1)
