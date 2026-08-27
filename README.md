# Dev Container project template

## Prerequisites: local dev box setup

- WSL 2 / Ubuntu
- VS Code
  - extensions
    - Dev Containers
    - WSL

## Environment configuration

- Python 3
- uv
- Azure CLI (az)
- Azure Developer CLI (azd)

VS Code extensions (Extension is enabled on 'Dev Container: Python 3'):
- Python
- Foundry Toolkit
- Azure-related extensions

## Azure login

```
az login --use-device-code
```

## Project / Package management examples

```
uv init
uv add <package-name>
uv run <project-name>
uv sync
uv upgrade
```

## Environment check

```
uname -a
lsb_release -a
cat /etc/os-release
```
