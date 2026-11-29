# capture every section of the L build (regress.py's capture, into shots/secs/<tag>/) for review
import sys, asyncio
from pathlib import Path
sys.path.insert(0, '/home/claude/north-star/tools')
import regress
tag = sys.argv[1]; widths = [int(x) for x in sys.argv[2:]] or [1440, 390]
asyncio.run(regress.capture('/home/claude/vault-new/09-Prototypes/north-star-v2/l/index.html', Path(f'/home/claude/north-star/work-full-l/shots/secs/{tag}'), widths))
