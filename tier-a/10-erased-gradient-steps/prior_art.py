"""Live searches. Existing receipts in .build are resumable."""
import requests,json,time,datetime,re,concurrent.futures as cf
from pathlib import Path
terms="""Richardson iteration Chebyshev
Chebyshev steps gradient descent
nonstationary Richardson iteration
Chebyshev iteration ordering
optimal gradient steps quadratics
fractal learning rate schedules
gradient descent skipped updates
missing gradient steps
gradient descent dropout iterations
adversarial step deletions gradient descent
fault tolerant gradient descent
Richardson iteration faults
asynchronous Chebyshev iteration
interrupted iterative methods
Chebyshev partial products
Chebyshev subsets polynomials
minimax polynomial deleted roots
minimax products polynomials
incomplete Chebyshev polynomials
extremal polynomials multiple roots
polynomial factors uniform norm
robust step size schedule
gradient descent step schedule worst case
scheduled relaxation Jacobi
ordered Chebyshev parameters
optimal Richardson parameters
nonmonotone stepsizes gradient methods
performance estimation gradient descent
quadratic optimization variable steps
robust polynomial approximation
gradient descent missing updates
oblivious first order methods
Chebyshev semi iterative method
Chebyshev acceleration quadratic optimization
Chebyshev cyclic iteration
internal stability Chebyshev methods
polynomial preconditioning Richardson
stochastic stepsize quadratic
gradient coding stragglers
adversarial erasures optimization
iteration dropout optimization
gradient descent intermittent gradients
periodic stepsize gradient
gradient descent superconvergence
minimax residual polynomials
product linear factors Chebyshev
Chebyshev iteration roundoff
delayed and skipped gradients
stabilized explicit Runge Kutta internal stability
minimax step size
variable relaxation parameters linear systems
optimal two step gradient descent
Chebyshev iteration permuting parameters
inexact Richardson iteration
optimal polynomial smoothers
nonstationary gradient descent""".splitlines()
extra="""title:Chebyshev AND title:iteration
titles.title:Richardson AND titles.title:iteration
titles.title:Chebyshev AND titles.title:steps
titles.title:Chebyshev AND titles.title:acceleration
titles.title:Chebyshev AND titles.title:gradient
titles.title:gradient AND titles.title:schedules
titles.title:gradient AND titles.title:stepsizes
titles.title:gradient AND titles.title:quadratics
titles.title:gradient AND titles.title:dropout
titles.title:gradient AND titles.title:fault
titles.title:descent AND titles.title:stragglers
titles.title:gradient AND titles.title:skipping
titles.title:gradient AND titles.title:skipped
titles.title:gradient AND titles.title:erasures
titles.title:polynomials AND titles.title:factors
titles.title:polynomial AND titles.title:extremal
titles.title:residual AND titles.title:polynomials
titles.title:resilience AND titles.title:iterative
titles.title:iterative AND titles.title:fault
titles.title:oblivious AND titles.title:optimization
titles.title:descent AND titles.title:quadratic
titles.title:descent AND titles.title:cyclical
titles.title:acceleration AND titles.title:stepsizes
titles.title:optimal AND titles.title:stepsizes
titles.title:superconvergence AND titles.title:gradient
titles.title:Chebyshev AND titles.title:Richardson
titles.title:partial AND titles.title:products AND titles.title:polynomials
titles.title:Chebyshev AND titles.title:stability
titles.title:adversarial AND titles.title:gradients
titles.title:descent AND titles.title:intermittent
titles.title:random AND titles.title:stepsizes
titles.title:robust AND titles.title:stepsize
titles.title:relaxation AND titles.title:scheduled
titles.title:interrupted AND titles.title:optimization
titles.title:inexact AND titles.title:Chebyshev
titles.title:minimax AND titles.title:polynomials""".replace("title:Chebyshev AND title:iteration","titles.title:Chebyshev AND titles.title:iteration").splitlines()
def fetch(source):
    cross=source=='crossref'
    url='https://api.'+source+'.org/'+('works' if cross else 'dois')
    session=requests.Session()
    for i,q in enumerate(terms if cross else terms+extra):
        f=Path('.build',source+str(i)+'.json')
        if f.exists() and json.loads(f.read_text())['query']==q: continue
        p={'query.bibliographic':q,'rows':25,'select':'DOI,title,author,published,abstract'} if cross else {'query':q,'page[size]':25}
        for n in range(4):
            try:
                r=session.get(url,params=p,timeout=20)
                r.raise_for_status()
                raw=r.json()['message']['items'] if cross else [e['attributes'] for e in r.json()['data']]
                items=[]
                for x in raw:
                    if cross:
                        d,t,a,y,b=x['DOI'],(x.get('title') or [''])[0],[v.get('family','') for v in x.get('author',[])],x.get('published',{}).get('date-parts',[[None]])[0][0],x.get('abstract','')
                    else:
                        d,t,a,y,b=x['doi'],(x['titles'] or [{}])[0].get('title',''),[v.get('name','') for v in x['creators']],x.get('publicationYear'), ' '.join(v.get('description','') for v in x['descriptions'] if v.get('descriptionType')=='Abstract')
                    items.append(dict(doi=d.lower(),title=t,authors=a[:8],year=y,abstract=re.sub('<[^>]*>','',b or '')[:2500]))
                f.write_text(json.dumps(dict(source=source,query=q,url=r.url,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),items=items)))
                break
            except Exception as err:
                print(source,i,err,flush=True);time.sleep(3*(n+1))
        time.sleep(1.6 if cross else .7)
def collect():
    pages=[json.loads(f.read_text()) for s in ('crossref','datacite') for f in sorted(Path('.build').glob(s+'*.json'))]
    records={x['doi']:x for p in pages for x in p['items']}
    for p in pages:p['hits']=[x['doi'] for x in p.pop('items')]
    stats=dict(queries=len(pages),crossref=sum(p['source']=='crossref' for p in pages),nonempty=sum(bool(p['hits']) for p in pages),hits=sum(len(p['hits']) for p in pages),unique=len(records))
    print(stats)
    Path('prior_art.json').write_text(json.dumps(dict(stats=stats,searches=pages,records=records),indent=1))
if __name__=='__main__':
    Path('.build').mkdir(exist_ok=True)
    with cf.ThreadPoolExecutor(2) as ex:list(ex.map(fetch,['crossref','datacite']))
    collect()
