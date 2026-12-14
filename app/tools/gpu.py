from app.tools.common import run_readonly, stamp

def get_gpu_info():
    raw=run_readonly('lspci',[],6); g=[]
    if raw:
        g=[s.strip() for s in raw.splitlines() if any(x in s.lower() for x in ['vga compatible controller','3d controller','display controller'])]
    return {'gpus':g,'status':'ok' if raw else 'unavailable','source':['lspci'],'collected_at':stamp()}
