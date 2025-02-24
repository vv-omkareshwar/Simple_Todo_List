"""
FirstCoursera Package

This package contains the core functionality for the FirstCoursera application.

Current functionality:
- greet: A function to print a greeting message

Note: This package currently doesn't require any initialization or configuration.
      If future development introduces more complex functionality, consider:
      1. Adding error handling
      2. Loading configuration from firstcoursera_123456/config/firstcoursera.json
      3. Implementing more robust initialization in the init() function
"""

from .greeting import greet

__all__ = ['greet']

def init():
    # This function can be called to perform any necessary setup
    # For now, it's empty as we don't have any setup requirements
    pass