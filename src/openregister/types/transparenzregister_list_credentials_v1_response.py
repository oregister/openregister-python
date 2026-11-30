# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime

from .._models import BaseModel

__all__ = ["TransparenzregisterListCredentialsV1Response", "Item"]


class Item(BaseModel):
    """A stored Transparenzregister credential set. The password is never returned."""

    created_at: datetime

    name: str
    """Name of the credential set, used in `X-Credential-Name`. Example: "client_a" """

    updated_at: datetime
    """When the credentials were last stored under this name."""

    username: str
    """Transparenzregister username. Example: "compliance@example.com" """


class TransparenzregisterListCredentialsV1Response(BaseModel):
    items: List[Item]
