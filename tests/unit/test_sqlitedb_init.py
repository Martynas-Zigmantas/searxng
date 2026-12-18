# SPDX-License-Identifier: AGPL-3.0-or-later
# pylint: disable=missing-module-docstring,missing-class-docstring,missing-function-docstring
"""A fresh DB used by many threads at once (the start page's shortcut icons right after a restart): every thread
must see the schema, none may query before it exists ("no such table: blob_map", 2026-12-18)."""

import os
import tempfile
import threading

from searx import sqlitedb
from tests import SearxTestCase


class _Appl(sqlitedb.SQLiteAppl):
    DB_SCHEMA = 1
    DDL_CREATE_TABLES = {"things": "CREATE TABLE IF NOT EXISTS things (k TEXT PRIMARY KEY, v TEXT)"}


class FreshDBThreadsTestCase(SearxTestCase):

    def test_first_burst_sees_the_schema(self):
        for _ in range(5):  # a race: try a few fresh DBs
            with tempfile.TemporaryDirectory() as tmp:
                db = _Appl(os.path.join(tmp, "fresh.db"))
                start = threading.Barrier(12)
                errors: list[BaseException] = []

                def look():
                    start.wait()
                    try:
                        db.DB.execute("SELECT v FROM things WHERE k = ?", ("x",)).fetchone()
                    except BaseException as exc:  # pylint: disable=broad-except
                        errors.append(exc)

                threads = [threading.Thread(target=look) for _ in range(12)]
                for th in threads:
                    th.start()
                for th in threads:
                    th.join(timeout=20)
                self.assertFalse(any(th.is_alive() for th in threads), "a thread hung (deadlock in init)")
                self.assertEqual(errors, [])
                self.assertEqual(db.properties("DB_SCHEMA"), "1")
