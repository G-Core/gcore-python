# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["PlacementGroupCascadeResource"]


class PlacementGroupCascadeResource(BaseModel):
    id: str
    """The ID of the resource."""

    name: Optional[str] = None
    """The name of the resource.

    For a floating IP, the IP address. `null` for a volume, and for a resource
    without a name.
    """

    type: Literal["placement_groups"]
    """The type of the resource."""
