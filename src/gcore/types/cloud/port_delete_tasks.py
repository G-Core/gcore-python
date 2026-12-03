# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .port_cascade_resource import PortCascadeResource

__all__ = ["PortDeleteTasks"]


class PortDeleteTasks(BaseModel):
    resources_to_delete: List[PortCascadeResource]
    """The port. Nothing else goes with it."""

    resources_to_preserve: List[PortCascadeResource]
    """The floating IPs of the port that stay after the delete.

    Sorted by `type`, then by `id`.
    """

    tasks: List[str]
    """List of task IDs representing asynchronous operations.

    Use these IDs to monitor operation progress:

    - `GET /v1/tasks/{task_id}` - Check individual task status and details Poll task
      status until completion (`FINISHED`/`ERROR`) before proceeding with dependent
      operations.
    """
