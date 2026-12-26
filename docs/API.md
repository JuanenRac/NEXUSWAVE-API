# Operations

Written by `python scripts/make_api_doc.py` from the contract files, which are the source. The access column is what the contract declares; a server may ask for less or more according to its settings.

## Server (HTTP)

File: `openapi/nexuswave-server.openapi.json`.

| Method | Path | Access | Roles | Summary |
|---|---|---|---|---|
| GET | `/healthz` | none declared | - | Liveness |
| GET | `/api/v1/info` | none or read token or session | any | Name and version |
| GET | `/api/v1/nodes` | none or read token or session | any | Known nodes |
| GET | `/api/v1/chain` | none or read token or session | any | Status of the audio chain of each node: level, clock drift, RTP counters, peak limiter and RDS |
| GET | `/api/v1/history` | none or read token or session | any | The readings the server keeps: one series per node, kind and metric |
| GET | `/api/v1/history/{node_id}` | none or read token or session | any | The history of the readings of one node |
| GET | `/api/v1/history-settings` | none or read token or session | any | How long the readings are kept and how long they can be kept |
| PUT | `/api/v1/history-settings` | session or administrator token | admin, technician | Choose how long the readings are kept |
| POST | `/api/v1/messages` | ingest token | - | Ingest one message of the contract |
| GET | `/api/v1/update` | session or administrator token | admin, technician | Installed versions, staged plan, job and history of updates |
| POST | `/api/v1/update/check` | session or administrator token | admin, technician | Download and verify the newest GitHub release; installs nothing |
| POST | `/api/v1/update/package` | session or administrator token | admin | Upload a signed package and verify it; installs nothing |
| POST | `/api/v1/update/apply` | session or administrator token | admin | Install the staged plan; `confirm` repeats the name of the component |
| POST | `/api/v1/update/rollback` | session or administrator token | admin | Go back to the version that ran before |
| POST | `/api/v1/login` | none declared | - | Sign in; `code` is that of the authenticator application or a recovery code; answers a session token, the role, whether a second factor is on and, after a recovery code, `recovery_codes_left` |
| POST | `/api/v1/logout` | session | any | End the session |
| GET | `/api/v1/me` | session | any | The own account, with `recovery_codes_left` |
| POST | `/api/v1/me/password` | session | any | Change the own password |
| POST | `/api/v1/me/2fa` | session | any | A new secret for the second factor; it does nothing until confirmed |
| POST | `/api/v1/me/2fa/confirm` | session | any | Turn the second factor on with a code of the new secret |
| POST | `/api/v1/me/2fa/recovery` | session | any | New recovery codes in place of the old ones |
| POST | `/api/v1/me/2fa/disable` | session | any | Turn the second factor off |
| GET | `/api/v1/users` | session or administrator token | admin | The accounts, without hashes or secrets |
| POST | `/api/v1/users` | session or administrator token | admin | A new account; the role is admin, technician, operator or observer |
| PATCH | `/api/v1/users/{name}` | session or administrator token | admin | Another role or password, or second factor reset; signs the account out |
| DELETE | `/api/v1/users/{name}` | session or administrator token | admin | Remove an account |
| GET | `/api/v1/audit` | session or administrator token | admin, technician | Who did what, newest first: `persistent` and `entries` |
| POST | `/api/v1/backup` | session or administrator token | admin | The accounts and the node list, encrypted with the passphrase |
| POST | `/api/v1/restore` | session or administrator token | admin | Put a backup in place; `confirm` is the word restore |
| GET | `/api/v1/system` | session or administrator token | admin, technician | Version, uptime, machine figures and health: `system` and `health` |
| GET | `/api/v1/system/logs` | session or administrator token | admin, technician | The last lines of the server since it started, oldest first: `lines` |
| GET | `/api/v1/system/diagnostics` | session or administrator token | admin, technician | A diagnostics file without secrets, account names or network addresses |
| POST | `/api/v1/system/restart` | session or administrator token | admin | Saves and ends the server so that the service manager starts it again; off unless the server is set for it |
| GET | `/api/v1/alarms` | none or read token or session | any | Active alarms and the latest changes, newest first, from the `node.alarm.event` messages received |
| POST | `/api/v1/alarms/acknowledge` | session or administrator token | admin, technician, operator | Acknowledge an active alarm; it stays active until it is cleared |
| GET | `/api/v1/alarm-settings` | none or read token or session | any | The language of the alarm messages for clients that ask for none |
| PUT | `/api/v1/alarm-settings` | session or administrator token | admin, technician | Set the language of the alarm messages (administrator or technician) |
| POST | `/api/v1/nodes/{node_id}/commands` | session or administrator token | admin, technician, operator | Send an order to a node over MQTT; the node answers ACK or NACK and then done or failed; an operator may not send `restart` |
| GET | `/api/v1/commands` | session or administrator token | admin, technician, operator | The latest orders and what became of them, newest first |
| GET | `/api/v1/nodes/{node_id}/rds` | session or administrator token | admin, technician, operator | The RDS settings this server sent last to a node |
| POST | `/api/v1/nodes/{node_id}/rds` | session or administrator token | admin, technician, operator | Send the RDS settings of a station to an RDS node over MQTT; the node checks them and answers like to any order |
| GET | `/api/v1/nodes/{node_id}/rds-live` | session or administrator token | admin, technician, operator | Live texts of the RDS of a node |
| PUT | `/api/v1/nodes/{node_id}/rds-live` | session or administrator token | admin, technician | Set the live texts of a node |
| POST | `/api/v1/nodes/{node_id}/rds-live/sources/{source_id}/value` | session or administrator token | admin, technician, operator | Bring a value to a webhook source |
| POST | `/api/v1/rds-sources/test` | session or administrator token | admin, technician | Try a source |
| POST | `/api/v1/rds-live/preview` | session or administrator token | admin, technician | What the live texts would be at another moment |
| GET | `/api/v1/nodes/{node_id}/power-schedule` | none or read token or session | any | Power timetable of a transmitter and the level it asks for |
| PUT | `/api/v1/nodes/{node_id}/power-schedule` | session or administrator token | admin, technician | Set the power timetable of a transmitter |
| GET | `/api/v1/redundancy` | none or read token or session | any | State of each main and backup chain: selected leg, mode, locks and health of the legs |
| GET | `/api/v1/redundancy/{chain_id}/events` | none or read token or session | any | The switching events of one chain, oldest first |
| POST | `/api/v1/redundancy/{chain_id}/override` | session or administrator token | admin, technician, operator | Select the main or backup leg by hand and stop automatic switching |
| POST | `/api/v1/redundancy/{chain_id}/release` | session or administrator token | admin, technician, operator | End the manual override; automatic switching starts its waiting times again |
| POST | `/api/v1/redundancy/{chain_id}/unlock` | session or administrator token | admin, technician, operator | Clear the flapping and split brain locks of a chain |
| GET | `/api/v1/automation` | none or read token or session | any | Source and profile that the schedule, the silence fallback or a person select now |
| GET | `/api/v1/automation/schedule` | none or read token or session | any | The schedule: sources, profiles, default, calendar entries and silence fallback |
| PUT | `/api/v1/automation/schedule` | session or administrator token | admin, technician | Replace the schedule |
| GET | `/api/v1/automation/history` | none or read token or session | any | Changes of source and profile, overrides and silence fallback, oldest first |
| POST | `/api/v1/automation/override` | session or administrator token | admin, technician, operator | Select a source and a profile by hand |
| POST | `/api/v1/automation/release` | session or administrator token | admin, technician, operator | End the manual override |
| GET | `/api/v1/emission` | none or read token or session | any | What was on air, period by period |
| POST | `/api/v1/nodes/{node_id}/power` | session or administrator token | admin, technician | Send one power setpoint to the node of a transmitter |
| GET | `/api/v1/emission/settings` | none or read token or session | any | Whether the silences the nodes report are recorded |
| PUT | `/api/v1/emission/settings` | session or administrator token | admin, technician | Switch the recording of silences on or off |
| GET | `/api/v1/pairing-settings` | session or administrator token | admin, technician | The switches of pairing by QR and of discovery on the network |
| PUT | `/api/v1/pairing-settings` | session or administrator token | admin | Switch pairing by QR or discovery on or off |
| POST | `/api/v1/pairing/code` | session or administrator token | admin | A code of one use and five minutes for the QR that sets up the app of a phone |
| GET | `/api/v1/pairing/{code}` | none declared | - | What a code opens, once; no session |
| GET | `/api/v1/rds-alerts` | none or read token or session | any | The server switches of traffic messages and emergency warnings, and the warnings that are on |
| PUT | `/api/v1/rds-alerts` | session or administrator token | admin | Switch the sending of traffic messages or of emergency warnings on or off |
| POST | `/api/v1/nodes/{node_id}/rds-warning/end` | session or administrator token | admin, technician, operator | End the emergency alarm or test that is on at an RDS node |
| GET | `/api/v1/network` | none or read token or session | any | The network readings of the nodes |
| PUT | `/api/v1/network` | session or administrator token | admin, technician | Switch the warning of one network path down on or off |
| GET | `/api/v1/notices` | session or administrator token | admin | The e-mail and Telegram channels |
| PUT | `/api/v1/notices` | session or administrator token | admin | Change the e-mail or Telegram channel |
| POST | `/api/v1/notices/test` | session or administrator token | admin | Send a test notice by one channel |
| POST | `/api/v1/notices/report` | ingest token | - | Send a report by the channels that are on |
| GET | `/api/v1/update/system` | session or administrator token | admin, technician | The Debian packages of the machine: the last check or upgrade |
| POST | `/api/v1/update/system/check` | session or administrator token | admin, technician | Ask apt what an upgrade of the system would change; installs nothing |
| POST | `/api/v1/update/system/upgrade` | session or administrator token | admin | Upgrade exactly the Debian packages of the list that was seen; never a new release of the distribution and never a restart |
| GET | `/api/v1/node-firmware` | session or administrator token | admin, technician | The staged image of a node, the send in course and the last ones |
| POST | `/api/v1/node-firmware/image` | session or administrator token | admin | Upload a signed node image and verify it; sends nothing |
| POST | `/api/v1/node-firmware/send` | session or administrator token | admin | Send the staged image to one node through its web panel; `confirm` repeats the node id |
| GET | `/api/v1/processor` | none or read token or session | any | The audio processor: switch, settings, presets and readings |
| PUT | `/api/v1/processor` | session or administrator token | admin, technician | Switch, bypass or set the audio processor |
| POST | `/api/v1/processor/presets` | session or administrator token | admin, technician | Keep the settings in use as a preset |
| DELETE | `/api/v1/processor/presets/{name}` | session or administrator token | admin, technician | Delete a preset |
| GET | `/api/v1/time` | none or read token or session | any | The clock of the screens: time, zone and where the time comes from |
| PUT | `/api/v1/time` | session or administrator token | admin, technician | Set the time zone or the internet time of the clock of the screens |
| GET | `/api/v1/time/zones` | none or read token or session | any | The time zones that can be chosen |
| GET | `/api/v1/audio/points` | none or read token or session | any | The measuring points of the audio path |
| PUT | `/api/v1/audio/listen` | session or administrator token | admin, technician | Switch listening |
| GET | `/api/v1/audio/listen/{point}` | session or administrator token | admin, technician, operator | Listen at a point of the audio path |
| POST | `/api/v1/nodes/{node_id}/frequency` | session or administrator token | admin, technician | Send the FM frequency to the node of a transmitter |

### Server error codes

The `error` of an answer that is not a success. A client treats a code it does not know by its HTTP status.

| Code | Status | Operations |
|---|---|---|
| `admin_disabled` | 503 | 59 |
| `already_on` | 409 | 1 |
| `bad_address` | 400 | 1 |
| `bad_backup` | 400 | 1 |
| `bad_certificate` | 400 | 1 |
| `bad_fingerprint` | 400 | 1 |
| `bad_node` | 400 | 1 |
| `bad_package` | 422 | 2 |
| `bad_password` | 400 | 1 |
| `bad_signature` | 422 | 3 |
| `bad_signature_file` | 422 | 1 |
| `built_in` | 409 | 2 |
| `busy` | 409 | 12 |
| `code_required` | 401 | 1 |
| `conflict` | 409 | 1 |
| `download_failed` | 502 | 1 |
| `ews_disabled` | 403 | 1 |
| `ews_invalid` | 400 | 1 |
| `exists` | 409 | 1 |
| `fault` | 409 | 1 |
| `forbidden` | 403 | 59 |
| `full` | 409 | 3 |
| `hash_mismatch` | 422 | 3 |
| `helper_unavailable` | 503 | 11 |
| `ingest_disabled` | 503 | 2 |
| `interlock` | 409 | 1 |
| `invalid_json` | 400 | 10 |
| `last_admin` | 409 | 4 |
| `listen_off` | 409 | 1 |
| `mute` | 409 | 1 |
| `new_distribution` | 409 | 1 |
| `no_audio` | 409 | 1 |
| `no_broker` | 503 | 12 |
| `no_key` | 422 | 1 |
| `no_plan` | 409 | 3 |
| `no_storage` | 503 | 15 |
| `node_firmware_off` | 403 | 2 |
| `not_confirmed` | 400, 409 | 9 |
| `not_found` | 404 | 22 |
| `not_installed` | 409 | 2 |
| `not_newer` | 409 | 2 |
| `not_on` | 409 | 1 |
| `nothing_to_go_back_to` | 409 | 1 |
| `payload_too_large` | 413 | 46 |
| `rate_limited` | 429 | 92 |
| `rejected` | 400 | 38 |
| `restart_off` | 403 | 1 |
| `source_off` | 403 | 4 |
| `system_off` | 403 | 2 |
| `timetable` | 409 | 1 |
| `tmc_disabled` | 403 | 1 |
| `tmc_invalid` | 400 | 1 |
| `tmc_message_invalid` | 400 | 1 |
| `too_large` | 413 | 1 |
| `too_many_attempts` | 429 | 89 |
| `too_soon` | 429 | 2 |
| `unauthorized` | 401 | 91 |
| `unknown_component` | 400 | 2 |
| `update_off` | 403 | 6 |
| `warning_on` | 409 | 1 |
| `weak_password` | 400 | 5 |
| `wrong_code` | 400 | 1 |
| `wrong_password` | 403 | 4 |

### Server rate limits

| Limit | Answer | Default | Window | Setting | What it counts |
|---|---|---|---|---|---|
| requests | 429 `rate_limited` | 300 | 60 s | `NEXUSWAVE_RATE_LIMIT_PER_MINUTE` | Requests of one address in a window, /healthz excepted. 300 unless it is set; 0 switches it off. |
| failed authentication | 429 `too_many_attempts` | 10 | 60 s | `NEXUSWAVE_AUTH_MAX_FAILURES` | Wrong tokens, passwords or codes of one address; at the limit even a right one is refused until the window ends. |
| password checks at once | 429 `too_many_attempts` | 4 | - | - | Operations that derive a key or a password hash running at once. |
| update apply | 429 `too_soon` | 1 | 300 s | - | An update is installed at most once in the window. |

## Node (HTTP)

File: `openapi/nexuswave-node.openapi.json`.

| Method | Path | Access | Roles | Summary |
|---|---|---|---|---|
| GET | `/api/v1/identity` | none declared | - | node.identity |
| GET | `/api/v1/capabilities` | none declared | - | node.capabilities |
| GET | `/api/v1/health` | none declared | - | node.health |
| GET | `/api/v1/config` | none declared | - | node.config.get |
| PUT | `/api/v1/config` | none declared | - | node.config.apply |
| POST | `/api/v1/command` | none declared | - | node.command |
| POST | `/api/v1/update` | none declared | - | node.update |

## Events

File: `asyncapi/nexuswave-events.asyncapi.json`.

| Channel | Address | Description |
|---|---|---|
| nodeMessage | `nexuswave/{nodeId}/{channel}` | Envelope messages of a node. The channel chain is not one of them: it carries the bare chain status (see chainStatus). The channels audio/mpx/status, audio/source/status and audio/processing/status carry telemetry (payload node_id, metrics as name and number, and simulated true when nothing was measured); the server keeps their history (GET /api/v1/history), together with that of the chain status. The channel transmitter/status carries the telemetry of the node of a transmitter in the same form (msg_type transmitter.status; metrics such as forward_power_w, frequency_mhz, power_setpoint_w, power_max_w, and fault_active, interlock_open and muted as 0 or 1). The order transmitter.power.set carries arguments.power_w in watts; the node answers ack and done, or done with limited_to_node_maximum, or nack with its reason. Alarms use the channel node/alarm/event (payload alarm of NEXUSWAVE-CORE, whose optional node_id names the node it is about). Orders use node/command (payload command; destination is the node; msg_id equals request_id) and the node answers on node/command/result with correlation_id set to that request_id, result ack or nack and later done or failed, and an optional reason in the payload; an order past its expires_ms is refused with nack. The order transmitter.frequency.set carries arguments.frequency_mhz (87.5 to 108); the node answers done, or nack with power_control_off, no_transmitter_adapter, invalid_frequency or fault. The order rds.apply carries arguments.settings, the text form of the RDS settings (key=value lines that begin with nexuswave-rds=1, at most 8192 bytes); the RDS node answers nack with the codes of the broken rules in reason, or ack and then done once the settings are kept, or failed with not_saved. The settings may carry the traffic message keys (tmc*) and the emergency warning keys (ews*, with ews_max_min, the minutes a warning lasts, 30 from the factory, 0 none) of docs/TMC_EWS.md of NEXUSWAVE-AUDIO-DSP; a node with an older engine refuses the whole text. |
| serverEvents | `/api/v1/events` |  |
| chainStatus | `nexuswave/{nodeId}/chain` | Status of the audio chain of one node, published by the node on a fixed period. The payload is one JSON object with the fields of ChainNode (the same as one element of GET /api/v1/chain), not an envelope. Published with QoS 1 and retained, so a reader that connects late gets the last status at once. The period is a setting of the node (chain_period_ms in its settings file). A reader takes a node as gone when its updated_ms is older than x-nexuswave-stale-after-ms. A node may add simulated and meters; a server older than these fields refuses a message that carries them. |
