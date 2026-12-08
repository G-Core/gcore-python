# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ...._models import BaseModel
from .baremetal_server_cascade_resource import BaremetalServerCascadeResource

__all__ = ["BaremetalServerDeleteTasks"]


class BaremetalServerDeleteTasks(BaseModel):
    resources_to_delete: List[BaremetalServerCascadeResource]
    """
    Every resource that this request deletes: the server, and each port and floating
    IP that goes with it. Sorted by `type`, then by `id`.
    """

    resources_to_preserve: List[BaremetalServerCascadeResource]
    """The ports and floating IPs of the server that stay after the delete.

    Sorted by `type`, then by `id`.
    """

    tasks: List[str]
    """List of task IDs representing asynchronous operations.

    Use these IDs to monitor operation progress:

    - `GET /v1/tasks/{task_id}` - Check individual task status and details Poll task
      status until completion (`FINISHED`/`ERROR`) before proceeding with dependent
      operations.
    """
