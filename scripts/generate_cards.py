# Run from the repo root: python scripts/generate_cards.py
# Redraws every card except the header. Logos in icons.json are from Simple Icons (CC0).
import json
T={'light':('#1F2328','#59636E','#D1D9E0','#5B45E0','#F1EFFF'),'dark':('#F0F6FC','#9198A1','#3D444D','#A597FF','#1C1840')}
I=json.load(open('scripts/icons.json'))
def tx(x,y,s,c,z=13,w=400,a='start'):return f'<text x="{x}" y="{y}" fill="{c}" font-size="{z}" font-weight="{w}" text-anchor="{a}">{s}</text>'
def save(n,h,f):
    for k,c in T.items():
        t,m,b,a,s=c
        open(f'assets/{n}-{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="418" height="{h}" viewBox="0 0 418 {h}" font-family="-apple-system,\'Segoe UI\',Helvetica,Arial,sans-serif"><rect x=".5" y=".5" width="417" height="{h-1}" rx="14" fill="none" stroke="{b}"/>{f(*c)}</svg>')
def flow(n,name,sub,tag,steps,foot):
    def f(t,m,b,a,s):
        o=tx(20,34,name,a,19,700)+tx(398,34,tag,m,12,400,'end')+tx(20,58,sub,t)
        for i,l in enumerate(steps):
            x=20+i*97
            o+=f'<rect x="{x}" y="80" width="86" height="42" rx="9" fill="{s}" stroke="{a}" stroke-opacity=".5"/>'+tx(x+43,105,l,t,11,600,'middle')
            if i<3:o+=f'<path d="M{x+86} 101h11" stroke="{a}" stroke-width="2" stroke-dasharray="3 2"><animate attributeName="stroke-dashoffset" from="10" to="0" dur="1s" repeatCount="indefinite"/></path>'
        return o+f'<path d="M20 142h378" stroke="{b}"/>'+tx(20,164,foot,m,12)
    save(n,180,f)
flow('finvoice','FinVoice','AI finance operations assistant','Agentic AI',['Request','Agents','Approval','Action'],'LangGraph · FastAPI · Next.js · LiveKit')
flow('agentbench','AgentBench','220 reproducible tasks for AI agents','LLM evals',['Task','Agent run','Scoring','Regression'],'LangGraph · LiteLLM · PostgreSQL · Redis')
flow('taskflow','TaskFlow','Fault-tolerant job queue, 82 tests passing','Distributed',['API','Postgres','Redis','Workers'],'FastAPI · Redis Streams · Prometheus')
flow('adwise','AdWise','Marketing intelligence from campaign CSVs','ML',['CSV','Analytics','Forecast','Budget'],'XGBoost · SciPy · LangGraph · Next.js')
def exp(t,m,b,a,s):
    o=f'<path d="M30 34V232" stroke="{a}" stroke-width="2" stroke-dasharray="2 3"/>'
    for i,(h,d,w) in enumerate([('Oracle','SDE intern, AI agent automation','May–Jun 2026'),('Founder, EmployU','Student employment startup idea','2025'),('Noobathon runner-up','Web hackathon, Technozion','2024'),('NIT Warangal','B.Tech CSE, CGPA 8.17','2023–now')]):
        y=38+i*64
        o+=f'<circle cx="30" cy="{y}" r="6" fill="{a}"/>'+tx(50,y+4,h,t,14,700)+tx(398,y+4,w,m,12,400,'end')+tx(50,y+22,d,m,12)
    return o
save('experience',274,exp)
def hon(t,m,b,a,s):
    o=tx(20,34,'All India Ranks',a,17,700)
    for r in range(6):
        for c in range(30):o+=f'<circle cx="{24+c*12.7:.0f}" cy="{58+r*12}" r="2" fill="{b}"/>'
    o+=f'<circle cx="303" cy="82" r="5" fill="{a}"/><circle cx="303" cy="82" r="10" fill="none" stroke="{a}"><animate attributeName="r" values="7;14;7" dur="2.5s" repeatCount="indefinite"/></circle>'
    return o+tx(20,160,'JEE Main 2023',t,14,700)+tx(398,160,'1879',a,22,800,'end')+f'<path d="M20 176h378" stroke="{b}"/>'+tx(20,201,'JEE Advanced 2023',t,14,700)+tx(398,201,'4808',a,22,800,'end')
def hon2(t,m,b,a,s):
    return hon(t,m,b,a,s)+f'<rect x="20" y="218" width="378" height="42" rx="10" fill="{s}" stroke="{a}"/>'+tx(34,244,'★ Winner, Avinya',a,15,800)+tx(384,244,'March 2025',m,12,400,'end')
save('honors',274,hon2)
def stack(n,title,items):
    def f(t,m,b,a,s):
        o=tx(20,30,title,m,12)
        for i,(l,k) in enumerate(items):
            x,y=20+(i%3)*130,52+(i//3)*36
            o+=(f'<path transform="translate({x} {y}) scale(.75)" d="{I[k]}" fill="{a}"/>' if k in I else f'<circle cx="{x+9}" cy="{y+9}" r="5" fill="{a}"/>')+tx(x+26,y+14,l,t,13,600)
        return o
    save(n,170,f)
def pairs(s):return [(x,x.lower().replace(' ','').replace('++','plusplus')) for x in s.split(',')]
stack('stack-ai','AI and ML',pairs('RAG,LangGraph,LangChain,MCP,Embeddings,XGBoost,scikit-learn,SHAP,MLflow'))
stack('stack-be','Backend and data',pairs('Python,C++,Java,FastAPI,Node.js,PostgreSQL,Redis,Docker,AWS'))
