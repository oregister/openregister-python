# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from . import report_row, report_table, merged_report_row, merged_report_table, company_get_financials_v1_response
from .. import _compat
from .job import Job as Job
from .source import Source as Source
from .document import Document as Document
from .job_type import JobType as JobType
from .pagination import Pagination as Pagination
from .report_row import ReportRow as ReportRow
from .entity_type import EntityType as EntityType
from .company_name import CompanyName as CompanyName
from .report_table import ReportTable as ReportTable
from .company_search import CompanySearch as CompanySearch
from .company_address import CompanyAddress as CompanyAddress
from .company_capital import CompanyCapital as CompanyCapital
from .company_purpose import CompanyPurpose as CompanyPurpose
from .company_document import CompanyDocument as CompanyDocument
from .company_register import CompanyRegister as CompanyRegister
from .insolvency_status import InsolvencyStatus as InsolvencyStatus
from .merged_report_row import MergedReportRow as MergedReportRow
from .company_legal_form import CompanyLegalForm as CompanyLegalForm
from .merged_report_table import MergedReportTable as MergedReportTable
from .representation_role import RepresentationRole as RepresentationRole
from .job_create_v1_params import JobCreateV1Params as JobCreateV1Params
from .company_register_type import CompanyRegisterType as CompanyRegisterType
from .company_relation_type import CompanyRelationType as CompanyRelationType
from .job_document_category import JobDocumentCategory as JobDocumentCategory
from .monitor_create_params import MonitorCreateParams as MonitorCreateParams
from .monitor_list_response import MonitorListResponse as MonitorListResponse
from .insolvency_debtor_kind import InsolvencyDebtorKind as InsolvencyDebtorKind
from .monitor_create_response import MonitorCreateResponse as MonitorCreateResponse
from .search_filter_base_param import SearchFilterBaseParam as SearchFilterBaseParam
from .company_owner_legal_person import CompanyOwnerLegalPerson as CompanyOwnerLegalPerson
from .insolvency_proceeding_kind import InsolvencyProceedingKind as InsolvencyProceedingKind
from .company_get_owners_v1_params import CompanyGetOwnersV1Params as CompanyGetOwnersV1Params
from .company_get_ubos_v1_response import CompanyGetUbosV1Response as CompanyGetUbosV1Response
from .company_owner_natural_person import CompanyOwnerNaturalPerson as CompanyOwnerNaturalPerson
from .company_search_response_item import CompanySearchResponseItem as CompanySearchResponseItem
from .search_find_person_v1_params import SearchFindPersonV1Params as SearchFindPersonV1Params
from .company_get_details_v1_params import CompanyGetDetailsV1Params as CompanyGetDetailsV1Params
from .usage_get_credits_v1_response import UsageGetCreditsV1Response as UsageGetCreditsV1Response
from .company_get_owners_v1_response import CompanyGetOwnersV1Response as CompanyGetOwnersV1Response
from .insolvency_administration_kind import InsolvencyAdministrationKind as InsolvencyAdministrationKind
from .person_get_details_v1_response import PersonGetDetailsV1Response as PersonGetDetailsV1Response
from .search_find_person_v1_response import SearchFindPersonV1Response as SearchFindPersonV1Response
from .search_match_company_v1_params import SearchMatchCompanyV1Params as SearchMatchCompanyV1Params
from .company_get_contact_v0_response import CompanyGetContactV0Response as CompanyGetContactV0Response
from .company_get_details_v1_response import CompanyGetDetailsV1Response as CompanyGetDetailsV1Response
from .document_get_realtime_v1_params import DocumentGetRealtimeV1Params as DocumentGetRealtimeV1Params
from .person_get_holdings_v1_response import PersonGetHoldingsV1Response as PersonGetHoldingsV1Response
from .search_find_companies_v1_params import SearchFindCompaniesV1Params as SearchFindCompaniesV1Params
from .search_request_pagination_param import SearchRequestPaginationParam as SearchRequestPaginationParam
from .company_get_holdings_v1_response import CompanyGetHoldingsV1Response as CompanyGetHoldingsV1Response
from .search_match_company_v1_response import SearchMatchCompanyV1Response as SearchMatchCompanyV1Response
from .document_get_realtime_v1_response import DocumentGetRealtimeV1Response as DocumentGetRealtimeV1Response
from .company_get_financials_v1_response import CompanyGetFinancialsV1Response as CompanyGetFinancialsV1Response
from .insolvency_get_details_v1_response import InsolvencyGetDetailsV1Response as InsolvencyGetDetailsV1Response
from .search_find_insolvencies_v1_params import SearchFindInsolvenciesV1Params as SearchFindInsolvenciesV1Params
from .search_lookup_company_by_url_params import SearchLookupCompanyByURLParams as SearchLookupCompanyByURLParams
from .search_find_insolvencies_v1_response import SearchFindInsolvenciesV1Response as SearchFindInsolvenciesV1Response
from .search_lookup_company_by_url_response import SearchLookupCompanyByURLResponse as SearchLookupCompanyByURLResponse
from .search_autocomplete_companies_v1_params import (
    SearchAutocompleteCompaniesV1Params as SearchAutocompleteCompaniesV1Params,
)
from .company_get_historical_owners_v1_response import (
    CompanyGetHistoricalOwnersV1Response as CompanyGetHistoricalOwnersV1Response,
)
from .search_autocomplete_companies_v1_response import (
    SearchAutocompleteCompaniesV1Response as SearchAutocompleteCompaniesV1Response,
)
from .transparenzregister_set_credentials_v1_params import (
    TransparenzregisterSetCredentialsV1Params as TransparenzregisterSetCredentialsV1Params,
)
from .transparenzregister_list_credentials_v1_response import (
    TransparenzregisterListCredentialsV1Response as TransparenzregisterListCredentialsV1Response,
)

# Rebuild cyclical models only after all modules are imported.
# This ensures that, when building the deferred (due to cyclical references) model schema,
# Pydantic can resolve the necessary references.
# See: https://github.com/pydantic/pydantic/issues/11250 for more context.
if _compat.PYDANTIC_V1:
    merged_report_row.MergedReportRow.update_forward_refs()  # type: ignore
    merged_report_table.MergedReportTable.update_forward_refs()  # type: ignore
    report_row.ReportRow.update_forward_refs()  # type: ignore
    report_table.ReportTable.update_forward_refs()  # type: ignore
    company_get_financials_v1_response.CompanyGetFinancialsV1Response.update_forward_refs()  # type: ignore
else:
    merged_report_row.MergedReportRow.model_rebuild(_parent_namespace_depth=0)
    merged_report_table.MergedReportTable.model_rebuild(_parent_namespace_depth=0)
    report_row.ReportRow.model_rebuild(_parent_namespace_depth=0)
    report_table.ReportTable.model_rebuild(_parent_namespace_depth=0)
    company_get_financials_v1_response.CompanyGetFinancialsV1Response.model_rebuild(_parent_namespace_depth=0)
