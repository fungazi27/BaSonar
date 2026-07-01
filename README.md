# BatSonar

BatSonar is a modular network reconnaissance and enumeration framework for **authorized environments**. It is designed to perform safe, read-only reconnaissance across networks and services while producing structured, actionable results for security assessments, asset discovery, and infrastructure validation.

## Features

- Scope validation and target controls
- Host discovery
- TCP port scanning
- Service detection and banner grabbing
- Web enumeration
- Safe, read-only configuration checks
- JSON reporting
- Configurable logging
- Extensible plugin architecture

## Design Goals

- Modular and maintainable architecture
- Production-ready codebase
- Safe, authorized reconnaissance only
- Structured output for automation and reporting
- Easily extensible through plugins
- Well-documented internals for long-term maintainability

## Project Structure

```text
sentinel-recon/
├── config/
│   └── settings.yaml
├── core/
│   ├── __init__.py
│   ├── engine.py
│   ├── plugin_base.py
│   └── scope_validator.py
├── modules/
│   ├── __init__.py
│   ├── host_discovery.py
│   ├── port_scanner.py
│   └── web_enumerator.py
├── utils/
│   ├── __init__.py
│   ├── logger.py
│   └── report.py
├── main.py
├── .gitignore
├── README.md
└── venv/
```

## Roadmap

- [ ] Scope validation
- [ ] Host discovery
- [ ] Port scanning
- [ ] Service fingerprinting
- [ ] Web enumeration
- [ ] SMB enumeration
- [ ] Reporting engine
- [ ] Plugin framework
- [ ] Configuration management
- [ ] Logging improvements
- [ ] Test suite

## Security

BatSonar is intended for use only against systems and networks you own or are explicitly authorized to assess. The framework focuses on defensive, read-only reconnaissance and does **not** include exploit execution, credential attacks, persistence, evasion, or other offensive capabilities.

## Vision

BatSonar is built to be a modular, extensible reconnaissance framework where each component has a clearly defined responsibility. The architecture emphasizes readability, maintainability, and scalability, making it easy to add new reconnaissance modules, reporting formats, and plugins while keeping the core engine simple and reliable.