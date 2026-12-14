import pytest
from app.tools.memory import get_memory_info
from app.agent.registry import ToolRegistry,select_tools
from app.agent.assistant import HardwareAssistant

def test_memory_parser():
 d=get_memory_info('MemTotal: 16777216 kB\nMemFree: 4194304 kB\nMemAvailable: 8388608 kB\n')
 assert d['total_ram_gb']==16 and d['available_ram_gb']==8 and d['used_ram_gb']==8

def test_unknown_tool_rejected():
 with pytest.raises(ValueError): ToolRegistry().execute('run_shell_command',{'command':'id'})

def test_args_rejected():
 with pytest.raises(ValueError): ToolRegistry().execute('get_memory_info',{'cmd':'id'})

def test_router():
 assert select_tools('Which CPU?')==['get_cpu_info']
 assert 'get_storage_info' in select_tools('Is this NVMe SSD?')
 assert 'get_gpu_info' in select_tools('Which GPU?')
 assert 'get_ram_upgrade_info' in select_tools('Can I upgrade RAM?')

class FakeRegistry:
 def execute(self,n,a): return {'total_ram_gb':8,'used_ram_gb':4,'available_ram_gb':4}

def test_assistant_answer_and_history():
 a=HardwareAssistant(FakeRegistry()); r=a.ask('How much RAM?')
 assert '8 GB' in r['answer'] and len(a.history)==1
