# Adapted from C17 registry collector
import requests, json, time, datetime, concurrent.futures, pathlib, re
topics="""optimal local differential privacy expected distortion
approximate local differential privacy distortion utility tradeoff
finite alphabet differential privacy distortion minimax
Hamming distortion differential privacy optimal mechanism
differential privacy strongly regular graphs
local differential privacy complete bipartite graph distortion
differential privacy graph distance expected utility
optimal privacy mechanisms distance regular graphs
approximate differential privacy discrete mechanisms finite domain
differential privacy distortion rate function
optimal staircase mechanisms local differential privacy
local differential privacy metric distortion randomized response
optimal approximate local differential privacy mechanism
extremal mechanisms approximate local differential privacy
privacy utility tradeoff Hamming graph privacy
privacy distortion finite loss functions linear programming
differential privacy general distortion matrix
optimal mechanisms lossy compression local differential privacy
differentially private channel distortion symmetry
local differential privacy minimax discrete estimation
optimal discrete mechanisms approximate differential privacy
differential privacy graph automorphisms optimal mechanisms
differential privacy association schemes
differential privacy vertex transitive graphs
graph metric approximation local differential privacy
approximate differential privacy identity query finite domain
local differential privacy approximate randomized response optimality
differential privacy total variation distortion privacy funnel
randomized response local differential privacy categorical data utility
optimal location privacy expected distance loss
optimal local privacy symmetric distortion functions
differential privacy optimal mechanism graphs Alvim
differential privacy distortion Kalantari Sankar Sarwate
extremal mechanisms Kairouz Oh Viswanath
optimal mechanisms approximate differential privacy Geng Viswanath
privacy distortion tradeoffs differential privacy Wang Ying Zhang
finite alphabet local privacy distortion achievability converse
local differential privacy data sanitization distortion function
differential privacy approximate discrete channel design
differential privacy bipartite graph distance mechanism
optimal approximate privacy mechanisms linear programming duality
universal optimality differential privacy graph constraints
local differential privacy finite metric spaces optimal mechanism
optimal randomized response approximate local privacy discrete channels
differential privacy utility function symmetric graphs
approximate local differential privacy privacy blanket mixture
approximate differential privacy graph metric distortion minimax
local differential privacy direct reconstruction distortion
optimal differential privacy mechanisms distance based loss
local differential privacy additive noise finite groups
privacy utility tradeoffs finite channels exact approximate privacy
differential privacy graph shortest path distortion
Hao Zhong Kaifeng Bu Privacy Utility Trade Off
approximate differential privacy optimal local Hamming Zhong Bu
Kairouz approximate privacy quaternary mechanism
local approximate privacy discrete channels finite alphabet
privacy graph symmetry identity gain Alvim differential
sparse kernel mechanisms locally private discrete channels""".splitlines()
file=pathlib.Path('prior_art.json')
log=json.loads(file.read_text(encoding='utf8')) if file.exists() else []
if isinstance(log,dict): log=log['queries']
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

def run(source):
    for q in topics:
        if any(v['source']==source and v['query']==q and 'items' in v for v in log): continue
        record=query(source,q)
        with lock:
            log[:]=[v for v in log if (v['source'],v['query'])!=(source,q)]
            log.append(record)
            file.write_text(json.dumps(log,ensure_ascii=False,indent=1),encoding='utf8')
            print(source,len(log),record.get('error',len(record.get('items',[]))),flush=True)
        time.sleep(1.1)
import threading
lock=threading.Lock()
with concurrent.futures.ThreadPoolExecutor(2) as pool:
    list(pool.map(run,['crossref','datacite']))

dois=sorted({i['doi'].strip().lower() for r in log for i in r.get('items',[])})
file.write_text(json.dumps(dict(distinct_dois=dois,queries=log),ensure_ascii=False,indent=1),encoding='utf8')
print('success',sum('items' in r for r in log),'distinct DOIs',len(dois))


