import platform
from app.tools.common import run_readonly, stamp

def get_cpu_info():
    raw=run_readonly('lscpu', timeout=5); d={}
    if raw:
        for line in raw.splitlines():
            if ':' in line:
                k,v=line.split(':',1); d[k.strip().lower()]=v.strip()
    def num(x):
        try: return int(x) if x else None
        except ValueError: return None
    cores=num(d.get('core(s) per socket')); sockets=num(d.get('socket(s)'))
    return {'cpu_model':d.get('model name') or d.get('model'),'vendor':d.get('vendor id'),'architecture':d.get('architecture') or platform.machine(),'cores':cores*sockets if cores and sockets else cores,'threads':num(d.get('cpu(s)')),'source':['lscpu'] if raw else ['platform'],'collected_at':stamp()}
