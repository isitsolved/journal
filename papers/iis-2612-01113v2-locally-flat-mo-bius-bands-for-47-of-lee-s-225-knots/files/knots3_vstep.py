import warnings;warnings.filterwarnings('ignore')
import json,sys,time,snappy
from pinch import PD, knot_det
from twist import twisted
from alex import alexander
from alex2 import alex_diagram_fast as alex_diagram
from verify_topo import hfk_alex
task=sys.argv[1]; r=json.load(open(f'twtopo_{task}.json')); name=r['name']
T=time.time()
def p(*a): print(round(time.time()-T,1),*a,flush=True)
pd,ci,fam,k,h,res=r['topo'][0]
B=snappy.Link(pd); M=twisted(B,ci,fam,k,h); p('ncomp',len(M.link_components))
K2=snappy.Link(M.PD_code()); p('alex_diag',alex_diagram(K2)); p('det',knot_det(K2.PD_code()))
K2.simplify('global'); p('J crossings',len(K2.crossings)); X=K2.exterior(); p('alex_pi1',alexander(X))
hf=K2.knot_floer_homology(); p('alex_hfk',hfk_alex(hf),'tau',hf['tau'],'eps',hf['epsilon'],'genus',hf.get('seifert_genus'),'fibered',hf.get('fibered'))
p('vol',X.volume())
try: p('identify',X.identify())
except Exception as e: p('identify err',e)
E0=snappy.Link(PD(name)).exterior(); p('target vol',E0.volume(),'start vol',B.exterior().volume())
p('iso',B.exterior().is_isometric_to(E0))
