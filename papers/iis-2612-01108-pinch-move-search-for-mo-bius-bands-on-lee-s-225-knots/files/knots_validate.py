import warnings; warnings.filterwarnings('ignore')
import pinch, random, collections
ones=[n for n,x in pinch.KI.items() if x.get('smooth_4d_crosscap_number')=='1' and n!='0_1']
twos=[n for n,x in pinch.KI.items() if x.get('smooth_4d_crosscap_number')=='2']
print(len(ones),len(twos))
random.seed(1); sample=[n for n in random.sample(ones,60) if 'a' in n or 'n' in n][:40]
found=0
for n in sample:
    t='knot-'+n.replace('_','')
    r=pinch.search(t,30)
    found+=bool(r['hits']); print(n,bool(r['hits']),r['diagrams'],r['hits'][0][0] if r['hits'] else '')
print('found',found,'of',len(sample))
fp=0
for n in [m for m in random.sample(twos,40) if 'a' in m or 'n' in m][:15]:
    r=pinch.search('knot-'+n.replace('_',''),30); fp+=bool(r['hits'])
print('false positives on gamma4=2 knots:',fp)
