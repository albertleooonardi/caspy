"""Adapter unit checks plus opt-in reuse of app tests against private PG schemas."""
import unittest
from database import postgres_sql, Row, database_url, DatabaseError


class AdapterTests(unittest.TestCase):
    def test_bound_values_and_literal_question_marks(self):
        self.assertEqual(postgres_sql("SELECT '?' AS literal, name FROM users WHERE id=? AND note='it''s ?'"),
                         "SELECT '?' AS literal, name FROM users WHERE id=%s AND note='it''s ?'")
        self.assertEqual(postgres_sql('INSERT OR IGNORE INTO settings VALUES (?,?)'),
                         'INSERT INTO settings VALUES (%s,%s) ON CONFLICT DO NOTHING')

    def test_row_compatibility(self):
        row=Row(['id','name'],('one','Player'))
        self.assertEqual(row[0],row['id'])
        self.assertEqual(dict(row),{'id':'one','name':'Player'})

    def test_no_missing_or_placeholder_runtime_database(self):
        for value in ('','sqlite:///file','postgresql://u:[YOUR_PASSWORD]@host/db'):
            with self.assertRaises(DatabaseError): database_url({'SUPABASE_DB_URL':value})


class LockTimeoutTests(unittest.TestCase):
    """A session left holding the global advisory lock must not hang startup."""

    def fake_connect(self, fail_on=None):
        import psycopg
        statements = []

        class FakeConnection:
            def __enter__(self): return self
            def __exit__(self, *_): return False
            def execute(self, statement, *args, **kwargs):
                text = statement.as_string(None) if hasattr(statement, 'as_string') else statement
                statements.append(text)
                if fail_on and fail_on in text:
                    raise psycopg.errors.LockNotAvailable('canceling statement due to lock timeout')
        return statements, FakeConnection()

    def test_limits_are_set_before_taking_the_advisory_lock(self):
        from unittest import mock
        from database import Database
        statements, connection = self.fake_connect()
        with mock.patch('psycopg.connect', return_value=connection):
            with Database('postgresql://u:p@host/db').connect():
                pass
        lock = next(i for i, s in enumerate(statements) if 'pg_advisory_xact_lock' in s)
        self.assertTrue(any('lock_timeout' in s for s in statements[:lock]))
        self.assertTrue(any('idle_in_transaction_session_timeout' in s for s in statements[:lock]))

    def test_lock_timeout_becomes_a_clear_database_error(self):
        from unittest import mock
        from database import Database
        for fail_on in ('pg_advisory_xact_lock', 'ALTER TABLE'):
            statements, connection = self.fake_connect(fail_on)
            with self.subTest(fail_on=fail_on), mock.patch('psycopg.connect', return_value=connection):
                with self.assertRaisesRegex(DatabaseError, 'idle in transaction'):
                    with Database('postgresql://u:p@host/db').connect() as db:
                        db.execute('ALTER TABLE profiles ENABLE ROW LEVEL SECURITY')
