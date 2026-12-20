"""Supply only the anonymous manuscript or mathematical brief, via stdin."""
from pathlib import Path
import sys, subprocess
i=int(sys.argv[1])
brief="""Act as an independent anonymous mathematical referee. Read ONLY the supplied text, no tools, other files, or subagents. Check the mathematics by reasoning, try small cases, identify any genuine flaws, state any concrete required revisions, and give an independent verdict ACCEPT, MINOR, MAJOR, or REJECT. No assumptions of priority or correctness. Be concise (under 450 words). """
text=(Path('brief.txt').read_text()+'\n'+Path('dumb_verifier.py').read_text()) if i==1 else Path('paper.tex').read_text()
if i==3:
    text+='\nAnonymous computational supplements\n'+Path('dumb_verifier.py').read_text()+'\n'+Path('certificate.json').read_text()
cmd=['codex.cmd','exec','--skip-git-repo-check','--ephemeral','-m','gpt-6.3-astra','-c','model_reasoning_effort="high"','-']
p=subprocess.run(cmd,input=brief+'\n'+text,text=True,encoding='utf8',capture_output=True,shell=False)
print(p.returncode, *(line for line in p.stderr.splitlines() if line.startswith(('model:', 'reasoning effort:', 'ERROR','error:'))),sep='\n')
if p.returncode or not p.stdout.strip():
    print(p.stderr[-1200:]); sys.exit(1)
Path(f"r{i}.txt").write_text(p.stdout,encoding='utf8')
print(p.stdout)
