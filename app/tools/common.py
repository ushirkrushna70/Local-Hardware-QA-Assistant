import shutil, subprocess
from datetime import datetime, timezone

def run_readonly(command, args=(), timeout=8):
    if not command or '/' in command or command in {'sh','bash','zsh','cmd','powershell'}: return None
    exe = shutil.which(command)
    if not exe: return None
    try:
        p = subprocess.run([exe, *list(args)], capture_output=True, text=True, timeout=timeout, check=False, shell=False, env={'PATH':'/usr/sbin:/usr/bin:/sbin:/bin','LANG':'C'})
        return p.stdout.strip() if p.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired, ValueError): return None

def stamp(): return datetime.now(timezone.utc).isoformat()
