<!-- =============================================================================
NEXUSWAVE-API
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/NEXUSWAVE_BANNER.svg" alt="NEXUSWAVE-API banner" width="100%">
</p>

# NEXUSWAVE-API

<p align="center">
  <b>English</b> |
  <a href="README_spa.md">Español</a> |
  <a href="README_deu.md">Deutsch</a> |
  <a href="README_fra.md">Français</a> |
  <a href="README_ita.md">Italiano</a> |
  <a href="README_jpn.md">日本語</a> |
  <a href="README_zho.md">简体中文</a> |
  <a href="README_por.md">Português</a>
</p>

### Versioned HTTP, WebSocket and MQTT contract of NEXUSWAVE

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL--3.0--or--later-0284c7.svg" alt="License">
  <img src="https://img.shields.io/badge/Version-0.0.7-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-94a3b8.svg" alt="Maturity">
</p>

---

**Where it stands:** version 0.0.7. So far there are the first pieces of the audio chain, tried only with automated tests and in simulation; the rest of the features below are planned. Nothing has been tried on real hardware.

| | |
|---|---|
| Tests | 35 (`unittest`) |

## Overview

NEXUSWAVE is a modular platform of nodes, subsystems and tools to generate, process, distribute, monitor and control analog FM broadcast. It works with MPX baseband; it does not generate or amplify RF.

The formal interface between nodes, server and clients: OpenAPI files for the server and for a node, and an AsyncAPI file for the WebSocket and MQTT events. It contains no server logic. It describes the audio chain: the route GET /api/v1/chain in the server contract and the MQTT topic nexuswave/{nodeId}/chain (QoS 1, retained, one message per period) in the AsyncAPI file, with their schemas. The server contract also declares the optional read token and the routes for accounts and sessions, the audit log, backup and restore, and administrator updates. It also declares the alarm routes and the routes of the orders to nodes, with their confirmation. The server contract also has the history of the readings of the nodes, with the lowest, mean and highest value of each time step and the mark of simulated readings. It declares the routes of the main and backup chains too (state, events and orders); none of these orders switches RF on. It also declares the live texts of the RDS of a node, the order rds.apply, the power timetable of a transmitter (simulation only), how long the history is kept, the emission log and, on request, the level meters of the chain. The newest routes send one power setpoint to the node of a transmitter and give, in the emission log, the silences that nodes report. The server contract also declares pairing a phone by QR and the switches of pairing and of discovery on the local network (both off from the factory), and the traffic messages (TMC) and emergency warnings (EWS) of RDS: their switches, off from the factory, the role and confirmation an alarm or a test needs, its time limit, a route to end it and the warnings in the emission log.

## Project status

🟢 Done and verified · 🟡 Works, with known limits · 🟠 Partly done or not verified yet · 🔴 Not done

| Area | State | What it means here |
|---|---|---|
| Software | 🟠 | Partly written: the audio chain status is done and tried in simulation; the rest of the planned features are not written. |
| Tests | 🟠 | Automated tests with synthetic data and stand-ins; no real equipment, no real broker and no browser. |
| Hardware | 🔴 | Nothing has run on real hardware. |
| Documentation | 🟠 | Eight READMEs and first notes; it will grow with the code. |

## Planned scope

- OpenAPI for the server and node HTTP routes
- AsyncAPI for live events and MQTT topics
- Checks that keep the files consistent with the CORE schemas

## Architecture

<p align="center">
  <img src="images/architecture.svg" alt="NEXUSWAVE-API - Architecture" width="100%">
</p>

Main parts: Server OpenAPI, Node OpenAPI, Events AsyncAPI.

## Repository structure

<p align="center">
  <img src="images/repository-structure.svg" alt="NEXUSWAVE-API - Repository structure" width="100%">
</p>

## Getting started

Clone the repository and run the check and the tests (Python 3.11 or newer; the other tools depend on the language of the repository):

```bash
git clone https://github.com/JuanenRac/NEXUSWAVE-API.git
cd NEXUSWAVE-API
python tools/nexuswave_ci_validate.py
python tools/nexuswave_project_tool.py build-test .
```

## Ground rules

- Nothing here is validated on real hardware; results come from documents, tests or simulators.
- Critical protections are physical or in an independent controller; no role or command overrides them, and every node keeps local autonomy.
- Use a dummy load or no RF stage on the bench and follow the law of your country.

## Related repositories

**NEXUSWAVE** is made of independent repositories. Each one has its own version, its own tests and its own README; this is the whole family:

* **[NEXUSWAVE-DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS)** - Documentation, brand and README generator of NEXUSWAVE
* **[NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE)** - Shared contracts, models and schemas of NEXUSWAVE
* **NEXUSWAVE-API** (this repository) - Versioned HTTP, WebSocket and MQTT contract of NEXUSWAVE
* **[NEXUSWAVE-SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK)** - Client libraries of the NEXUSWAVE API
* **[NEXUSWAVE-TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST)** - Simulators, conformance vectors and benches of NEXUSWAVE
* **[NEXUSWAVE-AUDIO-DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP)** - Reusable DSP algorithms and the MPX and RDS engines
* **[NEXUSWAVE-FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE)** - Common embedded software of the NEXUSWAVE nodes
* **[NEXUSWAVE-NODE-IP-MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX)** - IP audio to stereo MPX and RDS
* **[NEXUSWAVE-NODE-RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS)** - RDS generation node
* **[NEXUSWAVE-NODE-AUDIO-PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR)** - Audio processing and source redundancy node
* **[NEXUSWAVE-NODE-MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR)** - Audio, MPX and RDS monitor and analyser
* **[NEXUSWAVE-NODE-TRANSMITTER-CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL)** - Transmitter telemetry, alarms and authorised control
* **[NEXUSWAVE-SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER)** - API server of NEXUSWAVE
* **[NEXUSWAVE-NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK)** - Transport, discovery and secure communication
* **[NEXUSWAVE-MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING)** - Telemetry and alarm service of the server
* **[NEXUSWAVE-UI](https://github.com/JuanenRac/NEXUSWAVE-UI)** - Shared web components and design rules
* **[NEXUSWAVE-STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO)** - Web console of NEXUSWAVE
* **[NEXUSWAVE-HMI-LOCAL](https://github.com/JuanenRac/NEXUSWAVE-HMI-LOCAL)** - Local touch screen of operation
* **[NEXUSWAVE-HMI-NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK)** - A panel of its own for the bench or the wall: a 10.1 inch ESP32-P4 touch screen that works on its own and reaches the server over Ethernet or Wi-Fi
* **[NEXUSWAVE-HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE)** - Electronics, mechanics and analog MPX chain
* **[NEXUSWAVE-TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS)** - Test, diagnosis and maintenance utilities
* **[NEXUSWAVE-UPDATER](https://github.com/JuanenRac/NEXUSWAVE-UPDATER)** - Installs and updates NEXUSWAVE on a computer
* **[NEXUSWAVE-ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID)** - Remote operation and monitoring on Android
* **[NEXUSWAVE-IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS)** - Remote operation and monitoring on iPhone
* **[NEXUSWAVE-WATCH-ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID)** - State and alarms on a Wear OS watch

## 👤 Author

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## License

GPL-3.0-or-later. See [LICENSE](LICENSE). Check the licences of third-party code before reusing it.
