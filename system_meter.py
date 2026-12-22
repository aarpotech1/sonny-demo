"""system_meter.py — meters accordingly, through usage on the whole
system (the Captain's addition, 2026-12-21). One reading, whole
house: CPU usage overall and per core, the clock as the house
exposes it, RAM, and load — each drawn on the same segmented rail
as her peak meter. What the house hides, the meter names as hidden;
it never invents a needle."""

import psutil

def rail(pct, width=30):
    filled = int(round(max(0.0, min(100.0, pct)) / 100 * width))
    out = []
    for i in range(width):
        if i >= filled:
            out.append("·")
        elif i < width * 0.66:
            out.append("█")
        elif i < width * 0.85:
            out.append("▓")
        else:
            out.append("▒")
    return "".join(out)

def read():
    cpu = psutil.cpu_percent(interval=0.4)
    per = psutil.cpu_percent(interval=None, percpu=True)
    freq = psutil.cpu_freq()
    vm = psutil.virtual_memory()
    lines = ["WHOLE-SYSTEM METER"]
    lines.append(f"CPU      {rail(cpu)} {cpu:.1f}%")
    for i, p in enumerate(per):
        lines.append(f"  core{i}  {rail(p)} {p:.1f}%")
    if freq:
        lines.append(f"CLOCK    current {freq.current:.0f} MHz"
                     + (f" · min {freq.min:.0f} · max {freq.max:.0f}" if freq.max else ""))
    else:
        lines.append("CLOCK    hidden by this house — named, not invented")
    lines.append(f"RAM      {rail(vm.percent)} {vm.percent:.1f}% of {vm.total/1e9:.1f} GB")
    try:
        import os
        la = os.getloadavg()
        lines.append(f"LOAD     1m {la[0]:.2f} · 5m {la[1]:.2f} · 15m {la[2]:.2f}")
    except OSError:
        pass
    return "\n".join(lines)

if __name__ == "__main__":
    print(read())
