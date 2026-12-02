# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .job_type import JobType
from .job_document_category import JobDocumentCategory

__all__ = ["JobCreateV1Params"]


class JobCreateV1Params(TypedDict, total=False):
    company_id: Required[str]
    """Unique company identifier. Example: DE-HRB-F1103-267645"""

    type: Required[JobType]

    credential_name: str
    """
    Name of the stored Transparenzregister credentials a `transparenzregister` job
    orders with, as stored with `POST /v1/transparenzregister/credentials`. Defaults
    to `default`; `sandbox` uses the Transparenzregister test environment. Only
    allowed for `transparenzregister` jobs. Example: default
    """

    document_category: JobDocumentCategory
