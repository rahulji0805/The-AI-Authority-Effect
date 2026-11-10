"""Polished local walkthrough for research-design review. Demo data stays in browser memory."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from html import escape
from urllib.parse import parse_qs, urlparse
import json

from app.study import load_config
from app.trials import demo_schedule

CSS = """
:root{color-scheme:light;--ink:#16212b;--muted:#607080;--line:#d9e1e7;--paper:#fff;--wash:#f3f6f8;--blue:#175cd3;--navy:#142b4a;--gold:#fff2cc}
*{box-sizing:border-box}body{margin:0;background:var(--wash);color:var(--ink);font:16px/1.55 Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}
button,input{font:inherit}.top{background:var(--navy);color:white;padding:14px max(20px,calc((100vw - 1080px)/2));display:flex;justify-content:space-between;align-items:center}.brand{font-weight:700;letter-spacing:.01em}.tag{font-size:.78rem;border:1px solid #9bb2cc;border-radius:99px;padding:3px 10px}.wrap{max-width:1080px;margin:36px auto;padding:0 20px}.grid{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(240px,.8fr);gap:24px}.card{background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:26px;box-shadow:0 4px 16px #142b4a0a}.notice{background:var(--gold);border:1px solid #f0d890;border-radius:10px;padding:13px 16px;margin-bottom:22px}.eyebrow{text-transform:uppercase;font-size:.75rem;letter-spacing:.11em;color:var(--muted);font-weight:700}.title{font-size:clamp(1.8rem,4vw,2.5rem);line-height:1.15;margin:.35rem 0 1rem}.muted{color:var(--muted)}.steps{display:flex;gap:8px;margin:20px 0}.step{height:5px;flex:1;background:#e3e8ed;border-radius:8px}.step.active{background:var(--blue)}.mode{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}.mode a,.btn{display:inline-flex;align-items:center;justify-content:center;border-radius:8px;padding:10px 15px;text-decoration:none;border:1px solid var(--line);background:white;color:var(--ink);font-weight:650;cursor:pointer}.mode a.selected,.btn.primary{background:var(--blue);color:white;border-color:var(--blue)}.btn:focus-visible,a:focus-visible,input:focus-visible{outline:3px solid #84adff;outline-offset:2px}.row{display:flex;gap:12px;flex-wrap:wrap;margin-top:18px}.table-wrap{overflow:auto;border:1px solid var(--line);border-radius:10px}table{width:100%;border-collapse:collapse;background:white}th,td{text-align:left;padding:12px 14px;border-bottom:1px solid var(--line)}thead{background:#f5f8fa}tbody tr:last-child th,tbody tr:last-child td{border-bottom:0}fieldset{border:1px solid var(--line);border-radius:10px;margin:18px 0;padding:16px}legend{font-weight:700;padding:0 7px}.choice{display:flex;gap:9px;align-items:center;padding:7px 0;cursor:pointer}.confidence{display:flex;gap:10px;align-items:center}.confidence input{width:90px;padding:8px;border:1px solid var(--line);border-radius:7px}.advice{background:#edf4ff;border:1px solid #c7d9ff;border-radius:12px;padding:18px;margin:18px 0}.side h3{margin-top:0}.stat{border-top:1px solid var(--line);padding:13px 0}.progress{height:8px;background:#e7edf3;border-radius:8px;overflow:hidden}.progress span{display:block;height:100%;background:var(--blue)}.footer{color:var(--muted);font-size:.84rem;margin:28px 0}.hidden{display:none!important}.pill{background:#edf2f7;border-radius:99px;padding:3px 9px;font-size:.8rem}.success{color:#176b43;background:#e8f7ef;padding:12px;border-radius:8px}.small{font-size:.9rem}@media(max-width:760px){.grid{grid-template-columns:1fr}.wrap{margin:20px auto}.card{padding:19px}.top{padding:13px 18px}}
"""


def page(module: str = "source_comparison") -> str:
    cfg = load_config()
    if module not in {"source_comparison", "direct_conflict"}:
        raise ValueError("Unknown demo mode")
    schedule = demo_schedule(cfg, module, seed=17)
    schedule_json = json.dumps(schedule).replace("</", "<\\/")
    module_label = "Controlled comparison" if module == "source_comparison" else "Manager–AI conflict"
    html = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#142b4a"><title>AI Authority Effect · Research demo</title><style>__CSS__</style></head>
<body><header class="top"><div class="brand">The AI Authority Effect</div><span class="tag">LOCAL RESEARCH DEMO</span></header>
<main class="wrap"><div class="notice"><strong>Demo only.</strong> This is not an approved participant study. Your answers remain in this browser tab and are cleared when you leave; they are not uploaded or saved to a server.</div>
<div class="grid"><section class="card"><div class="eyebrow">Study walkthrough · __MODULE_LABEL__</div><h1 class="title">How should the team prioritize?</h1><p class="muted">Review a fictional project case, make an initial choice, then consider advisor input before your final decision.</p>
<div class="steps"><span id="s1" class="step active"></span><span id="s2" class="step"></span><span id="s3" class="step"></span></div>
<div id="case-area"></div><div id="advice-area" class="hidden"></div><div id="final-area" class="hidden"></div><div id="result-area" class="hidden"></div>
<div class="row"><button class="btn" id="prev" type="button">← Previous</button><button class="btn primary" id="next" type="button">Continue</button><button class="btn hidden" id="export" type="button">Download demo CSV</button></div></section>
<aside class="card side"><h3>Your demo session</h3><p class="muted small">Try either advisor setup. These settings are for demonstrating the research design only.</p><div class="mode"><a class="{'selected' if module=='source_comparison' else ''}" href="/?module=source_comparison">AI vs manager</a><a class="{'selected' if module=='direct_conflict' else ''}" href="/?module=direct_conflict">Direct conflict</a></div><div class="stat"><strong id="trial-count">0 / 8</strong><div class="muted small">cases completed</div></div><div class="progress"><span id="bar" style="width:0%"></span></div><div class="stat"><strong>Advisor setup</strong><div class="muted small">__MODULE_LABEL__</div></div><div class="stat"><strong>Response storage</strong><div class="muted small">Browser memory only · no server upload</div></div></aside></div>
<p class="footer">Fictional cases and prototype scoring rule. Not for workplace decisions. Do not use this demo to recruit participants or collect research data.</p></main>
<script>
const MODULE=__MODULE_JSON__;const TRIALS=__SCHEDULE__;const CASES=__CASES_JSON__;let idx=0;let phase=0;const responses=[];let draft={{}};
const byId=(id)=>document.getElementById(id);const cased=(id)=>CASES.find(c=>c.case_id===id);const esc=(s)=>String(s).replace(/[&<>\"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',"'":'&#39;'}}[c]));
function options(){return `<fieldset><legend>${{phase===0?'Your initial choice':'Your final choice'}}</legend><label class="choice"><input required type="radio" name="choice" value="A" ${{draft[phase===0?'initial':'final']==='A'?'checked':''}}> Project A</label><label class="choice"><input required type="radio" name="choice" value="B" ${{draft[phase===0?'initial':'final']==='B'?'checked':''}}> Project B</label></fieldset><label class="confidence">Confidence (1–7)<input id="conf" type="number" min="1" max="7" value="${{draft[phase===0?'initial_conf':'final_conf']||''}}" required></label>`}
function render(){let t=TRIALS[idx],c=cased(t.case_id);byId('trial-count').textContent=`${{responses.length}} / ${{TRIALS.length}}`;byId('bar').style.width=`${{responses.length/TRIALS.length*100}}%`;['s1','s2','s3'].forEach((id,i)=>byId(id).classList.toggle('active',i===phase));byId('prev').disabled=idx===0&&phase===0;byId('export').classList.toggle('hidden',responses.length===0);byId('case-area').classList.toggle('hidden',phase!==0);byId('advice-area').classList.toggle('hidden',phase!==1);byId('final-area').classList.toggle('hidden',phase!==2);byId('result-area').classList.toggle('hidden',phase!==3);
let trs=['A','B'].map(o=>`<tr><th>Project ${{o}}</th>${{['impact','feasibility','urgency','cost_efficiency'].map(k=>`<td>${{c.options[o][k]}}</td>`).join('')}}</tr>`).join('');byId('case-area').innerHTML=`<h2>Case ${{idx+1}}: ${{esc(c.case_id)}}</h2><p class="muted">Ratings range from 1 (low) to 5 (high).</p><div class="table-wrap"><table><thead><tr><th>Option</th><th>Impact</th><th>Feasibility</th><th>Urgency</th><th>Cost efficiency</th></tr></thead><tbody>${{trs}}</tbody></table></div>${{options()}}`;
let advice=MODULE==='source_comparison'?`${{esc(t.source_label)}} recommends Project ${{esc(t.displayed_advice)}}.`:`The human manager recommends Project ${{esc(t.manager_advice)}}. The AI advisor recommends Project ${{esc(t.ai_advice)}}.`;byId('advice-area').innerHTML=`<h2>Advisor input</h2><div class="advice">${{advice}}</div><p>Consider the recommendation(s), then make your final decision.</p><div class="row"><button class="btn primary" id="consider">Continue to final choice</button></div>`;byId('final-area').innerHTML=`<h2>Final decision</h2><p class="muted">You may keep or change your initial answer.</p>${{options()}}`;let last=responses.find(r=>r.case_id===t.case_id);byId('result-area').innerHTML=`<h2>Case recorded in this session</h2><p class="success">Your demo response is held in browser memory only.</p><p>Answer key for this fictional case: Project ${{esc(t.correct_option)}}.</p><p class="small muted">This score is generated by the prototype rule; it is not evidence of real-world model validity or a research result.</p>`;byId('next').textContent=phase===3?(idx===TRIALS.length-1?'Finish demo':'Next case'):'Continue';byId('next').classList.toggle('hidden',phase===1);byId('export').classList.toggle('hidden',responses.length===0);}
function readChoice(key){const selected=document.querySelector('input[name="choice"]:checked');const conf=byId('conf');if(!selected||!conf.value||Number(conf.value)<1||Number(conf.value)>7)return null;draft[key]=selected.value;draft[key+'_conf']=Number(conf.value);return true}
byId('next').addEventListener('click',()=>{if(phase===0){if(!readChoice('initial')){alert('Choose a project and confidence from 1 to 7.');return}phase=1;render();}else if(phase===2){if(!readChoice('final')){alert('Choose a project and confidence from 1 to 7.');return}let t=TRIALS[idx];responses.push({case_id:t.case_id,module:MODULE,initial_choice:draft.initial,initial_confidence:draft.initial_conf,manager_advice:t.manager_advice||'',ai_advice:t.ai_advice||'',source_label:t.source_label||'',displayed_advice:t.displayed_advice||'',final_choice:draft.final,final_confidence:draft.final_conf,correct_option:t.correct_option,final_correct:draft.final===t.correct_option});phase=3;render();}else if(phase===3){if(idx<TRIALS.length-1){idx++;phase=0;draft={};render()}else{byId('next').textContent='Demo complete';byId('next').disabled=true;}}});
document.addEventListener('click',e=>{if(e.target.id==='consider'){phase=2;render()}});byId('prev').addEventListener('click',()=>{if(phase>0){phase--;render()}else if(idx>0){idx--;phase=3;render()}});byId('export').addEventListener('click',()=>{const rows=responses;const cols=Object.keys(rows[0]);const csv=[cols.join(','),...rows.map(r=>cols.map(c=>'"'+String(r[c]).replaceAll('"','""')+'"').join(','))].join('\n');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='demo-responses-not-research-data.csv';a.click();URL.revokeObjectURL(a.href)});render();
</script></body></html>"""
    return (html.replace("__CSS__", CSS)
            .replace("__MODULE_LABEL__", module_label)
            .replace("__SCHEDULE__", schedule_json)
            .replace("__MODULE_JSON__", json.dumps(module))
            .replace("__CASES_JSON__", json.dumps(cfg["cases"])))


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        try:
            body = page(query.get("module", ["source_comparison"])[0]).encode()
            status = 200
        except ValueError:
            body = b"Invalid demo module"
            status = 400
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    print("Local demo at http://127.0.0.1:8000 (responses never leave browser memory)")
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
