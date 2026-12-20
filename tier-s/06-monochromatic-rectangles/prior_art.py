# Registry collector adapted from C11-04.
import requests, json, time, datetime, concurrent.futures, pathlib, re
topics="""minimum monochromatic rectangles two coloring grid
Ramsey multiplicity complete bipartite graphs C4
monochromatic quadrilaterals bipartite Ramsey multiplicity
bipartite Ramsey multiplicity K2 t
minimum number monochromatic four cycles bipartite graph
monochromatic submatrices binary matrices rectangles
rectangle free coloring grids
minimum monochromatic rectangles grid coloring designs
number monochromatic rectangles extremal grids
supersaturation monochromatic rectangles grid Ramsey
multiplicity Ramsey numbers complete bipartite graphs
bipartite Ramsey numbers K2 n Hadamard matrices
Ramsey multiplicity of the four cycle
asymptotic bounds bipartite Ramsey numbers
bipartite Ramsey numbers Zarankiewicz designs
bipartite Ramsey numbers small left side K2 t
grid coloring monochromatic boxes unavoidable
monochromatic boxes multidimensional grids
grid Ramsey problems rectangles colorings
minimum monochromatic copies bipartite graphs
binary arrays monochromatic submatrices
minimal number rectangles two colored matrix
minimum number four cycles bipartite graphs Zarankiewicz
counting 4 cycles bipartite graphs designs
Zarankiewicz supersaturation complete bipartite graphs
balanced incomplete block designs nearly balanced pairs
regular graph designs nearly balanced designs
pairwise balanced designs excess graph block size four
optimal block designs generalized Youden designs
regular graph designs block size four eight treatments
equireplicate block designs nearly balanced
minimum aberration two level supersaturated designs
E s squared optimal supersaturated designs Hadamard
optimal binary supersaturated designs even number runs
optimal supersaturated designs eight runs
balanced arrays strength two binary designs
Hadamard matrices two colorings bipartite Ramsey
monochromatic C4 edge colorings extremal graphs
two colorings bipartite graphs minimizing monochromatic cycles
Ramsey multiplicity complete bipartite subgraphs
minimum number monochromatic K22 copies
bipartite Ramsey multiplicity problem rectangles
Ramsey multiplicity for grids box counts
monochromatic rectangles Hadamard matrices lower bounds
Constructive and computational methods for extremal and near-extremal box colorings
monochromatic boxes in colored grids Cooper Fenner Purewal
Graver Jurkat module integral designs
Wilson necessary sufficient conditions t designs signed
diagonal form inclusion matrices Wilson
integer lattice clique decomposition integral designs
regular graph designs John Mitchell
optimal designs nearly balanced incomplete block designs
minimum number monochromatic rectangles A399621
Alm Miller rectangle parameter grid coloring
complete classification two colorings 9 grid monochromatic rectangles
monochromatic rectangles two colors grids fixed width""".splitlines()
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
