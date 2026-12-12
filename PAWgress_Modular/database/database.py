import sqlite3, json; from pathlib import Path
class Database:
    def __init__(self, path=None, legacy=None):
        self.path = Path(path) if path else Path(__file__).with_name('pawgress.db')
        legacy = Path(legacy) if legacy else Path.home() / 'pawgress_accounts.json'
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS accounts (email TEXT PRIMARY KEY, record TEXT NOT NULL)')
            if not db.execute('SELECT 1 FROM accounts LIMIT 1').fetchone() and legacy.exists():
                self._write(db, json.loads(legacy.read_text(encoding='utf-8')))
    def _write(self, db, accounts):
        db.executemany('INSERT OR REPLACE INTO accounts VALUES (?, ?)', [(email,json.dumps(record)) for email,record in accounts.items()])
    def load(self):
        with sqlite3.connect(self.path) as db: return {email:json.loads(record) for email,record in db.execute('SELECT email,record FROM accounts')}
    def save(self, accounts):
        with sqlite3.connect(self.path) as db: self._write(db,accounts)
