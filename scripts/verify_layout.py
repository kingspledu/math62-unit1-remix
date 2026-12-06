"""Automated A4 layout overflow check across all 28 textbook pages and 14 solution pages."""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

PROBE_JS = """<script>
window.addEventListener('load', () => {
  const res = [];
  document.querySelectorAll('.page').forEach(pg => {
    const id = pg.getAttribute('data-page');
    const ov = Math.round(pg.scrollHeight - pg.clientHeight);
    let colOv = 0;
    pg.querySelectorAll('.col-half').forEach(c => {
      const d = Math.round(c.scrollHeight - c.clientHeight);
      if (d > colOv) colOv = d;
    });
    if (ov > 2 || colOv > 2) res.push(`${id}(pageOv=${ov}px,colOv=${colOv}px)`);
  });
  const el = document.createElement('div');
  el.id = 'OVERFLOW_REPORT';
  el.textContent = res.length ? res.join(' | ') : 'ALL_CLEAN';
  document.body.appendChild(el);
});
</script>"""

for name in ["math62_unit1_textbook", "math62_unit1_solutions"]:
    src = (DIST / f"{name}.html").read_text(encoding="utf-8")
    tmp = DIST / f"_probe_{name}.html"
    tmp.write_text(src.replace("</body>", PROBE_JS + "</body>"), encoding="utf-8")
    out = subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--virtual-time-budget=3000", "--dump-dom", tmp.as_uri()],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    m = re.search(r'id="OVERFLOW_REPORT">(.*?)</div>', out.stdout, re.S)
    print(f"{name}: {m.group(1) if m else 'NO_REPORT'}")
    tmp.unlink(missing_ok=True)
