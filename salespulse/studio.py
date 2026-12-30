"""Illustrative, motion-aware welcome artwork."""
from .theme import MARK

STUDIO_CSS = """<style>
[data-testid="stAppViewContainer"]{background:#211529;color:#ffe9da;--sp-ink:#ffe9da;--sp-muted:#ddbbc9;--sp-teal:#ffb476;--sp-blue:#ff986f;--sp-line:#ad698566}
[data-testid="stMainBlockContainer"]{max-width:1400px;padding-top:1.5rem}
[data-testid="stHeader"]{background:transparent}
.sp-top{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #ad698566;padding:4px 0 16px;margin-bottom:18px}
.sp-top .sp-brand{border:0;padding:0}.sp-top .sp-signature{border:0;margin:0;padding:0;color:#ddbbc9}
.sp-mark{background:linear-gradient(145deg,#f39258,#ad396d);box-shadow:0 5px 16px #e46e5360}
.sp-word,.sp-word span{color:#ffe9da}.sp-sub{color:#ddbbc9}
.sp-stage{position:relative;overflow:hidden;border:1px solid #f2a88480;border-radius:24px;background:linear-gradient(120deg,#f5a66b,#de707e 52%,#a44579);box-shadow:0 14px 40px #130a1e60,inset 0 1px #ffd8b7a0}
.sp-stage svg{display:block;width:100%;height:auto}
.sp-stage .float{animation:sp-drift 5s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.sp-stage .late{animation-delay:-2.5s}.sp-stage .stream{stroke-dasharray:5 9;animation:sp-flow 9s linear infinite}
.sp-stage .bar{animation:sp-rise 3.5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:bottom}
@keyframes sp-drift{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}
@keyframes sp-flow{to{stroke-dashoffset:-140}}
@keyframes sp-rise{from{transform:scaleY(.86)}to{transform:scaleY(1)}}
[data-testid="stFileUploader"]{padding:18px 22px;background:linear-gradient(120deg,#402339,#542b40);border:1px solid #a55d78;border-radius:18px;box-shadow:0 8px 24px #110b1d45}
[data-testid="stFileUploaderDropzone"]{background:#49283d!important;border:1.5px dashed #d38690!important;border-radius:14px!important;padding:20px!important}
[data-testid="stFileUploaderDropzone"] button{background:linear-gradient(120deg,#ffb66e,#ff916e)!important;color:#30172b!important;border:1px solid #ffbe86!important;border-radius:11px!important;padding:13px 26px!important;min-height:48px;font-weight:700!important;box-shadow:0 4px 14px #ee855644}
[data-testid="stFileUploaderDropzone"] button:hover{filter:brightness(1.08)}
[data-testid="stFileUploaderDropzone"] button:focus-visible{outline:3px solid #ffba7a;outline-offset:3px}
[data-testid="stFileUploader"] label{font-weight:700;color:#ffe9da}
[data-testid="stRadio"] [role="radiogroup"]{flex-wrap:wrap;gap:5px}
[data-testid="stRadio"] [role="radiogroup"] label{background:#48283d;border:1px solid #92536e;border-radius:9px;padding:7px 10px;color:#ffe9da}
[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked){background:#a64769;color:#fff0df;border-color:#ef947c}
[data-testid="stMetric"],[data-testid="stPlotlyChart"],[data-testid="stDataFrame"]{background:#43263b;border-color:#a568805c;color:#ffe9da;box-shadow:0 7px 20px #10091b30}
[data-testid="stMetricValue"],.sp-heading h1{color:#ffe9da}
[data-testid="stMetricLabel"],.sp-heading p,.sp-kicker{color:#ddbbc9}
.sp-context{background:#542c43;color:#ffe2ce}
@media(prefers-reduced-motion:reduce){.sp-stage *{animation:none!important}}
[data-testid="stAppViewContainer"]{background:#f7f9fd;color:#102b4b;--sp-ink:#102b4b;--sp-muted:#526781;--sp-teal:#0969da;--sp-blue:#1677ff;--sp-line:#cbdcf0}
.sp-top{border-color:#dce5f0;background:#fff;border-radius:14px;padding:12px 18px;margin-bottom:20px}
.sp-mark{background:linear-gradient(145deg,#168cff,#0055db);box-shadow:0 4px 12px #087dff44}
.sp-word,.sp-word span{color:#102b4b}.sp-sub,.sp-top .sp-signature{color:#526781}
.sp-stage{background:linear-gradient(180deg,#f7fbff 0%,#e4f1ff 42%,#1685ff 80%,#70baff 100%);border:1px solid #c3dcff;box-shadow:0 12px 34px #1769cc26,inset 0 1px white}
[data-testid="stFileUploader"]{background:#fff;border:1px solid #c5dbf8;box-shadow:0 8px 24px #1769cc18}
[data-testid="stFileUploaderDropzone"]{background:#edf5ff!important;border:2px dashed #75adf6!important;padding:24px!important}
[data-testid="stFileUploaderDropzone"] button{background:#0969ef!important;color:#fff!important;border-color:#0969ef!important;min-height:52px;padding:14px 30px!important;font-size:16px!important;box-shadow:0 5px 15px #087dff40}
[data-testid="stFileUploader"] label{color:#102b4b}
[data-testid="stRadio"] [role="radiogroup"] label{background:#fff;border-color:#cbdcf0;color:#24466e}
[data-testid="stRadio"] [role="radiogroup"] label:has(input:checked){background:#dcecff;color:#005ac8;border-color:#7eb5ff}
[data-testid="stMetric"],[data-testid="stPlotlyChart"],[data-testid="stDataFrame"]{background:#fff;border-color:#d6e5f6;color:#102b4b;box-shadow:0 7px 20px #1769cc12}
[data-testid="stMetricValue"],.sp-heading h1{color:#102b4b}
[data-testid="stMetricLabel"],.sp-heading p,.sp-kicker{color:#526781}
.sp-context{background:#e3efff;color:#1756a0}
[data-testid="stAppViewContainer"]{background:radial-gradient(ellipse at 76% 40%,#acd8ff 0%,#d5eaff 30%,transparent 65%),linear-gradient(145deg,#e6f2ff,#c5e1ff 62%,#91c6ff);background-attachment:fixed}
.sp-top{background:transparent;border-radius:0;padding:4px 0 16px;border-bottom:1px solid #8eb9e680;box-shadow:none}
.sp-stage{background:transparent;border:0;border-radius:0;box-shadow:none;overflow:visible}
.sp-stage svg{overflow:visible}
</style>"""
STUDIO = """<div class="sp-stage" role="img" aria-label="Illustration of raw data flowing into a visual analytics dashboard">
<svg viewBox="0 0 1000 410" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="glass" x2="1" y2="1"><stop stop-color="#d6e9ff" stop-opacity=".95"/><stop offset="1" stop-color="#bcdcff" stop-opacity=".8"/></linearGradient>
<linearGradient id="bars" x2="0" y2="1"><stop stop-color="#45a5ff"/><stop offset="1" stop-color="#0065e8"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#7b9fce" opacity=".16"/></pattern>
</defs>
<rect width="1000" height="410" fill="url(#grid)"/>
<g font-family="Segoe UI,Arial,sans-serif">
<text x="45" y="55" font-size="12" letter-spacing="3" fill="#0869d5" font-weight="700">ANALYTICS WORKSPACE</text>
<text x="45" y="107" font-size="42" letter-spacing="-2" fill="#102b4b" font-weight="700">Data in motion.</text>
<text x="45" y="147" font-size="42" letter-spacing="-2" fill="#102b4b" font-weight="700">Clarity out.</text>
<text x="46" y="179" font-size="15" fill="#526781">Explore, clean and visualize your data.</text>
<g fill="none" stroke="#1677ff" stroke-width="2" opacity=".65">
<path class="stream" d="M105 275C290 275 300 225 475 230"/>
<path class="stream" d="M170 348C320 348 345 270 475 265"/>
<path class="stream" d="M310 220C385 220 410 207 475 210"/>
</g>
<g class="float" fill="url(#glass)" stroke="#d6e9ff" stroke-width="2">
<rect x="48" y="233" width="128" height="52" rx="12"/><rect x="205" y="194" width="116" height="45" rx="10"/>
</g>
<g class="float late" fill="url(#glass)" stroke="#d6e9ff" stroke-width="2"><rect x="121" y="315" width="139" height="48" rx="11"/><rect x="328" y="279" width="91" height="39" rx="10"/></g>
<g font-size="13" font-weight="600" fill="#0969da"><text x="65" y="264">CSV · rows</text><text x="219" y="221">Revenue</text><text x="139" y="344">Excel · cells</text><text x="342" y="304">Fields</text></g>
<g class="float late">
<rect x="478" y="42" width="475" height="322" rx="20" fill="url(#glass)" stroke="#d6e9ff" stroke-width="3"/>
<text x="505" y="78" font-size="12" letter-spacing="2" font-weight="700" fill="#0969da">VISUAL PREVIEW</text>
<text x="505" y="112" font-size="23" font-weight="700" fill="#102b4b">Revenue distribution</text>
<g stroke="#89a9d1" opacity=".38"><path d="M505 151H924 M505 192H924 M505 233H924 M505 274H924 M505 315H924"/></g>
<g fill="url(#bars)">
<rect class="bar" x="520" y="244" width="32" height="71" rx="5"/><rect class="bar" x="569" y="213" width="32" height="102" rx="5" style="animation-delay:-.5s"/>
<rect class="bar" x="618" y="229" width="32" height="86" rx="5"/><rect class="bar" x="667" y="182" width="32" height="133" rx="5"/>
<rect class="bar" x="716" y="193" width="32" height="122" rx="5"/><rect class="bar" x="765" y="158" width="32" height="157" rx="5"/>
<rect class="bar" x="814" y="177" width="32" height="138" rx="5"/><rect class="bar" x="863" y="142" width="32" height="173" rx="5"/>
</g>
<text x="505" y="342" font-size="11" fill="#526781">Illustration · example chart</text>
</g></g></svg></div>"""




