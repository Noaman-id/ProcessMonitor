# ProcessMonitor
# X

> Launch, monitor, and manage any application from your terminal with real-time resource monitoring and a modern desktop dashboard.

![Python](https://img.shields.io/badge/Python-3.12+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Electron](https://img.shields.io/badge/Electron-Desktop-47848F)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Overview

**X** is a desktop application and command-line tool that allows developers to launch applications while monitoring their execution in real time.

Instead of running:

```bash
python app.py
```

you simply run:

```bash
x python app.py
```

X launches the application, captures its output, monitors its resource usage, stores execution history, and provides a live dashboard.

Think of it as combining:

- a process manager
- a resource monitor
- a log viewer
- a historical analytics dashboard

into a single application.

---

# Features

## Process Management

- Launch any executable
- Track running processes
- Stop processes
- Kill processes
- Restart processes
- Multiple concurrent sessions

---

## Live Resource Monitoring

Monitor application resource usage in real time.

Current metrics include:

- CPU usage
- Memory usage
- Disk I/O
- Network usage
- Process lifetime
- Exit code

Future versions may include:

- Thread count
- Open file descriptors
- GPU usage
- Temperature
- Power consumption

---

## Live Log Streaming

Capture:

- stdout
- stderr

Features:

- Live streaming
- Timestamped entries
- Persistent storage
- Searchable history (planned)

---

## Session History

Every execution becomes a session.

Example:

```
Session #31

Command:
python api.py

Started:
14:22:51

Finished:
14:35:09

Exit code:
0
```

Sessions remain available after the process exits.

---

## Historical Metrics

View resource usage over time.

Examples:

- CPU graph
- Memory graph
- Disk graph
- Network graph

Compare multiple executions of the same application.

---

## Alerts

Configure alerts such as:

- CPU above 90%
- Memory above 2GB
- Process crash
- Unexpected exit

---

## PostgreSQL Support

Users may configure a PostgreSQL database.

X will:

- Validate the connection
- Automatically initialize the schema
- Persist monitoring data
- Run database migrations (future)

No manual SQL setup required.

---

# Architecture

```
                  +-------------------+
                  |      Terminal     |
                  +-------------------+
                            |
                            |
                   x python app.py
                            |
                            ▼
                  +-------------------+
                  |      CLI Tool      |
                  +-------------------+
                            |
                            ▼
                  +-------------------+
                  |  FastAPI Backend   |
                  +-------------------+
                  |                   |
                  | Process Manager   |
                  | Resource Monitor  |
                  | Log Collector     |
                  | Session Manager   |
                  | Event Manager     |
                  | Database Layer    |
                  | WebSocket Server  |
                  +-------------------+
                            |
             +--------------+--------------+
             |                             |
             ▼                             ▼
     PostgreSQL Database          Electron Desktop
```

---

# Project Structure

```
backend/

│
├── api/
│   ├── routes/
│   └── websocket/
│
├── cli/
│
├── core/
│   ├── process_manager.py
│   ├── monitor.py
│   ├── session_manager.py
│   └── websocket.py
│
├── database/
│
├── models/
│
├── repositories/
│
├── services/
│
├── workers/
│
└── main.py
```

---

# Technology Stack

## Backend

- Python
- FastAPI
- SQLAlchemy
- Alembic (planned)
- psutil

## Frontend

- Electron

## Database

- PostgreSQL

## Communication

- REST API
- WebSockets

---

# Planned Workflow

Running an application:

```
User

↓

x python app.py

↓

CLI

↓

Backend

↓

Process Manager

↓

subprocess.Popen()

↓

Session Created

↓

Monitoring Worker

↓

Metrics + Logs

↓

Database

↓

WebSocket

↓

Electron Dashboard
```

---

# Roadmap

## Version 1.0

- [ ] Launch applications
- [ ] Monitor CPU
- [ ] Monitor memory
- [ ] Capture stdout
- [ ] Capture stderr
- [ ] Live dashboard

---

## Version 1.1

- [ ] Session history
- [ ] Process controls
- [ ] Historical charts
- [ ] Disk monitoring
- [ ] Network monitoring

---

## Version 1.2

- [ ] PostgreSQL storage
- [ ] Automatic database initialization
- [ ] Searchable logs
- [ ] Alerts

---

## Version 2.0

- [ ] Remote monitoring agent
- [ ] Monitor remote machines
- [ ] Team dashboard
- [ ] User authentication
- [ ] Plugin system

---

# Example Usage

Launch a Python application:

```bash
x python app.py
```

Launch a Node application:

```bash
x npm start
```

Launch a Java application:

```bash
x java -jar server.jar
```

Launch an executable:

```bash
x ./server
```

---

# Why X?

Developers often use several different tools to inspect an application's behavior:

- `top`
- `htop`
- `ps`
- `journalctl`
- log files
- process managers

X brings these capabilities together into a single, developer-friendly experience.

---

# Contributing

Contributions are welcome.

If you'd like to contribute:

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Submit a pull request.

Bug reports and feature requests are also appreciated.

---

# License

This project is licensed under the MIT License.