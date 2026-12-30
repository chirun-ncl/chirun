import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from chirun import oembed


class OEmbedCacheTest(unittest.TestCase):
    def test_empty_cache_does_not_create_a_file(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(oembed.oembed_cache, clear=True):
            path = Path(directory) / 'oembed-cache.json'
            oembed.save_cache(path)
            self.assertFalse(path.exists())

    def test_populated_cache_round_trip(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(oembed.oembed_cache, clear=True):
            path = Path(directory) / 'oembed-cache.json'
            entries = {'https://example.org/video': '<video></video>'}
            oembed.oembed_cache.update(entries)
            oembed.save_cache(path)
            self.assertEqual(json.loads(path.read_text()), entries)

            oembed.oembed_cache.clear()
            oembed.load_cache(path)
            self.assertEqual(oembed.oembed_cache, entries)
