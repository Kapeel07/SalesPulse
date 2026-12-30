"""Shared visual language for the SalesPulse workspace."""
from html import escape

CSS = """<style>
:root{--sp-ink:#152b46;--sp-muted:#526b83;--sp-teal:#007e83;--sp-blue:#246bc5;--sp-line:rgba(100,145,178,.24)}
[data-testid="stAppViewContainer"]{background:radial-gradient(ellipse at 90% 0%,#d8f4ec 0%,transparent 38%),radial-gradient(ellipse at 0% 15%,#dbeaff 0%,transparent 42%),#f3f6fc;color:var(--sp-ink)}
[data-testid="stHeader"]{background:transparent}
[data-testid="stMainBlockContainer"]{max-width:1460px;padding-top:2rem;padding-bottom:3rem;min-width:0}
[data-testid="stSidebar"]{background:linear-gradient(160deg,rgba(255,255,255,.91),rgba(233,247,247,.82));border-right:1px solid var(--sp-line);backdrop-filter:blur(22px)}
.sp-brand{display:flex;align-items:center;gap:11px;padding:10px 0 17px;border-bottom:1px solid var(--sp-line)}
.sp-mark{width:38px;height:38px;display:grid;place-items:center;background:linear-gradient(145deg,#1269c5,#00a99d);border-radius:12px;box-shadow:0 5px 12px #147b9b30,inset 0 1px #ffffff70}
.sp-word{font:750 23px 'Segoe UI',sans-serif;letter-spacing:-1.2px;color:#15334f}.sp-word span{color:#007e83}
.sp-sub{font:600 10px 'Segoe UI',sans-serif;letter-spacing:1.6px;color:var(--sp-muted)}
.sp-heading{padding:8px 0 17px;border-bottom:1px solid var(--sp-line);margin-bottom:7px}
.sp-heading h1{font:730 clamp(28px,3.2vw,42px)/1.15 'Segoe UI',sans-serif;letter-spacing:-1.8px;margin:5px 0;color:var(--sp-ink)}
.sp-heading p{font:400 15px/1.5 'Segoe UI',sans-serif;color:var(--sp-muted);margin:4px 0}
.sp-kicker{font:700 11px 'Segoe UI',sans-serif;letter-spacing:1.7px;color:var(--sp-teal);text-transform:uppercase}
.sp-context{display:inline-block;padding:4px 10px;border:1px solid var(--sp-line);border-radius:7px;background:#ffffffa8;color:var(--sp-muted);font:600 12px 'Segoe UI',sans-serif;margin-top:7px}
.sp-signature{font:700 11px 'Segoe UI',sans-serif;letter-spacing:2px;color:#62788c;border-top:1px solid var(--sp-line);padding:12px 0;margin-top:14px}
[data-testid="stMetric"]{background:linear-gradient(135deg,#ffffffeb,#edf8f9bb);border:1px solid #ffffff;border-radius:14px;padding:16px 18px;box-shadow:0 7px 20px #244e7912,inset 0 1px #fff;transition:transform .18s ease}
[data-testid="stMetric"]:hover{transform:translateY(-2px)}
[data-testid="stMetricValue"]{color:var(--sp-ink);font-weight:750;letter-spacing:-1px}
[data-testid="stMetricLabel"]{color:var(--sp-muted);font-weight:600}
[data-testid="stPlotlyChart"],[data-testid="stDataFrame"],[data-testid="stFileUploader"]{background:#ffffffb8;border:1px solid #ffffff;border-radius:14px;padding:8px;box-shadow:0 6px 20px #244e7910;min-width:0}
[data-testid="stSidebar"] [role="radiogroup"]{gap:3px}
[data-testid="stSidebar"] [role="radiogroup"] label{padding:8px 10px;border-radius:9px;transition:background .16s ease;color:var(--sp-muted)}
[data-testid="stSidebar"] [role="radiogroup"] label>div:first-child{display:none}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:#d5efed;color:#006c70;box-shadow:inset 3px 0 #008b88;font-weight:700}
[data-testid="stSidebar"] [role="radiogroup"] label:hover{background:#dceef5}
[data-testid="stSidebar"] [role="radiogroup"] label:focus-within{outline:2px solid #246bc5;outline-offset:1px}
[data-testid="stMain"]:focus,.block-container:focus{outline:none}
@media(max-width:800px){[data-testid="stMainBlockContainer"]{padding-left:1rem;padding-right:1rem}.sp-heading h1{font-size:28px}}
@media(prefers-reduced-motion:reduce){*{transition-duration:.01ms!important;animation-duration:.01ms!important}}
</style>"""

MARK = '<svg width="26" height="26" viewBox="0 0 26 26" aria-hidden="true"><path d="M3 16h5l3-9 4 13 3-8h5" fill="none" stroke="white" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BRAND = f'<div class="sp-brand"><div class="sp-mark">{MARK}</div><div><div class="sp-word">Sales<span>Pulse</span></div><div class="sp-sub">ANALYTICS WORKSPACE</div></div></div>'

def heading(title, description, context=""):
    """Render a compact heading with escaped dataset context."""
    badge = f'<div class="sp-context">{escape(context)}</div>' if context else ""
    return f'<div class="sp-heading"><div class="sp-kicker">Workspace / {escape(title)}</div><h1>{escape(title)}</h1><p>{escape(description)}</p>{badge}</div>'
