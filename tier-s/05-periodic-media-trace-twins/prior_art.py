# Registry collector adapted from C14-04.
import requests, json, time, datetime, concurrent.futures, pathlib, re
topics=['trace equivalent words positive words free groups SL2', 'Horowitz trace equivalent words free groups character', 'length equivalent curves trace polynomial free group', 'trace identities two matrices cyclic words reversal', 'isospectral necklaces binary bracelets trace', 'isospectral layered media acoustic periodic inverse problem', 'isochronous multilayer invariants characteristic matrix optical', 'equivalent multilayer systems equal optical thickness', 'photonic crystals isospectral binary layer permutations', 'transfer matrix trace equivalence multilayer unit cells', 'band structure layer order permutations phononic crystals', 'permutations layered periodic media dispersion relations', 'inverse band structure periodic layered acoustic media', 'periodic acoustic multilayers identical dispersion relation', 'isospectral periodic Jacobi operators binary potentials', 'isospectral discrete Schrodinger periodic binary sequences', 'trace map substitution sequences photonic crystals', 'Fibonacci multilayer trace map optical properties', 'one dimensional photonic crystal trace maps nonperiodic', 'equifrequency bandgaps binary layered media', 'layered media band gaps transfer matrix invariants', 'transfer matrix cyclic permutation reversal binary layers', 'trace twins necklaces positive words SL(2)', 'trace polynomial Magnus Horowitz two generators', 'words with same trace in SL(2,C)', 'two generator free group character polynomial positive words', 'free semigroup trace equivalence of words', 'trace-equivalent words reversal substitution free monoid', 'spectral equivalence binary necklaces Ising', 'isospectral cyclic binary strings transfer matrices', 'homometric sequences isospectral multilayer diffraction', 'binary necklaces trace polynomial combinatorics', 'Fricke character trace reversal two by two matrices', 'isospectral configurations periodic strings layered rods', 'equivalent stacks optical multilayers Herpin theorem', 'identical transmission spectra optical multilayer stacks', 'trace invariants binary words necklace combinatorics matrices', 'multilayer band structure Floquet discriminant arrangement', 'conjugacy length equivalent words free group shortest', 'nonconjugate trace equivalent positive words two letters', 'positive words same trace matrices reversal cyclic permutations', 'length equivalence trace characters Chas Horowitz Randol', 'trace polynomial positive words continuants matrices', 'wave propagation periodic media isospectral laminates', 'inverse scattering layered media nonuniqueness impedance', 'multilayer structures same spectrum optical equal phase', 'isospectral binary periodic chains transfer matrices', 'bands periodic layered media inverse spectral problem']
focused=['Decision problems complexity traces and representations', 'Trace polynomials of words in special linear groups', 'Characters of free groups represented in two dimensional special linear group', 'Translation equivalence in free groups Kapovich Levitt Schupp Shpilrain', 'Traces of Matrix Products Greene', 'Traces of Matrix Products Huang', 'Length equivalence of curves on surfaces Chas', 'Spectral gaps in one dimensional periodic media Shmuel Band', 'Propagation of elastic waves in layered media Rytov', 'Wave propagation laminates band gaps trace discriminant impedance periodic two materials', 'Positive SL2 trace equivalent words Lawton McReynolds', 'Trace polynomials words free group Horowitz character equivalent positive elements', 'Trace equivalent words SL2 free groups special linear conjugacy separability', 'Combinatorial sums identities trace identities 2 matrices', 'Classification of isospectral binary necklaces periodic discrete Hill operator', 'McReynolds trace equivalence positive words growth rate', 'free semigroup trace equivalence of words', 'Spectrum maximizing products are not generically unique', 'Joint spectral radius and forbidden products', 'Universality of the frequency spectrum of laminates', 'Spectral universality of multi-phase laminates', '2-isospectral words matrices cyclic permutations mirror image', 'Isospectral words Bochi Laskawiec trace polynomial classification', 'Bochi Laskawiec positive words SL2 trace-equivalence combinatorics', 'Lawton Louder McReynolds trace equivalent words classification', 'Vladimirov Joint spectral radius forbidden products', 'The spectrum maximizing products are not generically unique Bochi Laskawiec']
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
def collect(s):
    for q in topics+(focused if s=='crossref' else []):
        if any(x['source']==s and x['query']==q and 'items' in x for x in log):continue
        yield query(s,q)
        time.sleep(1.05)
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
