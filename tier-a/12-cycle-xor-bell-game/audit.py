"""Live bibliographic queries. Resume from local receipts or use an empty directory."""
import datetime, json, pathlib, time, requests, concurrent.futures, re
topics="""XOR games dimension witnesses
quantum bias XOR games graph cuts
XOR games graph incidence matrix
nonlocal games MaxCut graph edges
nonlocal games cycle square graph
chained Bell inequalities next nearest neighbors
chained Bell inequalities extra settings
circulant Bell inequalities quantum value
circulant XOR games Fourier analysis
translation invariant Bell inequalities spin chains
bipartite Bell inequalities singular values
Tsirelson bounds tight Bell inequalities
quantum correlations extremal Clifford algebras
entanglement cost quantum XOR games
unique optimal quantum XOR games
dimension witnesses bipartite correlators
Bell inequalities witnessing dimension four
minimal Hilbert space dimension binary outcomes
Bell dimension witnesses graph Laplacian
nonlocal games quantum graph optimization
maximum sum distances graph sphere
maximum edge length graph embedding unit sphere
maximum perimeter polygon diagonals sphere
sum of chords polygons on sphere
cyclic distance geometry semidefinite programming
rank constrained MaxCut circulant graphs
maximum cut square cycle graph
MaxCut powers cycles circulant graph
vector chromatic number distance regular graphs
universal completability circulant graphs rigidity
positive semidefinite matrix completion cycle powers
quantum Bell inequalities graph theory incidence
Braunstein Caves chained inequalities self testing
Clifford algebra optimal strategies XOR games
Slofstra lower bounds entanglement XOR games
Tsirelson extremal quantum correlations dimension
XOR games correlation matrices uniqueness
quantum games complete graph CHSH generalization
Gisin Bell inequalities pair observables
Fishburn Reeds Bell dimension witnesses
graph energy quantum XOR games
quantum correlation Bell inequalities symmetric settings
weighted odd cycle nonlocal game
chained XOR game weighted graph
Heisenberg spin chain competing interactions helimagnet
ANNNI model ground state degeneracy frustration
classical spin chain bilinear competing exchange spiral
tight quantum bounds correlation Bell inequalities
XOR games self testing higher dimensions
nonlocal games quantum advantage spectral graph theory
local dimension transitions Bell inequalities
entanglement phase transitions XOR games
Euclidean distance maximization graph embedding sphere spectral
quantum violation chained Bell inequalities graph
Nicolas Gisin Platonic Bell inequalities
Vertesi Pal dimension witnesses Zn family Bell expressions
Generalized Clauser Horne Shimony Holt inequalities maximally entangled states Vertesi Pal
Quantum analogues of the Bell inequalities the case of two spatially separated domains
Bounding the dimension of bipartite quantum systems
complete graph pairwise distances Bell inequalities
weighted chained Bell phase transitions Laplacian
incidence Bell game edge difference observables
dimension witnesses sum distances unit vectors
rank constrained elliptope XOR games uniqueness
Wehner chained Tsirelson bounds""".splitlines()
def query(source):
    cross=source=="crossref"
    url="https://api."+source+".org/"+("works" if cross else "dois")
    path=pathlib.Path(".build",source+".jsonl")
    runs={i['query']:i for i in map(json.loads,path.read_text().splitlines()) if 'hits' in i} if path.exists() else {}
    sess=requests.Session()
    for q in topics:
        if q in runs: continue
        params={"query.bibliographic":q,"rows":25,"select":"DOI,title,author,published,abstract"} if cross else {"query":q,"page[size]":25}
        row=dict(query=q,source=source,errors=[])
        for attempt in range(4):
            try:
                r=sess.get(url,params=params,timeout=22)
                row.update(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),url=r.url,status=r.status_code)
                r.raise_for_status()
                hits={}
                for d in (r.json()['message']['items'] if cross else [v['attributes'] for v in r.json()['data']]):
                    if cross:
                        doi=d['DOI']; title=(d.get('title') or [''])[0]; a=[v.get('family','') for v in d.get('author',[])]; y=d.get('published',{}).get('date-parts',[[None]])[0][0]; b=d.get('abstract','')
                    else:
                        doi=d['doi']; title=d['titles'][0]['title']; a=[v['name'] for v in d['creators']]; y=d['publicationYear']; b=' '.join(v.get('description','') for v in d['descriptions'] if v.get('descriptionType')=='Abstract')
                    hits[doi.lower()]=dict(title=title,year=y,authors=a[:8],abstract=re.sub('<[^>]*>','',b or '')[:2400])
                row['hits']=hits
                break
            except Exception as e:
                row['errors'].append(str(e)); time.sleep(3+attempt*4)
        with path.open('a') as f: f.write(json.dumps(row)+'\n')
        runs[q]=row
        time.sleep(1.8 if cross else 1)
    return list(runs.values())
pathlib.Path('.build').mkdir(exist_ok=True)
with concurrent.futures.ThreadPoolExecutor(2) as pool:
    rows=sum(pool.map(query,['crossref','datacite']),[])
works={}
for row in rows:
    if 'hits' in row:
        works.update(row['hits']); row['dois']=list(row.pop('hits'))
print(sum('dois' in r for r in rows),len(works))
out=pathlib.Path('prior_art.json')
if out.exists(): out=pathlib.Path('prior_art_replay.json')
out.write_text(json.dumps(dict(queries=rows,works=works),indent=1))
