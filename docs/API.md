# Operations

Written by `python scripts/make_api_doc.py` from the contract files, which are the source. The access column is what the contract declares; a server may ask for less or more according to its settings.

## Server (HTTP)

File: `openapi/nexuswave-server.openapi.json`.

| Method | Path | Access | Summary |
|---|---|---|---|
| GET | `/healthz` | none declared | Liveness |
| GET | `/api/v1/info` | none or read token | Name and version |
| GET | `/api/v1/nodes` | none or read token | Known nodes |
| GET | `/api/v1/chain` | none or read token | Status of the audio chain of each node: level, clock drift, RTP counters, peak limiter and RDS |
| POST | `/api/v1/messages` | ingest token | Ingest one message of the contract |
| GET | `/api/v1/update` | session or administrator token | Installed versions, staged plan, job and history of updates |
| POST | `/api/v1/update/check` | session or administrator token | Download and verify the newest GitHub release; installs nothing |
| POST | `/api/v1/update/package` | session or administrator token | Upload a signed package and verify it; installs nothing |
| POST | `/api/v1/update/apply` | session or administrator token | Install the staged plan; `confirm` repeats the name of the component |
| POST | `/api/v1/update/rollback` | session or administrator token | Go back to the version that ran before |
| POST | `/api/v1/login` | none declared | Sign in; `code` is that of the authenticator application or a recovery code; answers a session token, the role, whether a second factor is on and, after a recovery code, `recovery_codes_left` |
| POST | `/api/v1/logout` | session | End the session |
| GET | `/api/v1/me` | session | The own account, with `recovery_codes_left` |
| POST | `/api/v1/me/password` | session | Change the own password |
| POST | `/api/v1/me/2fa` | session | A new secret for the second factor; it does nothing until confirmed |
| POST | `/api/v1/me/2fa/confirm` | session | Turn the second factor on with a code of the new secret |
| POST | `/api/v1/me/2fa/recovery` | session | New recovery codes in place of the old ones |
| POST | `/api/v1/me/2fa/disable` | session | Turn the second factor off |
| GET | `/api/v1/users` | session or administrator token | The accounts, without hashes or secrets |
| POST | `/api/v1/users` | session or administrator token | A new account; the role is admin, technician, operator or observer |
| PATCH | `/api/v1/users/{name}` | session or administrator token | Another role or password, or second factor reset; signs the account out |
| DELETE | `/api/v1/users/{name}` | session or administrator token | Remove an account |
| GET | `/api/v1/audit` | session or administrator token | Who did what, newest first: `persistent` and `entries` |
| POST | `/api/v1/backup` | session or administrator token | The accounts and the node list, encrypted with the passphrase |
| POST | `/api/v1/restore` | session or administrator token | Put a backup in place; `confirm` is the word restore |
| GET | `/api/v1/system` | session or administrator token | Version, uptime, machine figures and health: `system` and `health` |
| GET | `/api/v1/system/logs` | session or administrator token | The last lines of the server since it started, oldest first: `lines` |
| GET | `/api/v1/system/diagnostics` | session or administrator token | A diagnostics file without secrets, account names or network addresses |
| POST | `/api/v1/system/restart` | session or administrator token | Saves and ends the server so that the service manager starts it again; off unless the server is set for it |
| GET | `/api/v1/alarms` | none or read token | Active alarms and the latest changes, newest first, from the `node.alarm.event` messages received |
| POST | `/api/v1/alarms/acknowledge` | session or administrator token | Acknowledge an active alarm; it stays active until it is cleared |
| POST | `/api/v1/nodes/{node_id}/commands` | session or administrator token | Send an order to a node over MQTT; the node answers ACK or NACK and then done or failed |
| GET | `/api/v1/commands` | session or administrator token | The latest orders and what became of them, newest first |

## Node (HTTP)

File: `openapi/nexuswave-node.openapi.json`.

| Method | Path | Access | Summary |
|---|---|---|---|
| GET | `/api/v1/identity` | none declared | node.identity |
| GET | `/api/v1/capabilities` | none declared | node.capabilities |
| GET | `/api/v1/health` | none declared | node.health |
| GET | `/api/v1/config` | none declared | node.config.get |
| PUT | `/api/v1/config` | none declared | node.config.apply |
| POST | `/api/v1/command` | none declared | node.command |
| POST | `/api/v1/update` | none declared | node.update |

## Events

File: `asyncapi/nexuswave-events.asyncapi.json`.

| Channel | Address | Description |
|---|---|---|
| nodeMessage | `nexuswave/{nodeId}/{channel}` | Envelope messages of a node. The channel chain is not one of them: it carries the bare chain status (see chainStatus). Alarms use the channel node/alarm/event (payload alarm of NEXUSWAVE-CORE, whose optional node_id names the node it is about). Orders use node/command (payload command; destination is the node; msg_id equals request_id) and the node answers on node/command/result with correlation_id set to that request_id, result ack or nack and later done or failed, and an optional reason in the payload; an order past its expires_ms is refused with nack. |
| serverEvents | `/api/v1/events` |  |
| chainStatus | `nexuswave/{nodeId}/chain` | Status of the audio chain of one node, published by the node on a fixed period. The payload is one JSON object with the fields of ChainNode (the same as one element of GET /api/v1/chain), not an envelope. Published with QoS 1 and retained, so a reader that connects late gets the last status at once. The period is a setting of the node (chain_period_ms in its settings file). A reader takes a node as gone when its updated_ms is older than x-nexuswave-stale-after-ms. |
