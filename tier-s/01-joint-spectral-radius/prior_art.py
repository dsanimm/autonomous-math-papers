import requests, json, time, datetime, concurrent.futures, pathlib, re
topics="""joint spectral radius rank one matrix
joint spectral radius one rank one matrix finiteness
generalized spectral radius convergence rate
joint spectral radius periodic approximation
joint spectral radius finite length products upper bounds
joint spectral radius rank one perturbation pairs
joint spectral radius nonnegative matrices finite products
joint spectral radius triangular matrix rank one
Berger Wang formula convergence rate
joint spectral radius finiteness property rank one Morris
spectral radius matrix products rank one Dai Liu
joint spectral radius approximation Bochi inequalities
maximum growth matrix semigroup nonnegative products
joint spectral radius lower bounds periodic orbits
joint spectral radius Jordan block
rank one matrices maximum cycle mean
joint spectral radius quantitative Berger Wang inequality
nonnegative matrix powers entrywise bounds
joint spectral radius exact convergence rates uniform
spectral radius products pairs real matrices finiteness counterexamples
joint spectral radius extremal norms rank deficient
joint spectral radius decidability positive matrices
generalized spectral radius rank one triangular pairs
nonnegative matrices powers binomial bounds""".splitlines()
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
focused={
    "crossref": [
        "joint spectral radius nonnegative matrices Bui convergence",
        "joint spectral radius quantitative finiteness theorem periodic approximation Breuillard",
        "joint spectral radius rank one matrices triangular family finiteness resets",
        "joint spectral radius convergence rate periodic approximation Morris Kozyakin",
        "joint spectral radius finite step realizability rank one matrix pairs",
        "joint spectral radius sharp bounds periodic products convergence uniform rate nonnegative",
        "joint spectral radius computable convergence rates lower bounds Bochi",
        "joint spectral radius matrix products positive switched systems dwell reset maps",
        "Morris finiteness property rank one matrices theorem"
    ],
    "datacite": [
        "titles.title:\"joint spectral radius\" AND creators.name:Bui",
        "titles.title:\"joint spectral radius\" AND creators.name:Breuillard",
        "titles.title:\"joint spectral radius\" AND creators.name:Morris",
        "titles.title:\"joint spectral radius\" AND (rank OR periodic OR convergence)",
        "titles.title:\"joint spectral radius\" AND (nonnegative OR triangular OR approximation)",
        "titles.title:\"joint spectral radius\" AND (finiteness OR rank-one)",
        "doi:10.48550/arxiv.1109.4648",
        "titles.title:\"finiteness property\" AND rank",
        "titles.title:\"rank one\" AND \"cycle mean\""
    ]
}

def collect(s):
    for q in topics+focused[s]:
        if any(x['source']==s and x['query']==q and 'items' in x for x in log):continue
        yield query(s,q)
        time.sleep(.4)
if __name__=='__main__':
    def run(s):
        for x in collect(s):
            with lock:
                log.append(x)
                file.write_text(json.dumps(log,ensure_ascii=False,indent=1),encoding='utf8')
                print(s,x['query'],x.get('error',len(x.get('items',[]))),flush=True)
    import threading
    lock=threading.Lock()
    with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(run,['crossref','datacite']))
