# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["DnssecUpdateParams"]


class DnssecUpdateParams(TypedDict, total=False):
    enabled: bool
    """Whether DNSSEC is turned on for the zone."""

    force_disable: bool
