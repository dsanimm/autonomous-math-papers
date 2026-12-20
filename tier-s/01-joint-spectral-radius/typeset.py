"""Render the Markdown source to a self-contained LaTeX article, checking cited DOI records."""
import json,re
from pathlib import Path
md=Path('paper.md').read_text(encoding='utf8')
dois={x['doi'].lower() for q in json.loads(Path('prior_art.json').read_text(encoding='utf8')) for x in q.get('items',[])}
out=[r"""\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath,amssymb,url}
\setlength{\emergencystretch}{2em}
\date{}
\author{\normalsize Anonymous}
\begin{document}"""]
for line in md.splitlines():
    if line.startswith('# '):
        line=r'\title{'+line[2:]+r'}\maketitle'
    elif line=='## Abstract':line=r'\begin{abstract}'
    elif line=='## References':line=r'\begin{thebibliography}{9}'
    elif line.startswith('## '):
        line=(r'\end{abstract}'+'\n' if line.startswith('## 1.') else '')+r'\section{'+line.split('. ',1)[1]+'}'
    elif line.startswith('['):
        n,txt,doi=re.fullmatch(r'\[(\d+)\] (.*) DOI (\S+)',line).groups()
        assert doi.lower() in dois,doi
        line=r'\bibitem{r'+n+'} '+txt+r' \url{https://doi.org/'+doi+'}.'
    else:
        line=re.sub(r'\*\*(.+?)\*\*',r'\\textbf{\1}',line)
        line=re.sub(r' \[(\d+(?:,\d+)*)\]',lambda m:r'~\cite{r'+m[1].replace(',',',r')+'}',line)
        if line=='$$':line=r'\]' if out.count(r'\[')>out.count(r'\]') else r'\['
    out.append(line)
out.extend([r'\end{thebibliography}',r'\end{document}',''])
Path('paper.tex').write_bytes('\n'.join(out).encode('ascii'))


