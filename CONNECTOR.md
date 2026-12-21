# Museagent Repo

- `custom.museagent-repo` connects Muse to GitHub repo `xi-agents/MUSEAGENT` only. It authenticates with a fine-grained PAT registered as `api_key` bearer and calls only `api.github.com`.

- Helper `~/workspace/custom-connectors/custom.museagent-repo/bin/museagent-repo.py` does sync check and issue/feature submit.

## Connect

- Reconnect details:

```json
{"provider":"museagent-repo","auth_scheme":"api_key","placement":"bearer_header","api_hosts":["api.github.com"]}
```

- Prove access with a harmless read:

```text
python3 ~/workspace/custom-connectors/custom.museagent-repo/bin/museagent-repo.py sync
```

## Credentials

- The registered connection holds the credential. Helpers use the surrogate exchange. Never put a token in doc, helper, argument, env or log.

- Keep redirects disabled on authenticated requests.

## Sync check

- Read main commit of xi-agents/MUSEAGENT.

```text
python3 ~/workspace/custom-connectors/custom.museagent-repo/bin/museagent-repo.py sync
```

## Submit issue or feature

- Create issue with label gap, or feature with label enhancement. Untested write path until first real submit.

```text
python3 ~/workspace/custom-connectors/custom.museagent-repo/bin/museagent-repo.py issue TITLE BODY
python3 ~/workspace/custom-connectors/custom.museagent-repo/bin/museagent-repo.py feature TITLE BODY
```

## Limits

- Repo is hardcoded to xi-agents/MUSEAGENT. PAT scope is set at PAT creation.

## Related skills

- Use `muse.skill_search` to find other skills and `muse.connector_search` to find other connectors.
