import json, os, hashlib, hmac, secrets, uuid
from pathlib import Path
from datetime import date
from decimal import Decimal
class Store:
    def __init__(self, path=None):
        self.path=Path(path or Path(__file__).parent/'data'/'records.json')
        self.path.parent.mkdir(parents=True,exist_ok=True)
        self.data=json.loads(self.path.read_text()) if self.path.exists() else {'users':{}}
    def save(self):
        tmp=self.path.with_suffix('.tmp'); tmp.write_text(json.dumps(self.data,indent=2)); os.replace(tmp,self.path)
