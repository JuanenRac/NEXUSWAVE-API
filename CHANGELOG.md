# Changelog

## [Unreleased]

## [0.0.7] - Contracts for the clock, the FM frequency and the measuring points of audio

- Project manifest: maturity `functional` and evidence `simulator`, shown by the README files and the banner. Tried with automated tests and simulation, not on real hardware.
- Server contract: the FM frequency of a transmitter node (`POST /api/v1/nodes/{node_id}/frequency`, order `transmitter.frequency.set`, with a confirmation) and the RDS settings last sent to a node (`GET /api/v1/nodes/{node_id}/rds`).

- Server contract: the clock of the screens has a selectable source: internet time or the time of the computer, which is given also when the system has not synchronised it (`computer_utc_ms`, `computer_synced`).
- Server contract: the clock of the screens (`GET` and `PUT /api/v1/time`, `GET /api/v1/time/zones`): IANA time zone, internet time with a settable NTP server, and no time when none can be trusted.
- Server contract: the measuring points of the audio path (`GET /api/v1/audio/points`) and listening at one of them (`PUT /api/v1/audio/listen`, off from the factory, and `GET /api/v1/audio/listen/{point}`).

## [0.0.6] - Every contract error names its code

- Contracts: every error answer now names its codes, also the ones that only said it in words (wrong or missing token, ingest not configured, unknown component, nothing to go back to, a request that cannot be read).
- `docs/API.md` has a table of the error codes of each HTTP contract: with which statuses each comes and how many operations may answer it. A test keeps every error answer with its code.
- Server contract: the audio processor (`GET` and `PUT /api/v1/processor`, `POST /api/v1/processor/presets`, `DELETE /api/v1/processor/presets/{name}`): switch off from the factory, bypass, every setting with its range, presets and readings.
- Sending firmware to a node takes the certificate of that node (`certificate`, PEM) along with its SHA-256, and answers `bad_certificate` when they do not match.
- Server contract: new firmware for a node (`GET /api/v1/node-firmware`, `POST /api/v1/node-firmware/image` and `/send`), off from the factory.
- Server contract: the Debian packages of the machine (`GET /api/v1/update/system`, `POST /api/v1/update/system/check` and `/upgrade`), off from the factory.
- Shared project tool: `ctest` runs with `--no-tests=error`, and the changelog is no longer merged with `merge=union`.
- Server contract: `GET /api/v1/alarms` takes `lang`: messages the server knows come in that language, with `title` and `action` of the codes it has words for. `GET` and `PUT /api/v1/alarm-settings` set the language for clients that ask for none (none from the factory).
- Server contract: the `language` of the live RDS programme is one of 26 station languages instead of the eight interface languages.
- Server contract: the network readings of the nodes and the switch of the warning of one path down (`GET` and `PUT /api/v1/network`).
- Server contract: e-mail and Telegram channels of the notices, both off from the factory, with secrets that are written and never answered back (`GET` and `PUT /api/v1/notices`, `POST /api/v1/notices/test`, `POST /api/v1/notices/report`).

## [0.0.5] - Contract of pairing and of emergency warnings

- Contract: `operator_start` in the switches of `/api/v1/rds-alerts`. A server switch lets operators start an emergency alarm or test too (changed by an administrator, off at the factory), with the same confirmation and record. Not checked against receivers.
- Server contract: traffic messages (TMC) and emergency warnings (EWS) in the RDS settings, off from the factory: the switches `GET` and `PUT /api/v1/rds-alerts`, `confirm` on `POST /api/v1/nodes/{node_id}/rds` for an alarm or a test (administrator or technician), its time limit (30 minutes unless `ews_max_min` says otherwise), `POST /api/v1/nodes/{node_id}/rds-warning/end` and the `warnings` of the emission log. Not checked against any receiver.
- Server contract: pairing a phone by QR (`POST /api/v1/pairing/code`, `GET /api/v1/pairing/{code}`) and the switches of pairing and of discovery on the local network (`GET` and `PUT /api/v1/pairing-settings`), both off from the factory.

## [0.0.4] - Contract of the new RDS and transmitter routes

- Server contract: a power above the maximum of the transmitter node is limited to it; the power timetable status and the answer of a setpoint by hand carry `limited` (optional). What a node reported holds the timetable only while the report is fresh.
- Server contract: what the node of a transmitter reported also gives its frequency and whether it takes power orders (`frequency_mhz` and `power_control` of the power timetable status, both optional).
- Server contract: one power setpoint to the node of a transmitter (`POST /api/v1/nodes/{node_id}/power`), sent as the new order `transmitter.power.set`; the node's own maximum wins and nothing of it switches RF on.
- Server contract: the power timetable takes `mute` and `send`; its status says when a fault, an open interlock or mute hold the level, what the node reported and the last order, and each change carries its reason.
- New telemetry type `transmitter.status` (envelope schema and events file), kept in the history with the kind `transmitter`.
- Server contract: the emission log gives the silences the nodes report (`silences`), switchable with `GET` and `PUT /api/v1/emission/settings`, on unless switched off. Tried with simulated nodes only.
- README (eight languages): the sections on what the repository does today and the number of automated tests are up to date.
- CI: a push starts the workflows only on `main`, so a pull request is no longer checked twice.
- Server contract: power timetable of a transmitter (`GET` and `PUT /api/v1/nodes/{node_id}/power-schedule`), in simulation: no node takes a power order yet.
- Server contract: live texts of the RDS of a node (`GET` and `PUT /api/v1/nodes/{node_id}/rds-live`, a webhook value and `POST /api/v1/rds-sources/test`): name and RadioText from MQTT, an HTTP address, the metadata of a stream, a file or a webhook, RadioTexts in turn, names with the time, the day and the frequency, a timetable and messages by the clock. Every part can be switched off. Off until turned on; it never changes TA, TP or PTY.
- Server contract: how long the history of readings is kept can be read and changed (`GET` and `PUT /api/v1/history-settings`), with a limit that follows the free space of the data folder.
- Server contract: the emission log (`GET /api/v1/emission`): which source and profile were selected, since when, until when and why, with simulated periods marked. It records a selection only; nothing of it switches RF on.
- Server contract: level meters of the chain. A node may state `simulated` and `meters` (peak and RMS of the input left and right, silence and clipped samples; peak deviation, pilot and RDS of the composite). `GET /api/v1/chain` gives them only with `?detail=meters`, so that a client of the previous contract sees the same fields as before; `simulated` of the answer is true when any node says so.
- Server contract: history of the readings of the nodes (`GET /api/v1/history` and `/api/v1/history/{node_id}`), with the lowest, mean and highest value of each time step and the mark of simulated readings. The events file says which messages it is made of.
- CodeQL workflow: newer pinned version of the CodeQL action.
- The project manifest and the texts of the README files (eight languages) describe what the repository does today in place of calling it a skeleton.
- README (eight languages): the quick facts give the number of automated tests. The list of repositories includes NEXUSWAVE-IOS.
- Server contract: `POST /api/v1/nodes/{node_id}/rds` sends the RDS settings of a station to an RDS node, as the new order `rds.apply` (a new value of the names in the command list; administrator, technician or operator). The events file describes it. Nothing of it has been tried with a real node.

- Server contract: the limit of requests per address is on by default, at 300 a minute (`x-nexuswave-rate-limits`); `0` switches it off.
- Server contract: an operator may not send the order `restart` to a node (`403`, `x-nexuswave-order-roles`); identify and the orders of the transmitter stay open to it.
- README (eight languages): the history of the readings of the nodes in the server contract.

## [0.0.3] - Server contract for alarms, orders, chains and administration
- Server contract: audio automation (`/api/v1/automation`, `/schedule`, `/history`, `/override`, `/release`): timed changes of source and profile with a weekly and dated calendar, silence fallback, manual override and history. It only selects; nothing of it switches RF on.
- Server contract: the `404` of the events of an unknown chain takes the error shape that allows its code, `not_found`; the schema it named did not.
- Server contract: state, events and orders of the main and backup chains (`/api/v1/redundancy`, `/{chain_id}/events`, `/override`, `/release`, `/unlock`) with the schemas of NEXUSWAVE-CORE. No order of these switches RF on. No server answers them yet.
- Server contract: a schema for every answer of every operation, so a server can be checked against it.
- Server contract: the roles that may call each operation (`x-nexuswave-roles`); the read routes say that a session serves too.
- Server contract: the rate limits (`x-nexuswave-rate-limits`), with a new limit of requests per address that is off unless it is set (`429`, `rate_limited`, `Retry-After`); the body routes declare `400` and `413`.
- Versioning and deprecation policy (`docs/VERSIONING.md`), checked by tests against the list of published operations (`openapi/v1-operations.txt`).
- Server contract: alarms (`GET /api/v1/alarms`, `POST /api/v1/alarms/acknowledge`) and orders to nodes (`POST /api/v1/nodes/{node_id}/commands`, `GET /api/v1/commands`), with the answers of the node, the time limits and the confirmation that switching RF on needs. The events file describes the alarm and order channels.
- `docs/API.md` lists every operation of the server and node contracts and every event channel. It is written from the contract files by `scripts/make_api_doc.py`, and a test fails when it is out of date.
- Documentation of architecture and tests (`docs/`).

### Changed

- README in eight languages brought up to date with what is on `main`, generated from NEXUSWAVE-DOCS.
- README (eight languages): mention the alarm routes and the routes of the orders to nodes. The repository structure figure is up to date.
- Server contract: health, logs, diagnostics file and restart of the service (`/api/v1/system`, `/system/logs`, `/system/diagnostics`, `/system/restart`).
- README (eight languages): say that the server contract also declares the read token and the account, audit, backup, restore and update routes.


- Server contract: recovery codes of the second factor (`/api/v1/me/2fa/recovery`, the codes answered by the confirmation, `recovery_codes_left` and a recovery code accepted at sign in).
- The default port of NEXUSWAVE-SERVER is now 18190 (it was 18090, which another program of the same machine uses); the defaults and examples here follow.
- Server contract: accounts and sessions (`/api/v1/login`, `/logout`, `/me` and its password and second factor, `/users`), the audit log (`/api/v1/audit`), backup and restore (`/api/v1/backup`, `/restore`) and the scheme `session`; the update routes take an administrator account as well as the token.
- Server contract: the administrator update routes (`/api/v1/update`, `/check`, `/package`, `/apply`, `/rollback`), the scheme `adminToken` and the schema `UpdateError`.
- Server contract: the read routes (`/api/v1/info`, `/api/v1/nodes`, `/api/v1/chain`) declare an optional bearer read token (scheme `readToken`) with the answers `401` and `429`; `/healthz` needs none.
- Server contract: the message route declares `429` (too many failed tokens from one address, code `too_many_attempts`, header `Retry-After`).

## [0.0.2] - First release

- Manual build workflow (`.github/workflows/package-build.yml`): the Python wheel and nexuswave-api-<version>.tgz (openapi, asyncapi, schemas, LICENSE), with `SHA256SUMS`, a build manifest and a build-provenance attestation. It signs and publishes nothing.

- The check of `$ref` values now follows the JSON pointer rules: `~1` and `~0` escapes (needed for a reference to a route such as `/api/v1/chain`), percent-encoding, array indexes written as plain decimal numbers, `#` for the whole document and a file reference with a fragment; a reference that is not text fails instead of raising, and a property named `$ref` is looked into instead of being taken as a reference. New tests of the reference resolution; they fail without the change. Contract files unchanged.

- Server contract: the message route now declares `413` (body over 64 KiB, code `payload_too_large`) and types the body of its errors with the new `ErrorBody` schema (`error`: `ingest_disabled`, `unauthorized`, `rejected`, `invalid_json` or `payload_too_large`); `400` also covers a body that is not valid JSON (`invalid_json`). A test checks the statuses and the codes.
- READMEs regenerated from the shared source: the description now also mentions the audio chain status route and the MQTT topic of the contract.
- MQTT topic of the audio chain status (`nexuswave/{nodeId}/chain` in the AsyncAPI file): the node publishes one JSON object with the fields of `ChainNode` (not an envelope) with QoS 1, retained, every `chain_period_ms` (default 1000, between 250 and 60000, a setting of the node), and a reader takes a node as gone after `x-nexuswave-stale-after-ms` (10000). The payload schemas are carried in the AsyncAPI file and a test checks that they are the same as those of the server contract.
- Server contract: `GET /api/v1/chain` returns the status of the audio chain of each node (level in dBFS, clock drift in ppm, RTP received, lost and reordered counters, peak limiter enabled and active, RDS PI and PS) with the schemas `ChainStatus`, `ChainNode`, `RtpCounters`, `PeakLimiter` and `RdsIdentity`, and a flag that says whether the values are simulated. A test checks that the schemas are described and closed.
- The project manifest states its level of evidence (`evidence`: `none`, nothing has been shown to work on a bench or in use) and whether the repository depends on hardware (`hardware_bound`: `false`).

### Changed

- The banner has the same composition as in the sister ecosystem: the emblem on the left, the name, the group and the technologies.
- The name and e-mail of the author are now in the file headers and in an author section of the README in the eight languages.
- The shared validator requires `evidence` and `hardware_bound` in the project manifest.
- The workflows use the newer pinned versions of the actions they call.

## [0.0.1]

- Repository skeleton: manifest, documentation in eight languages, shared checks and CI.
- Formal and versioned HTTP, WebSocket and MQTT contract: first minimal structure with its tests.
