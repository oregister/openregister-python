# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .._models import BaseModel
from .company_search_response_item import CompanySearchResponseItem

__all__ = ["SearchMatchCompanyV1Response", "Result"]


class Result(CompanySearchResponseItem):
    score: float
    """How well the details you sent fit this company, between 0 and 1. Example: 0.96"""


class SearchMatchCompanyV1Response(BaseModel):
    resolved: bool
    """
    True when the first result is a confident, unambiguous match that can be
    accepted automatically.
    """

    results: List[Result]
    """Candidate companies sorted by score, highest first."""
