# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .placement_group_cascade_resource import PlacementGroupCascadeResource

__all__ = ["PlacementGroupDeleteTasks"]


class PlacementGroupDeleteTasks(BaseModel):
    resources_to_delete: List[PlacementGroupCascadeResource]
    """The placement group. Nothing else goes with it."""

    resources_to_preserve: List[PlacementGroupCascadeResource]
    """Always empty.

    No resource is attached to a placement group. The other deletes use the same
    shape.
    """

    tasks: List[str]
    """List of task IDs representing asynchronous operations.

    Use these IDs to monitor operation progress:

    - `GET /v1/tasks/{task_id}` - Check individual task status and details Poll task
      status until completion (`FINISHED`/`ERROR`) before proceeding with dependent
      operations.
    """
