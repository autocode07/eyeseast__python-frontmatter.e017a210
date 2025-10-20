"""
Handlers for various kinds of metadata, including YAML, JSON and TOML
"""
from __future__ import unicode_literals

import json
import re
import yaml

try:
    import toml
except ImportError:
    toml = None


class BaseHandler(object):
    FM_BOUNDARY = None

    def __init__(self, fm_boundary=None):
        """TODO: Implement this function"""
        self.fm_boundary = fm_boundary or self.FM_BOUNDARY

    def load(self, fm):
        """
        Parse frontmatter and return a dict
        """
        """TODO: Implement this function"""
        # Base implementation returns empty dict
        # Subclasses should override this to parse specific formats
        return {}

    def split(self, text):
        """
        Split text into frontmatter and content
        """
        """TODO: Implement this function"""
        if not self.fm_boundary or not text:
            return '', text
        
        # Look for frontmatter boundary at the start
        if not text.startswith(self.fm_boundary):
            return '', text
        
        # Find the closing boundary
        end_boundary_pos = text.find(self.fm_boundary, len(self.fm_boundary))
        if end_boundary_pos == -1:
            return '', text
        
        # Extract frontmatter and content
        fm = text[len(self.fm_boundary):end_boundary_pos]
        content = text[end_boundary_pos + len(self.fm_boundary):]
        
        return fm, content


class YAMLHandler(BaseHandler):
    FM_BOUNDARY = re.compile(r'^-{3,}$', re.MULTILINE)

    def load(self, fm):
        return yaml.safe_load(fm)



class JSONHandler(BaseHandler):
    FM_BOUNDARY = re.compile(r'^(?:{|})$', re.MULTILINE)

    def load(self, fm):
        return json.loads(fm)

    def split(self, text):
        _, fm, content = self.FM_BOUNDARY.split(text, 2)
        return "{" + fm + "}", content


if toml:
    class TOMLHandler(BaseHandler):
        FM_BOUNDARY = re.compile(r'^\+{3,}$', re.MULTILINE)

        def load(self, fm):
            return toml.loads(fm)

else:
    TOMLHandler = None