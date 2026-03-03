#!/usr/bin/env python

from __future__ import absolute_import
from .test_config_csv import ConfigCsvTest
from planet import config

class SubConfigTest(ConfigCsvTest):
    def setUp(self):
        config.load('tests/data/config/rlist-config.ini')
