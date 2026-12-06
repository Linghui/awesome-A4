CREATE TABLE IF NOT EXISTS votes (
  printable TEXT NOT NULL,
  voter_hash TEXT NOT NULL,
  PRIMARY KEY (printable, voter_hash)
) WITHOUT ROWID;
--> statement-breakpoint
CREATE TABLE IF NOT EXISTS write_budget (
  bucket INTEGER NOT NULL,
  key TEXT NOT NULL,
  used INTEGER NOT NULL,
  PRIMARY KEY (bucket,key)
) WITHOUT ROWID;
--> statement-breakpoint
CREATE TABLE IF NOT EXISTS salts (
  bucket INTEGER PRIMARY KEY,
  salt TEXT NOT NULL
);
