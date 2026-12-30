"""Welcome screen shown before a dataset is uploaded."""
from .theme import MARK

WELCOME_CSS = """<style>
.sp-welcome{background:#faf7f0;border:1px solid #e2dbcc;border-radius:22px;overflow:hidden;color:#263c36;box-shadow:0 12px 32px #4b493315}
.sp-welcome-hero{display:grid;grid-template-columns:1.1fr .9fr;align-items:center;gap:24px;padding:clamp(24px,4vw,56px);background:linear-gradient(115deg,#faf7f0,#eee9d9)}
.sp-welcome-kicker{font:700 11px 'Segoe UI',sans-serif;letter-spacing:2px;color:#53775e}
.sp-welcome-title{font:500 clamp(34px,4.5vw,68px)/1.02 Georgia,serif;letter-spacing:-.055em;margin:14px 0;color:#263c36}
.sp-welcome-copy{font:400 16px/1.6 'Segoe UI',sans-serif;color:#53665b;max-width:520px}
.sp-art{background:linear-gradient(145deg,#315b49,#172f27);border-radius:17px;padding:20px;box-shadow:0 12px 22px #243e3026}
.sp-art-label{font:600 10px 'Segoe UI',sans-serif;letter-spacing:1.8px;color:#d2e4c9;margin-bottom:12px}
.sp-art svg{display:block;width:100%;height:auto}
.sp-benefits{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid #ded7c8;background:#fffdf8}
.sp-benefit{padding:20px 24px;border-right:1px solid #e5dfd2}.sp-benefit:last-child{border:0}
.sp-num{font:700 11px 'Segoe UI',sans-serif;color:#638169;letter-spacing:1px}
.sp-benefit h3{font:650 17px 'Segoe UI',sans-serif;color:#263c36;margin:6px 0}
.sp-benefit p{font:400 13px/1.5 'Segoe UI',sans-serif;color:#59695f;margin:0}
@media(max-width:800px){.sp-welcome-hero,.sp-benefits{grid-template-columns:1fr}.sp-benefit{border-right:0;border-bottom:1px solid #e5dfd2}}
</style>"""

WELCOME = """<section class="sp-welcome">
<div class="sp-welcome-hero"><div>
<div class="sp-welcome-kicker">SALESPULSE / DATA WORKSPACE</div>
<div class="sp-welcome-title">Find the story in your data.</div>
<div class="sp-welcome-copy">Bring a CSV or Excel workbook into a focused workspace. Check its quality, explore patterns, and export a cleaned copy when you're ready.</div>
</div><div class="sp-art" aria-hidden="true">
<div class="sp-art-label">ANALYTICS WORKSPACE</div>
<svg viewBox="0 0 320 185" xmlns="http://www.w3.org/2000/svg">
<g stroke="#ffffff" opacity=".15"><path d="M12 38H308 M12 76H308 M12 114H308 M12 152H308"/></g>
<g fill="#9ec5a0"><rect x="20" y="105" width="22" height="54" rx="4"/><rect x="58" y="83" width="22" height="76" rx="4"/><rect x="96" y="94" width="22" height="65" rx="4"/><rect x="134" y="64" width="22" height="95" rx="4"/><rect x="172" y="72" width="22" height="87" rx="4"/><rect x="210" y="43" width="22" height="116" rx="4"/><rect x="248" y="53" width="22" height="106" rx="4"/><rect x="286" y="25" width="22" height="134" rx="4"/></g>
<path d="M12 169H308" stroke="#d2e4c9" opacity=".5"/>
</svg></div></div>
<div class="sp-benefits">
<div class="sp-benefit"><div class="sp-num">01 / REVIEW</div><h3>Know your data</h3><p>Inspect missing values, duplicates and column completeness.</p></div>
<div class="sp-benefit"><div class="sp-num">02 / EXPLORE</div><h3>See the patterns</h3><p>Build charts and review statistics and relevant business totals.</p></div>
<div class="sp-benefit"><div class="sp-num">03 / EXPORT</div><h3>Keep your results</h3><p>Preview cleaning changes and download your updated dataset.</p></div>
</div></section>"""
