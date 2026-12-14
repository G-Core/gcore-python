# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["ServerRebuildParams"]


class ServerRebuildParams(TypedDict, total=False):
    project_id: int
    """Project ID."""

    image_id: Required[str]
    """OS image to write to the local disk of the server."""

    dry_run: bool
    """Run every check of the real request and change nothing.

    The response has the status code and the schema of the real call, and an empty
    list of tasks. With `false`, the default, the request does the operation.
    """

    password: str
    """Write-only.

    No response returns it. Windows: the image needs it, and it sets the
    Administrator password. A Windows password has 6 or more characters. It has
    characters of 3 of these groups: digits, lowercase letters, uppercase letters,
    symbols. It does not contain `admin`. Linux: it sets the password of the default
    user in new cloud-init user data. This user data replaces the current user data.
    You cannot send it with `user_data`.
    """

    ssh_key_id: str
    """Keypair UUID to inject via cloud-init.

    If you omit it, the server keeps its current keypair.
    """

    user_data: str
    """cloud-init user data (raw or base64) for the new image.

    The limit is 65535 bytes after base64 encoding. If you omit it, the server keeps
    its current user data. Windows: you can send it with `password`. Linux: you
    cannot send it with `password`.
    """
