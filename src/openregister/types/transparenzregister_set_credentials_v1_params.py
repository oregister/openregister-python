# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TransparenzregisterSetCredentialsV1Params"]


class TransparenzregisterSetCredentialsV1Params(TypedDict, total=False):
    password: Required[str]
    """Password for Transparenzregister API access."""

    username: Required[str]
    """Username for Transparenzregister API access. Example: "compliance@example.com" """

    name: str
    """Name of this credential set.

    Letters, digits, `_` and `-` only, at most 64 characters; `sandbox` is reserved.
    Example: "client_a"
    """
