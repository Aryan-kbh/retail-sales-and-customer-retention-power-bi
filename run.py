"""Rebuild from the pinned public archive. Run from the repository root."""
import subprocess,sys
for script in ('acquire','analyse','model','report','preview','catalogue'):
    subprocess.run([sys.executable,'scripts/'+script+'.py'],check=True)
