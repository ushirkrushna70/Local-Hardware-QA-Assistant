from pathlib import Path
import platform
from app.tools.common import run_readonly, stamp

def get_motherboard_info():
    b=Path('/sys/class/dmi/id/')
    def read(n):
        try: return (b/n).read_text().strip() or None
        except OSError: return None
    d={'manufacturer':read('board_vendor'),'model':read('board_name'),'product_name':read('product_name'),'bios_version':read('bios_version')}
    d.update(source=['/sys/class/dmi/id'],status='ok' if any(d.values()) else 'unavailable',collected_at=stamp()); return d

def get_ram_upgrade_info():
    raw=run_readonly('dmidecode',['--type','memory'],8); slots=[]; current={}; maximum=None
    if raw:
        for line in raw.splitlines():
            s=line.strip()
            if s.startswith('Maximum Capacity:'): maximum=s.split(':',1)[1].strip()
            elif s.startswith('Memory Device'):
                if current: slots.append(current)
                current={}
            elif ':' in s:
                k,v=s.split(':',1)
                if k in {'Size','Locator','Type','Speed'}: current[k.lower()]=v.strip()
        if current: slots.append(current)
    populated=[x for x in slots if x.get('size') and x['size'].lower()!='no module installed']
    return {'slots_detected':len(slots) if raw else None,'populated_slots':len(populated) if raw else None,'modules':populated,'maximum_capacity':maximum,'note':None if raw else 'Detailed slot data unavailable; dmidecode may require permission.','source':['dmidecode (if permitted)'],'collected_at':stamp()}

def get_network_info():
    raw=run_readonly('ip',['-brief','link'],5); a=[]
    if raw:
        for s in raw.splitlines():
            p=s.split()
            if len(p)>=2 and p[0]!='lo': a.append({'interface':p[0],'state':p[1]})
    return {'adapters':a,'status':'ok' if raw else 'unavailable','source':['ip -brief link'],'collected_at':stamp()}

def get_os_info():
    d={}
    try:
        for s in Path('/etc/os-release').read_text().splitlines():
            if '=' in s:
                k,v=s.split('=',1); d[k]=v.strip('"')
    except OSError: pass
    return {'distribution':d.get('PRETTY_NAME'),'version':d.get('VERSION_ID'),'kernel':platform.release(),'architecture':platform.machine(),'source':['/etc/os-release','platform'],'collected_at':stamp()}
