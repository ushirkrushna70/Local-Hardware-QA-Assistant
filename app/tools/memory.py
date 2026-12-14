from app.tools.common import stamp

def get_memory_info(text=None):
    if text is None:
        try: text=open('/proc/meminfo',encoding='utf-8').read()
        except OSError: text=''
    d={}
    for line in text.splitlines():
        if ':' in line:
            k,v=line.split(':',1); p=v.strip().split()
            if p and p[0].isdigit(): d[k]=int(p[0])*1024
    total=d.get('MemTotal'); avail=d.get('MemAvailable'); free=d.get('MemFree'); used=max(total-avail,0) if total is not None and avail is not None else None
    gb=lambda n: round(n/1024**3,2) if n is not None else None
    return {'total_ram_gb':gb(total),'used_ram_gb':gb(used),'available_ram_gb':gb(avail),'free_ram_gb':gb(free),'usage_percent':round(used/total*100,1) if used is not None and total else None,'source':['/proc/meminfo'],'collected_at':stamp()}
