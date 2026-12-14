import json
from app.tools.common import run_readonly, stamp

def get_storage_info():
    raw=run_readonly('lsblk',['-J','-b','-o','NAME,TYPE,SIZE,MODEL,TRAN,FSTYPE,MOUNTPOINT'],6); devices=[]
    if raw:
        try:
            for x in json.loads(raw).get('blockdevices',[]):
                if x.get('type')=='disk':
                    t=x.get('tran'); devices.append({'device':x.get('name'),'model':x.get('model'),'capacity_gb':round(int(x['size'])/1024**3,2) if x.get('size') else None,'transport':t,'device_type':{'nvme':'NVMe transport reported','sata':'SATA transport reported'}.get(t,'unknown'),'filesystem':x.get('fstype'),'mountpoint':x.get('mountpoint')})
        except (ValueError,TypeError,KeyError): devices=[]
    return {'devices':devices,'status':'ok' if raw else 'unavailable','source':['lsblk -J'],'collected_at':stamp()}
