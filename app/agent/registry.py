from app.tools.cpu import get_cpu_info
from app.tools.memory import get_memory_info
from app.tools.storage import get_storage_info
from app.tools.gpu import get_gpu_info
from app.tools.system import get_motherboard_info,get_ram_upgrade_info,get_network_info,get_os_info

class ToolRegistry:
    def __init__(self): self.tools={'get_cpu_info':get_cpu_info,'get_memory_info':get_memory_info,'get_storage_info':get_storage_info,'get_gpu_info':get_gpu_info,'get_motherboard_info':get_motherboard_info,'get_ram_upgrade_info':get_ram_upgrade_info,'get_network_info':get_network_info,'get_os_info':get_os_info}
    @property
    def names(self): return tuple(self.tools)
    def execute(self,name,args=None):
        if name not in self.tools: raise ValueError('Tool is not allow-listed.')
        if args not in (None,{}): raise ValueError('Arguments are not accepted by this inspection tool.')
        return self.tools[name]()

def select_tools(q):
    q=q.lower(); out=[]
    def add(x):
        if x not in out: out.append(x)
    if any(x in q for x in ['ram','memory','upgrade','slot']):
        add('get_memory_info')
        if any(x in q for x in ['upgrade','slot','maximum','max']): add('get_ram_upgrade_info'); add('get_motherboard_info')
    if any(x in q for x in ['cpu','processor','core','thread','generation']): add('get_cpu_info')
    if any(x in q for x in ['ssd','hdd','storage','disk','nvme','sata']): add('get_storage_info')
    if any(x in q for x in ['gpu','graphics','graphic']): add('get_gpu_info')
    if any(x in q for x in ['motherboard','bios']): add('get_motherboard_info')
    if any(x in q for x in ['network','wifi','wi-fi','ethernet']): add('get_network_info')
    if any(x in q for x in ['linux','distribution','operating system','kernel',' os']): add('get_os_info')
    return (out or ['get_cpu_info','get_memory_info','get_storage_info','get_gpu_info'])[:4]
