import os, requests
from app.agent.registry import ToolRegistry,select_tools

def format_evidence(results):
    lines=[]
    for n,d in results.items():
        if n=='get_memory_info': lines.append(f"RAM total: {d.get('total_ram_gb')} GB; used: {d.get('used_ram_gb')} GB; available: {d.get('available_ram_gb')} GB.")
        elif n=='get_cpu_info': lines.append(f"CPU: {d.get('cpu_model') or 'not determined'}; cores: {d.get('cores')}; threads: {d.get('threads')}; architecture: {d.get('architecture')}.")
        elif n=='get_storage_info': lines.extend([f"Disk {x.get('device')}: {x.get('model')}, {x.get('capacity_gb')} GB, transport {x.get('transport') or 'unknown'}." for x in d.get('devices',[])] or ['Storage details unavailable from lsblk.'])
        elif n=='get_gpu_info': lines.append('GPU: '+'; '.join(d.get('gpus',[])) if d.get('gpus') else 'GPU could not be determined from lspci.')
        elif n=='get_ram_upgrade_info': lines.append(f"RAM slots populated: {d.get('populated_slots')}; detected: {d.get('slots_detected')}; maximum: {d.get('maximum_capacity') or 'unknown'}. {d.get('note') or ''}")
        elif n=='get_motherboard_info': lines.append(f"Motherboard: {d.get('manufacturer') or 'unknown'} {d.get('model') or ''}; BIOS {d.get('bios_version') or 'unknown'}.")
        elif n=='get_network_info': lines.append('Network adapters: '+(', '.join(x['interface']+' '+x['state'] for x in d.get('adapters',[])) or 'unavailable'))
        elif n=='get_os_info': lines.append(f"OS: {d.get('distribution') or 'unknown'}; kernel {d.get('kernel')}; architecture {d.get('architecture')}.")
    return '\n'.join(lines) or "I couldn't determine this from available system information."

class HardwareAssistant:
    def __init__(self,registry=None): self.registry=registry or ToolRegistry(); self.history=[]
    def ask(self,question):
        tools=select_tools(question); data={n:self.registry.execute(n,{}) for n in tools[:4]}; evidence=format_evidence(data); answer=None
        if os.getenv('LLM_MODE','local')=='local':
            try:
                base=os.getenv('OLLAMA_BASE_URL','http://localhost:11434').rstrip('/'); model=os.getenv('OLLAMA_MODEL','llama3.1')
                r=requests.post(base+'/api/generate',json={'model':model,'prompt':'Answer using ONLY this hardware evidence. Unknown means unknown; never guess.\nQuestion: '+question+'\nEvidence: '+evidence,'stream':False},timeout=35)
                if r.ok: answer=r.json().get('response')
            except (requests.RequestException,ValueError): pass
        answer=(answer or evidence).strip(); self.history.append({'question':question,'answer':answer,'tools':tools})
        return {'answer':answer,'tools':tools,'evidence':data}
