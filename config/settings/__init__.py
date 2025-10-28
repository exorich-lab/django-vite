"""
Django settings for config project.

This module imports the appropriate settings based on the DJANGO_SETTINGS_MODULE
environment variable. Default is 'development'.
"""

import os

# Default to development settings if not specified
if not os.environ.get('DJANGO_SETTINGS_MODULE'):
    os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings.development'

from .development import *  # noqa: F401,F403