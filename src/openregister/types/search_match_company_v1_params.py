# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from .company_register_type import CompanyRegisterType

__all__ = ["SearchMatchCompanyV1Params", "Address", "Options", "Register"]


class SearchMatchCompanyV1Params(TypedDict, total=False):
    address: Address
    """Address as known to you, as one line of text or as separate parts."""

    city: str
    """City of the registered seat (Sitz).

    Defaults to the address city. Example: "Hamburg"
    """

    lei: str
    """Legal Entity Identifier. Example: "529900G3SW56SHYNPR95" """

    name: str
    """Company name as known to you.

    Legal form suffixes and spelling variants are tolerated. Example: "Mueller
    Maschinenbau GmbH"
    """

    options: Options
    """How results are returned."""

    register: Register
    """Register information as known to you, as one line of text or as separate parts."""

    vat_id: str
    """VAT identification number. Example: "DE123456789" """


class Address(TypedDict, total=False):
    """Address as known to you, as one line of text or as separate parts."""

    city: str
    """City or locality name. Example: "Berlin" """

    street: str
    """Street name and number. Example: "Musterstraße 1" """

    text: str
    """Address as one line, split into street, postal code and city.

    The separate parts below take precedence over what is parsed. Example:
    "Musterstraße 1, 10117 Berlin"
    """

    zip: str
    """Postal or ZIP code. Example: "10117" """


class Options(TypedDict, total=False):
    """How results are returned."""

    limit: int
    """Maximum number of candidates to return. Defaults to 5, maximum 20."""


class Register(TypedDict, total=False):
    """
    Register information as known to you, as one line of text or as
    separate parts.
    """

    court: str
    """Court where the company is registered.

    Official names, common abbreviations and aliases are accepted. Example:
    "Charlottenburg" for "Berlin (Charlottenburg)"
    """

    number: str
    """Registration number in the company register.

    Leading zeros are ignored. Example: "267645"
    """

    text: str
    """
    Register reference as printed on documents. Example: "Amtsgericht München HRB
    123456" or "HRB 1200 B"
    """

    type: CompanyRegisterType
    """Type of company register. Example: "HRB" for Commercial Register B"""
