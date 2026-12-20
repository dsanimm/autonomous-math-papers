# Registry collector adapted from C11-04.
import requests, json, time, datetime, concurrent.futures, pathlib, re
topics="""Kuramoto ring synchronization critical coupling
Kuramoto path cycle edge addition synchronization
Braess paradox oscillator networks cycle flows
Kuramoto single loop winding number multistability
critical coupling ring nearest neighbor Kuramoto
network synchronization closing a chain
cycle flow locking Kuramoto networks
Kuramoto ring phase locking exact bounds
chain ring critical coupling Kuramoto comparison
synchronization oscillator networks winding numbers
power flow cycle solvability winding cells
synchronous states power networks single cycle
Braess paradox power grid synchronization threshold
synchronization ring arbitrary frequencies phase locked solutions
Kuramoto oscillators ring algebraic synchronization
synchrony edge addition critical coupling
Braess oscillator networks desynchronization power outage
oscillator networks winding number bound fixed points
synchronization complex oscillator networks smart grids
cycle flows multistability oscillatory networks
synchronization conditions lossless cycle power flow
adding links destroys synchronization Kuramoto
existence stable equilibria Kuramoto ring
critical coupling nearest neighbour oscillators chain
Kuramoto phase cohesiveness cycle graph bounds
topological winding network flows Kuramoto
synchronization Kuramoto chain ring Ochab Gora
Delabays Jacquod Coletta single loop
Manik Timme Witthaut geometric frustration
robust synchronization phase cohesive oscillator networks
predicting occurrence Braess paradox synchronization threshold
power flow solvability cycle networks bounds
Kuramoto ring finite size critical coupling Strogatz
phase locking locally coupled oscillators periodic boundary
sufficient conditions winding number synchronization
dissipative flow networks winding number uniqueness
critical capacity cycle Kuramoto oscillator chain
maximum load ring networks synchronization
frequency synchronization rings loop flows
Braess paradox single cycle transmission line
cycle networks number equilibria Kuramoto model
exact solutions nearest neighbour Kuramoto model
synchronization robustness edge addition oscillators
cohesive solutions arbitrary winding ring oscillators
critical coupling Kuramoto ring mixed signs
synchronization thresholds winding numbers chains rings
synchronization phase locked solutions local coupling periodic boundaries
Kuramoto network winding cell existence sufficient conditions
robustness phase locking oscillator rings perturbations
sharp condition critical coupling ring chain synchronization
phase locked states cycle networks added link
strengthening edges synchronization threshold Kuramoto graph""".splitlines()
file=pathlib.Path('prior_art.json')
log=json.loads(file.read_text(encoding='utf8'))['queries'] if file.exists() else []
def query(s,q):
    url='https://api.'+s+'.org/'+('works' if s=='crossref' else 'dois')
    p={'query.bibliographic':q,'rows':25,'select':'DOI,title,author,published,abstract'} if s=='crossref' else {'query':q,'page[size]':25}
    errors=[]
    for i in range(5):
        try:
            r=requests.get(url,params=p,timeout=20)
            r.raise_for_status()
            values=r.json()['message']['items'] if s=='crossref' else [e['attributes'] for e in r.json()['data']]
            items=[]
            for x in values:
                if s=='crossref':
                    d,t,a,y,b=x['DOI'],(x.get('title') or [''])[0],[v.get('family','') for v in x.get('author',[])],x.get('published',{}).get('date-parts',[[None]])[0][0],x.get('abstract','')
                else:
                    d,t,a,y,b=x['doi'],(x['titles'] or [{}])[0].get('title',''),[v.get('name','') for v in x['creators']],x.get('publicationYear'), ' '.join(v.get('description','') for v in x['descriptions'] if v.get('descriptionType')=='Abstract')
                items.append(dict(doi=d,title=t,authors=a[:8],year=y,abstract=re.sub('<[^>]*>','',b or '')[:3500]))
            return dict(source=s,query=q,retries=errors,url=r.url,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),items=items)
        except Exception as e:
            err=str(e)
            errors.append(err)
            time.sleep(2**i)
    return dict(source=s,query=q,error=err)

supplement={
    'crossref':['Comparing the locking threshold for rings and chains of oscillators','Oscillators chains rings locking threshold Ottino Loffler Strogatz','Phase locking ring critical coupling lower bounds sine coupling','Linear stability and the Braess paradox in coupled oscillator networks and electric power grids','Multistability of phase-locking and topological winding numbers in locally coupled Kuramoto models on single-loop networks'],
    'datacite':['doi:10.48550/arXiv.0909.0043','doi:10.48550/arXiv.1610.00296','Synchronization of Coupled Oscillators in a Local One-Dimensional Kuramoto Model']}
def run(source):
    for q in topics+supplement[source]:
        if any(v['source']==source and v['query']==q and 'items' in v for v in log): continue
        record=query(source,q)
        with lock:
            log[:]=[v for v in log if (v['source'],v['query'])!=(source,q)]
            log.append(record)
            snapshot=dict(queries=log,dois=sorted({x['doi'].lower() for a in log for x in a.get('items',[])}))
            file.write_text(json.dumps(snapshot,ensure_ascii=False,indent=1),encoding='utf8')
            print(source,len(log),record.get('error',len(record.get('items',[]))),flush=True)
        time.sleep(1.1)
import threading
lock=threading.Lock()
with concurrent.futures.ThreadPoolExecutor(2) as pool:
    list(pool.map(run,['crossref','datacite']))
