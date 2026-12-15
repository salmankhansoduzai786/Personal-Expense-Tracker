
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

    def register(self,user,password):
        user=user.strip().lower()
        if not user or len(password)<8 or user in self.data['users']: return False
        salt=secrets.token_hex(16); self.data['users'][user]={'salt':salt,'hash':self.digest(password,salt),'rows':[],'budgets':{}}; self.save(); return True

    @staticmethod
    def digest(password,salt): return hashlib.pbkdf2_hmac('sha256',password.encode(),bytes.fromhex(salt),200000).hex()

    def login(self,user,password):
        u=self.data['users'].get(user.strip().lower()); return bool(u and hmac.compare_digest(u['hash'],self.digest(password,u['salt'])))

    def account(self,user): return self.data['users'][user]

    def put(self,user,kind,amount,category,day,note,ident=None):
        cents=int(Decimal(str(amount)).quantize(Decimal('.01'))*100)
        if cents<=0: raise ValueError('Amount must be positive')
        date.fromisoformat(str(day)); rows=self.account(user)['rows']; row={'id':ident or uuid.uuid4().hex,'Type':kind,'Amount':cents/100,'Category':category,'Date':str(day),'Note':note}
        rows[:]=[r for r in rows if r['id']!=row['id']]+[row]; self.save()

    def delete(self,user,ident):
        a=self.account(user); a['rows']=[r for r in a['rows'] if r['id']!=ident]; self.save()

    def budget(self,user,month,amount): self.account(user)['budgets'][month]=amount; self.save()

    def goal(self,user,name,target,saved):
        if target<=0 or saved<0: raise ValueError('Invalid goal amounts')
        self.account(user).setdefault('goals',{})[name]={'target':target,'saved':saved}; self.save()

    def remove_goal(self,user,name):
        self.account(user).setdefault('goals',{}).pop(name,None); self.save()
