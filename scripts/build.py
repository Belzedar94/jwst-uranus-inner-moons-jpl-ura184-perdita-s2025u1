"""Writes results.json, REPORT.md and the figures again from raw_inputs."""
import os,subprocess,sys
S=os.path.dirname(os.path.abspath(__file__));R=os.path.join(S,'..');O=sys.argv[1] if len(sys.argv)>1 else R
F=os.path.join(O,'figures');os.makedirs(F,exist_ok=True);J=os.path.join(O,'results.json');py=[sys.executable,'-B','-W','error::RuntimeWarning','-W','error::DeprecationWarning']
for a in([os.path.join(S,'analyze.py'),J],[os.path.join(S,'report.py'),J,os.path.join(O,'REPORT.md')],[os.path.join(S,'figures.py'),J,F]):subprocess.run(py+a,check=True)
