"""
Chinese Standards Client — Simple Python SDK for querying Chinese national standards.

Usage:
    from chinese_standards import search, lookup

    results = search("welding")
    standard = lookup("GB/T 19001-2016")

API: https://chinesestandards.org (free, no API key required)
"""

import requests

BASE_URL = "https://chinesestandards.org/api/v1"


def search(keyword: str, std_type: str = None, status: str = None,
           page: int = 1, per_page: int = 20) -> dict:
    """
    Search Chinese standards by keyword, type, or status.

    Args:
        keyword: Search term (standard number, English/Chinese name)
        std_type: Filter by type ('GB', 'GBT', 'GBZ')
        status: Filter by status ('现行', '即将实施', '废止')
        page: Page number
        per_page: Results per page

    Returns:
        dict with 'total', 'page', 'items' (list of standard summaries)
    """
    params = {"keyword": keyword, "page": page, "per_page": per_page}
    if std_type:
        params["std_type"] = std_type
    if status:
        params["status"] = status

    resp = requests.get(f"{BASE_URL}/standards", params=params, timeout=30)
    resp.raise_for_status()
    return resp.json()


def lookup(std_number: str) -> dict:
    """
    Get detailed information for a specific standard.

    Args:
        std_number: Standard number, e.g. 'GB/T 19001-2016'

    Returns:
        dict with full standard metadata (std_number, name_cn, name_en,
        ics_code, ccs_code, status, issue_date, impl_date, content, relations)
    """
    resp = requests.get(f"{BASE_URL}/standards/{std_number}", timeout=30)
    resp.raise_for_status()
    return resp.json()


def material_equivalent(grade: str) -> dict:
    """
    Look up international equivalents for a Chinese material grade.

    Args:
        grade: Chinese material grade, e.g. 'Q235', '45#', '304'

    Returns:
        dict with 'grade', 'system', 'material_type', 'equivalents'
    """
    resp = requests.get(
        f"{BASE_URL}/materials/equivalents",
        params={"grade": grade},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()


def list_by_ics(code: str, page: int = 1) -> dict:
    """
    List standards by ICS classification code.

    Args:
        code: ICS code prefix, e.g. '25.160' (welding)
        page: Page number

    Returns:
        dict with 'items' list of standards in this category
    """
    resp = requests.get(
        f"{BASE_URL}/classifications/ics/{code}",
        params={"page": page},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()
