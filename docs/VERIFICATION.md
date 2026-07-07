# Verification

## Per-feature verification

Every feature must end with a fresh run of:

```bash
./scripts/agent_check.sh
```

and an evidence block appended to `docs/PROGRESS.md`:

```
### <feature id> — <YYYY-MM-DD HH:MM>
- commands run:
  - ...
- observed output (excerpt):
  - ...
- acceptance criteria: pass / fail (per item)
- blocker: none | <description>
```

## Standard verification commands

```bash
# Stack health
docker compose -p odoo_fashion ps
docker compose -p odoo_fashion logs --tail=200 odoo

# Odoo reachability
curl -fsS -o /dev/null -w "%{http_code}\n" http://localhost:8070/web/login

# Module update
./scripts/update-module.sh fashion_ai_sales --install

# Isolation
docker ps --format '{{.Names}}' | grep -qx odoo-document-ai
docker network ls --format '{{.Name}}' | grep -qx odoo_default
ls /home/khoa/Company/odoo/docker-compose.yml   # legacy file must exist

# Self check
./scripts/agent_check.sh
```

## What "logs are clean" means

No line matching:

```
Traceback (most recent call last):
CRITICAL
odoo.addons.<our_module> ... ERROR
```

within the last 200 log lines. Werkzeug access logs are fine.

## How a feature is marked done

`docs/FEATURE_LIST.json` `features[i].status` becomes `"done"` only
after:
1. `agent_check.sh` exit code is 0.
2. The corresponding PROGRESS entry is present.
3. Every acceptance criterion in the feature has a real "pass" note
   (not "should pass").