# Architecture

This repository holds the formal interfaces and no server logic.

| Folder | Content |
|---|---|
| `openapi/` | the HTTP interface of the server and the one proposed for a node |
| `asyncapi/` | the MQTT and WebSocket messages |
| `schemas/` | the message envelope |
| `scripts/` | the generator of [API.md](API.md) |

The message shapes come from NEXUSWAVE-CORE. NEXUSWAVE-SERVER keeps a copy of the server contract and its tests compare its routes with it; a change of a route starts here. No node serves the node interface yet. How the interface changes is in [VERSIONING.md](VERSIONING.md).
