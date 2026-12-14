#!/usr/bin/env bash
for cmd in lscpu free lsblk lspci ip dmidecode; do command -v "$cmd" >/dev/null 2>&1 && echo "[OK] $cmd" || echo "[OPTIONAL/MISSING] $cmd"; done
