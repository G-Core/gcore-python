# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["RouterPreviewParams", "ExternalGateway"]


class RouterPreviewParams(TypedDict, total=False):
    project_id: int
    """Project ID."""

    region_id: Required[int]
    """Region to create the router in."""

    external_gateway: Optional[ExternalGateway]
    """External gateway of the router.

    Omit it, or send `null`, to create the router without a gateway. Send an empty
    object to let the platform select the public network.
    """


class ExternalGateway(TypedDict, total=False):
    """External gateway of the router.

    Omit it, or send `null`, to create the router without a gateway. Send an empty object to let the platform select the public network.
    """

    network_id: str
    """ID of the public network to connect the router to.

    If omitted, the platform selects one.
    """

    snat_enabled: bool
    """Is SNAT enabled. Defaults to true."""
