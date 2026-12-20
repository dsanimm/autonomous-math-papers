"""Run in an empty directory for a fresh archive. Retain errors and empty responses."""
import requests, json, time, datetime, concurrent.futures, pathlib, re
topics="""online bipartite matching nested neighborhoods
online matching triangular instances Karp Vazirani
online bipartite matching upper triangular graph harmonic
online matching advice departure times
online bipartite matching deadline predictions
online fractional matching resource augmentation
online matching vertex capacities advice
online bipartite matching advice complexity perfect
online bipartite matching predictions advice
online matching with imperfect advice ranking
online matching stochastic departures deadlines
online matching known departure order
online fractional bipartite matching predictions
online bipartite matching advice buckets
online matching advice categories ranking
online matching partition advice
online b matching resource augmentation
online matching capacitated ad allocation balance
online matching random permutation upper bound
online bipartite matching lookahead
online matching nested graph deadline
online bipartite matching finite size bounds
online matching with hints predictions classes
online matching restricted graph classes chain graphs
online allocation advice bipartite matching load balancing
online load balancing nested eligible machines
restricted assignment load balancing resource augmentation nested
online fractional load balancing nested subsets harmonic
online load balancing eligibility advice machine restrictions
online load balancing with predictions fractional restricted assignment
online matching machine covering decreasing sets
online fractional matching water filling optimality""".splitlines()
file=pathlib.Path('prior_art.json')
log=json.loads(file.read_text(encoding='utf8')) if file.exists() else []
def query(s,q):
    url='https://api.'+s+'.org/'+('works' if s=='crossref' else 'dois')
    p={'query.bibliographic':q,'rows':25,'select':'DOI,title,author,published,abstract'} if s=='crossref' else {'query':q,'page[size]':25}
    for i in range(3):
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
            return dict(source=s,query=q,url=r.url,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),items=items)
        except Exception as e:
            err=str(e)
            time.sleep(i+1)
    return dict(source=s,query=q,error=err)
focused={"crossref":"""online load balancing nested machine eligibility scheduling semi online
online scheduling nested machine eligibility restrictions inclusive processing sets
online load balancing restricted assignment logarithmic lower bound Azar Naor Rom
on-line load balancing fractional assignments Aspnes
online load balancing machine learned predictions weights Lattanzi
online restricted assignment scheduling advice complexity
online fractional allocation predictions proportional weights
online fractional load balancing hierarchical scheduling splittable jobs
online load balancing nested sets of machines competitive ratio
online load balancing related machines restricted assignment divisible jobs
online matching fractional perfect allocation triangular hard instance Karp Vazirani
online matching with degree information advice intervals
online bipartite matching two stage partial degree predictions
online fractional bipartite matching maximum load vertex congestion
online load balancing decreasing eligible sets advice time prediction""".splitlines(),"datacite":"""titles.title:"online bipartite matching" AND advice
titles.title:"online matching" AND predictions
titles.title:"online load balancing" AND advice
titles.title:"online load balancing" AND predictions
titles.title:"online load balancing" AND fractional
titles.title:"online load balancing" AND restricted
titles.title:"online matching" AND deadlines
titles.title:"online fractional matching"
titles.title:"online bipartite matching" AND fractional
titles.title:"nested" AND "load balancing"
titles.title:"online matching" AND departures
titles.title:"online bipartite matching" AND information
titles.title:"online matching" AND advice
titles.title:"online bipartite matching" AND degree
titles.title:"online load balancing" AND "competitive ratio"
titles.title:"restricted assignment" AND online
titles.title:"online allocation" AND predictions
titles.title:"online matching" AND lookahead""".splitlines()}
def collect(s):
    for q in topics+focused[s]:
        if any(x['source']==s and x['query']==q for x in log):continue
        yield query(s,q)
        time.sleep(.4)
if __name__=='__main__':
    def run(s):
        for x in collect(s):
            with lock:
                log.append(x)
                file.with_suffix('.tmp').write_text(json.dumps(log,indent=1))
                file.with_suffix('.tmp').replace(file)
                print(s,x['query'],x.get('error',len(x.get('items',[]))),flush=True)
    import threading
    lock=threading.Lock()
    with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(run,['crossref','datacite']))
