"""Tests for the providers module."""

# Standard Library
import sys

# AA Memberaudit Doctrine Checker
from madc.providers import logger
from madc.tests import NoSocketsTestCase


class TestAppLogger(NoSocketsTestCase):
    def test_should_name_entry_after_calling_module(self):
        # when
        with self.assertLogs(logger.logger, level="INFO") as logs:
            logger.info("Queued %s updates", 1)
            line = sys._getframe().f_lineno - 1
        # then
        record = logs.records[0]
        self.assertEqual(record.name, __name__)
        self.assertEqual(record.lineno, line)
        self.assertEqual(
            record.getMessage(), "[AA Memberaudit Doctrine Checker] Queued 1 updates"
        )

    def test_should_keep_name_for_callers_outside_the_app(self):
        # given
        code = compile("logger.warning('outside')", "/other/module.py", "exec")
        # when
        with self.assertLogs(logger.logger, level="WARNING") as logs:
            exec(code, {"logger": logger})
        # then
        self.assertEqual(logs.records[0].name, "madc.providers")
