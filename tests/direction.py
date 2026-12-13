import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from direction import plan,ROLES
s='Masih bingung?\nBarang sering hilang.\nCoba ini.\nSusun per kategori.\nCek ukurannya.'
p=list(plan({'script':s,'emotion':'ceria'}))
assert tuple(x['role'] for x in p)==ROLES
assert p[0]['rate']>p[1]['rate'] and p[2]['pitch']>p[3]['pitch']
assert len(list(plan({'script':'Coba ini!'})))==1
print('PASS direction')
