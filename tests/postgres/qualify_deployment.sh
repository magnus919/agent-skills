#!/bin/sh
# Runs as the postgres OS user inside an isolated PostgreSQL 19 fixture.
set -eu

sql() {
  psql -XAtq -v ON_ERROR_STOP=1 -d postgres "$@"
}

for attempt in $(seq 1 100); do
  if [ "$(cat /proc/1/comm)" = postgres ] && pg_isready -q -U postgres; then
    break
  fi
  sleep 0.25
done
test "$(cat /proc/1/comm)" = postgres
test "$(sql -c "SELECT current_setting('server_version_num')::integer / 10000")" = 19
printf 'PostgreSQL %s\n' "$(sql -c 'SHOW server_version')"

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

# Check removed-method parsing without reloading an invalid file.
hba="$PGDATA/pg_hba.conf"
cp "$hba" "$work/hba.original"
printf '\nhost all all 192.0.2.1/32 radius\n' >> "$hba"
test "$(sql -c "SELECT count(*) FROM pg_hba_file_rules WHERE error ILIKE '%radius%'")" = 1
cp "$work/hba.original" "$hba"

# Credentials are used only in the isolated fixture.
auth_password=$(openssl rand -hex 24)
sql -c "SET password_encryption = 'md5'" \
  -c "CREATE ROLE catalog_auth LOGIN PASSWORD '$auth_password'"

set_auth_rule() {
  {
    printf 'host all catalog_auth 127.0.0.1/32 %s\n' "$1"
    cat "$work/hba.original"
  } > "$hba"
  test "$(sql -c 'SELECT pg_reload_conf()')" = t
  sleep 1
}

auth_connection() {
  PGPASSWORD="$1" psql -XAtqw -v ON_ERROR_STOP=1 \
    -d 'host=127.0.0.1 user=catalog_auth dbname=postgres sslmode=disable' \
    -c 'SELECT current_user'
}

set_auth_rule md5
test "$(auth_connection "$auth_password" 2>"$work/md5-warning")" = catalog_auth
grep -Eiq 'md5.*deprecat' "$work/md5-warning"
sql -c "SET password_encryption = 'scram-sha-256'" \
  -c "ALTER ROLE catalog_auth PASSWORD '$auth_password'"
set_auth_rule scram-sha-256
test "$(auth_connection "$auth_password")" = catalog_auth
if auth_connection "invalid-$auth_password" >"$work/bad-auth" 2>&1; then
  echo "Unexpectedly accepted invalid credentials" >&2
  exit 1
fi
grep -qi 'password authentication failed' "$work/bad-auth"
printf '%s\n' 'Verified RADIUS removal and live MD5-to-SCRAM transition'

# Validate certificate identity with libpq using two names on one endpoint.
for label in default primary replica; do
  openssl req -x509 -newkey rsa:2048 -nodes -days 1 \
    -subj "/CN=$label.catalog.test" -addext "subjectAltName=DNS:$label.catalog.test" \
    -keyout "$PGDATA/$label.key" -out "$PGDATA/$label.crt" >"$work/cert-generation" 2>&1
  chmod 600 "$PGDATA/$label.key"
done
cat "$PGDATA/primary.crt" "$PGDATA/replica.crt" "$PGDATA/default.crt" > "$work/certificates.pem"
{
  printf 'primary.catalog.test %s/primary.crt %s/primary.key\n' "$PGDATA" "$PGDATA"
  printf 'replica.catalog.test %s/replica.crt %s/replica.key\n' "$PGDATA" "$PGDATA"
} > "$PGDATA/pg_hosts.conf"
sql -c "ALTER SYSTEM SET ssl_cert_file = 'default.crt'" \
  -c "ALTER SYSTEM SET ssl_key_file = 'default.key'" \
  -c 'ALTER SYSTEM SET ssl = on' \
  -c 'SELECT pg_reload_conf()'
sleep 1
test "$(sql -c 'SHOW ssl' -c 'SHOW ssl_sni')" = "$(printf 'on\non')"

connect_tls() {
  PGPASSWORD="$auth_password" psql -XAtqw -v ON_ERROR_STOP=1 \
    -d "host=$1 hostaddr=127.0.0.1 dbname=postgres user=catalog_auth sslmode=verify-full sslrootcert=$work/certificates.pem" \
    -c 'SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()'
}

test "$(connect_tls primary.catalog.test)" = t
test "$(connect_tls replica.catalog.test)" = t
if connect_tls unexpected.catalog.test >"$work/bad-host" 2>&1; then
  echo "Unexpectedly accepted a hostname without a matching certificate" >&2
  exit 1
fi
printf '%s\n' 'Verified both SNI hostnames and rejected an unexpected hostname'

sql <<'SQL'
CREATE ROLE catalog_backup LOGIN;
GRANT pg_read_all_data TO catalog_backup;
CREATE TABLE backup_rows (id int PRIMARY KEY);
INSERT INTO backup_rows VALUES (1), (2);
ALTER TABLE backup_rows ENABLE ROW LEVEL SECURITY;
CREATE POLICY limited_export ON backup_rows FOR SELECT TO catalog_backup USING (id = 1);
SELECT lo_from_bytea(90001, convert_to('catalog-large-object', 'UTF8'));
SQL

test "$(sql -U catalog_backup -c 'SELECT id FROM backup_rows')" = 1
test "$(sql -U catalog_backup -c "SELECT convert_from(lo_get(90001), 'UTF8')")" = catalog-large-object
if pg_dump -U catalog_backup --table=backup_rows postgres >"$work/full.sql" 2>"$work/full-error"; then
  echo "Unexpectedly accepted a full dump without required row access" >&2
  exit 1
fi
grep -qi 'row-level security' "$work/full-error"
pg_dump -U catalog_backup --table=backup_rows --large-objects --enable-row-security \
  --inserts postgres > "$work/limited.sql"
createdb catalog_restore_probe
psql -Xq -v ON_ERROR_STOP=1 -d catalog_restore_probe < "$work/limited.sql"
test "$(psql -XAtq -d catalog_restore_probe -c 'SELECT id FROM backup_rows')" = 1
test "$(psql -XAtq -d catalog_restore_probe -c "SELECT convert_from(lo_get(90001), 'UTF8')")" = catalog-large-object
printf '%s\n' 'Verified RLS exclusion and large-object restoration under the backup role'
