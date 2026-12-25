"""USPTO scraper API: DataGuru Python SDK example.

Runs DataGuru's USPTO APIs and prints the JSON they return:
  - USPTO Patent & Trademark Search: $0.0012 per successful request ($1.20 per 1,000)
  - USPTO Patent Details: $0.0012 per successful request ($1.20 per 1,000)
  - USPTO Trademark Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py uspto-search
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def uspto_search(dg):
    """USPTO Patent & Trademark Search: Search USPTO patents (PPUBS) and/or trademark records (TTABVUE/TSDR raw HTML) by keyword, owner, or serial/patent number."""
    return dg.call(
        "uspto-search",
        query="nike",
        limit=10,
    )


def uspto_patent_details(dg):
    """USPTO Patent Details: Extract full patent metadata, abstract, claims, description, classifications, and prior art citations from USPTO PPUBS."""
    return dg.call(
        "uspto-patent-details",
        target="US-11000000-B2",
    )


def uspto_trademark_details(dg):
    """USPTO Trademark Details: Extract full trademark status, owner, goods & services classes, prosecution history, and file-wrapper documents from USPTO TSDR."""
    return dg.call(
        "uspto-trademark-details",
        target="sn88888888",
    )


EXAMPLES = {
    "uspto-search": uspto_search,
    "uspto-patent-details": uspto_patent_details,
    "uspto-trademark-details": uspto_trademark_details,
}
DEFAULT = ['uspto-search', 'uspto-patent-details', 'uspto-trademark-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
