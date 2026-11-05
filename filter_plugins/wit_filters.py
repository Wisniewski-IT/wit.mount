#!/usr/bin/python

import re

class FilterModule(object):
    """Custom filters for WIT Consulting."""

    def filters(self):
        """Return the filter mapping."""
        return {
            'regex_escape': self.regex_escape,
        }

    def regex_escape(self, text):
        """Escape a string for safe use in regex patterns (wrapper around re.escape)."""
        if text is None:
            return ''
        return re.escape(str(text))
