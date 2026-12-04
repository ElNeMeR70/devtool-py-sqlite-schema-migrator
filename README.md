# devtool-py-sqlite-schema-migrator — SQLite Schema Diff & Idempotent SQL Migration Generator

> Compares two SQLite databases or SQL DDL schemas using stdlib sqlite3 in-memory introspection and emits forward & rollback ALTER/CREATE SQL migrations.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Compares two SQLite databases or SQL DDL schemas using stdlib sqlite3 in-memory introspection and emits forward & rollback ALTER/CREATE SQL migrations.

**AR (مقارن مخططات SQLite ومولد ملفات الترحيل الآلي Migrations):** يقارن بين قاعدتي بيانات أو مخططي SQL ويولّد نصوص الترحيل الأمامية والعكسية تلقائياً بدون أي مكتبات خارجية.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-sqlite-schema-migrator.git
cd devtool-py-sqlite-schema-migrator
python core.py --old "CREATE TABLE a (id INT);" --new "CREATE TABLE a (id INT, tag TEXT);"
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-sqlite-schema-migrator)
