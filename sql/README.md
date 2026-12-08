# SQL
- Number files in run order: `001_create_tables.sql`, `002_seed.sql`.
- Connection string comes from `DATABASE_URL` in `.env`.
- Run with `psql "$DATABASE_URL" -f sql/001_create_tables.sql` or from Python (SQLAlchemy / psycopg).
