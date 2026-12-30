# USPTO Scraper API

Scrape USPTO with a JSON API. This repo has working Python examples for DataGuru's USPTO scraper APIs: USPTO Patent & Trademark Search, USPTO Patent Details and USPTO Trademark Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## USPTO APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [USPTO Patent & Trademark Search](#uspto-patent-trademark-search) | Search USPTO patents (PPUBS) and/or trademark records (TTABVUE/TSDR raw HTML) by keyword, owner, or serial/patent number. | $0.0012 | [https://dataguru.cc/apis/uspto-search/](https://dataguru.cc/apis/uspto-search/) |
| [USPTO Patent Details](#uspto-patent-details) | Extract full patent metadata, abstract, claims, description, classifications, and prior art citations from USPTO PPUBS. | $0.0012 | [https://dataguru.cc/apis/uspto-patent-details/](https://dataguru.cc/apis/uspto-patent-details/) |
| [USPTO Trademark Details](#uspto-trademark-details) | Extract full trademark status, owner, goods & services classes, prosecution history, and file-wrapper documents from USPTO TSDR. | $0.0022 | [https://dataguru.cc/apis/uspto-trademark-details/](https://dataguru.cc/apis/uspto-trademark-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/uspto-scraper-api.git
cd uspto-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py uspto-search
```

## Examples

Every example covers all 3 USPTO APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O uspto.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### USPTO Patent & Trademark Search

Search USPTO patents (PPUBS) and/or trademark records (TTABVUE/TSDR raw HTML) by keyword, owner, or serial/patent number.

- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/uspto-search/
- Documentation: https://dataguru.cc/documentation/uspto-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum results per record type Default: `25`. |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | Search query, BRS expression (e.g. Apple.as.), brand name, or patent/serial number |
| `record_type` | string | no | Record scope to search (all, patent, or trademark) Default: `all`. |
| `sort` | string | no | Patent sort order, score desc (relevance, default) or date_publ desc (newest first) |

**Response fields:** `query`, `record_type`, `page`, `limit`, `total_patent_results`, `total_trademark_results`, `patents`, `trademarks`, `errors`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/uspto/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "nike", "limit": 10}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "nike",
  "record_type": "all",
  "page": 1,
  "limit": 10,
  "total_patent_results": 30782,
  "total_trademark_results": 100,
  "patents": [
    {
      "guid": "US-RE44851-E",
      "patent_application_number": "13/485167",
      "publication_number": "USRE44851E",
      "kind_code": "E",
      "title": "Flexible material",
      "inventor_names": [
        "Taylor; David Stirling"
      ],
      "assignee_applicant_name": "Stirling Mouldings Limited",
      "filing_date": "2012-05-31",
      "publication_date": "2014-04-22",
      "classification_codes": {
        "cpc": [
          "B32B5/245",
          "B63C9/093",
          "B32B3/16",
          "A41D31/285",
          "B32B5/026"
        ],
        "ipc": [
          "B32B38/04"
        ]
      },
      "database": "USPAT",
      "prior_art_citations": [
        "2751609",
        "2785739",
        "3020186",
        "3137746",
        "3285768"
      ],
      "url": "https://ppubs.uspto.gov/pubwebapp/static/pages/ppubsbasic.html?num=RE44851"
    },
    {
      "guid": "US-RE43994-E",
      "patent_application_number": "12/642550",
      "publication_number": "USRE43994E",
      "kind_code": "E",
      "title": "Flexible material",
      "inventor_names": [
        "Taylor; David Stirling"
      ],
      "assignee_applicant_name": "Stirling Mouldings Limited",
      "filing_date": "2000-07-13",
      "publication_date": "2013-02-12",
      "classification_codes": {
        "cpc": [
          "B63C9/093",
          "B32B5/245",
          "A41D13/0156",
          "B32B5/18",
          "A41D31/285"
        ],
        "ipc": [
          "B32B38/04"
        ]
      },
      "database": "USPAT",
      "prior_art_citations": [
        "2751609",
        "2785739",
        "3020186",
        "3137746",
        "3285768"
      ],
      "url": "https://ppubs.uspto.gov/pubwebapp/static/pages/ppubsbasic.html?num=RE43994"
    },
    {
      "guid": "US-RE43441-E",
      "patent_application_number": "13/107688",
      "publication_number": "USRE43441E",
      "kind_code": "E",
      "title": "Flexible material",
      "inventor_names": [
        "Taylor; David Stirling"
      ],
      "assignee_applicant_name": "Stirling Mouldings Limited",
      "filing_date": "2000-07-13",
      "publication_date": "2012-06-05",
      "classification_codes": {
        "cpc": [
          "B32B5/026",
          "B32B5/245",
          "A41D13/05",
          "A41D31/285",
          "B32B3/18"
        ],
        "ipc": [
          "B32B38/04"
        ]
      },
      "database": "USPAT",
      "prior_art_citations": [
        "2751609",
        "2785739",
        "3020186",
        "3137746",
        "3285768"
      ],
      "url": "https://ppubs.uspto.gov/pubwebapp/static/pages/ppubsbasic.html?num=RE43441"
    }
  ],
  "trademarks": [
    {
      "serial_number": "50128188",
      "registration_number": null,
      "wordmark": "ACGXSQW",
      "proceeding_number": "50128188",
      "filing_date": "12/09/2026",
      "owners": "Yumei Shi",
      "opposing_party": "Nike, Inc.",
      "tsdr_url": "https://tsdr.uspto.gov/#caseNumber=50128188&caseType=SERIAL_NO&searchType=statusSearch"
    },
    {
      "serial_number": "99880494",
      "registration_number": null,
      "wordmark": "VANN JUST DID IT",
      "proceeding_number": "91312277",
      "filing_date": "12/02/2026",
      "owners": "John Vann",
      "opposing_party": "Nike, Inc.",
      "tsdr_url": "https://tsdr.uspto.gov/#caseNumber=99880494&caseType=SERIAL_NO&searchType=statusSearch"
    },
    {
      "serial_number": null,
      "registration_number": "4350316",
      "wordmark": "JUST DO IT",
      "proceeding_number": "91312277",
      "filing_date": "12/02/2026",
      "owners": "Nike, Inc.",
      "opposing_party": "John Vann",
      "tsdr_url": "https://tsdr.uspto.gov/#caseNumber=4350316&caseType=US_REGISTRATION_NO&searchType=statusSearch"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "USPTO Patent & Trademark Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### USPTO Patent Details

Extract full patent metadata, abstract, claims, description, classifications, and prior art citations from USPTO PPUBS.

- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/patent-details`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/uspto-patent-details/
- Documentation: https://dataguru.cc/documentation/uspto-patent-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Patent publication number, application number, or PPUBS URL (e.g. US-11000000-B2, 16/568903) |

**Response fields:** `guid`, `patent_application_number`, `publication_number`, `kind_code`, `title`, `abstract`, `inventor_names`, `assignee_applicant_name`, `assignees`, `applicants`, `priority_date`, `filing_date`, `publication_date`, `classification_codes`, `full_claims_text`, `claims`, `description_text`, `prior_art_citations`, `legal_status`, `examiners`, `attorney_or_firm`, `term_of_patent_grant`, `continuity_data`, `url`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/uspto/patent-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "US-11000000-B2"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "guid": "US-11000000-B2",
  "patent_application_number": "16/568903",
  "publication_number": "US11000000B2",
  "kind_code": "B2",
  "title": "Repositioning wires and methods for repositioning prosthetic heart valve devices within a heart chamber and related systems, devices and methods",
  "abstract": "The invention provides methods, devices and systems for delivering, positioning and/or repositioning an expandable prosthetic heart valve in a patient's heart chamber. At least one non-looped wire and looped wire pair is operatively connected with an expanded prosthetic heart valve that is collapsed within a delivery catheter lumen having its distal end positioned in the subject heart chamber…",
  "inventor_names": [
    "Diedering; Jason S.",
    "Kumar; Saravana B."
  ],
  "assignee_applicant_name": "4C Medical Technologies, Inc.",
  "assignees": [
    "4C Medical Technologies, Inc."
  ],
  "applicants": [
    "4C MEDICAL TECHNOLOGIES, INC."
  ],
  "priority_date": null,
  "filing_date": "2019-09-12",
  "publication_date": "2021-05-11",
  "classification_codes": {
    "cpc": [
      "A61F",
      "A61F2/90",
      "A61F2/243",
      "A61F2/966",
      "A61F2/2439"
    ],
    "ipc": [
      "A61F2/90",
      "A61F2/966"
    ],
    "uspc": []
  },
  "full_claims_text": "1. A method for delivering, positioning and/or repositioning a collapsible and expandable stent having a stent frame within a patient's heart chamber, comprising: providing at least three non-looped wire and looped wire pairs, wherein a distal end of each of the at least three wire pairs is operatively and releasably connected with a corresponding junction between two struts of the stent such…",
  "claims": [
    "1. A method for delivering, positioning and/or repositioning a collapsible and expandable stent having a stent frame within a patient's heart chamber, comprising: providing at least three non-looped wire and looped wire pairs, wherein a distal end of each of the at least three wire pairs is operatively and releasably connected with a corresponding junction between two struts of the stent such…",
    "2. The method of claim 1, wherein the patient's heart chamber comprises the left atrium and the delivery catheter is positioned to provide a transseptal delivery of the expanded stent into the left atrium.",
    "3. The method of claim 2, wherein the stent comprises a lower end and an upper end, wherein the lower end is positioned adjacent to the patient's native mitral valve.",
    "4. The method of claim 1, wherein the delivery catheter is positioned to provide access to the patient's heart chamber by one of the group of delivery techniques consisting of: transapical; transfemoral; transatrial; and transseptal.",
    "5. The method of claim 4, wherein the junction between the two struts is located at a lower end of the stent."
  ],
  "description_text": "BRIEF DESCRIPTION OF THE SEVERAL VIEWS OF THE DRAWINGS (1) FIG. 1 illustrates a perspective view of a distal end of one embodiment of the present invention; (2) FIG. 2 illustrates a perspective view of one embodiment of the present invention; and (3) FIG. 3 illustrates a side, cutaway view of a proximal end of one embodiment of the present invention. DETAILED DESCRIPTION OF THE INVENTION (4)…",
  "prior_art_citations": [
    "4878906",
    "5843090",
    "2006/0184226",
    "2007/0233223",
    "2009/0099640"
  ],
  "legal_status": "Granted",
  "examiners": {
    "primary": "Scherbel; Todd J",
    "assistant": null
  },
  "attorney_or_firm": "Barnes & Thornburg LLP",
  "term_of_patent_grant": null,
  "continuity_data": "us-provisional-application US 62731230 20180914",
  "url": "https://ppubs.uspto.gov/pubwebapp/static/pages/ppubsbasic.html?num=11000000",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "USPTO Patent Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### USPTO Trademark Details

Extract full trademark status, owner, goods & services classes, prosecution history, and file-wrapper documents from USPTO TSDR.

- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/trademark-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/uspto-trademark-details/
- Documentation: https://dataguru.cc/documentation/uspto-trademark-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `include_documents` | boolean | no | Include trademark file-wrapper document list from TSDR docsview Default: `True`. |
| `target` | string | yes | Trademark serial number, registration number, or TSDR URL (e.g. sn88888888, rn6865381) |

**Response fields:** `serial_number`, `registration_number`, `wordmark`, `mark_literal_elements`, `register`, `mark_type`, `mark_drawing_type`, `standard_character_claim`, `status`, `tm5_status_descriptor`, `status_date`, `filing_date`, `registration_date`, `publication_date`, `notice_of_allowance_date`, `date_abandoned`, `goods_and_services`, `owner`, `attorney`, `correspondent`, `tm_staff`, `prosecution_history`, `documents`, `image_url`, `url`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/uspto/trademark-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "sn88888888"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "serial_number": "88888888",
  "registration_number": null,
  "wordmark": "SEEK BEAUTY",
  "mark_literal_elements": "SEEK BEAUTY",
  "register": "Principal",
  "mark_type": "Service Mark",
  "mark_drawing_type": "4 - STANDARD CHARACTER MARK",
  "standard_character_claim": "Yes. The mark consists of standard characters without claim to any particular font style, size, or color.",
  "status": "Abandoned because no Statement of Use or Extension Request timely filed after Notice of Allowance was issued. To view all documents in this file, click on the Trademark Document Retrieval link at the top of this page.",
  "tm5_status_descriptor": "DEAD/APPLICATION/Refused/Dismissed or Invalidated",
  "status_date": "Dec. 12, 2022",
  "filing_date": "Apr. 27, 2020",
  "registration_date": null,
  "publication_date": "Sep. 14, 2021",
  "notice_of_allowance_date": "Nov. 09, 2021",
  "date_abandoned": "Dec. 12, 2022",
  "goods_and_services": [
    {
      "international_class": "036 - Primary Class",
      "us_classes": "100, 101, 102",
      "class_status": "ACTIVE",
      "description": "Real estate services, namely, property management services for condominium buildings; Real estate services, namely, property management services for apartment buildings; Real estate services, namely, property management services for parking garages; Real estate services, namely, property management services for parking lots; Real estate services, namely, property management services for retail…"
    },
    {
      "international_class": "039 - Primary Class",
      "us_classes": "100, 105",
      "class_status": "ACTIVE",
      "description": "Leasing of garage space; Parking garage services; Parking lot services; Parking space rental; Valet parking; Vehicle parking; Rental of garage space"
    }
  ],
  "owner": {
    "name": "1000 South Michigan Equities, LLC",
    "address": "c/o Time Equities 55 Fifth Avenue, 15th Floor New York, NEW YORK UNITED STATES 10003",
    "legal_entity_type": "LIMITED LIABILITY COMPANY",
    "state_or_country": "DELAWARE"
  },
  "attorney": {
    "name": "Matthew J. Levinstein",
    "docket_number": "134843.01130",
    "email": "name@example.com"
  },
  "correspondent": {
    "name_address": "Matthew J. Levinstein GREENBERG TRAURIG, LLP 77 W. WACKER DRIVE SUITE 3100 CHICAGO, ILLINOIS UNITED STATES 60601",
    "phone": "+1 555-0100",
    "email": "name@example.com name@example.com name@example.com"
  },
  "tm_staff": {
    "examining_attorney": "NADELMAN, ANDREA KOYNER",
    "law_office": "LAW OFFICE 110",
    "current_location": "INTENT TO USE SECTION"
  },
  "prosecution_history": [
    {
      "date": "Dec. 12, 2022",
      "description": "ABANDONMENT NOTICE E-MAILED - NO USE STATEMENT FILED",
      "proceeding_number": null
    },
    {
      "date": "Dec. 12, 2022",
      "description": "ABANDONMENT - NO USE STATEMENT FILED",
      "proceeding_number": null
    },
    {
      "date": "May 11, 2022",
      "description": "NOTICE OF APPROVAL OF EXTENSION REQUEST E-MAILED",
      "proceeding_number": null
    }
  ],
  "image_url": "https://tsdr.uspto.gov/img/sn88888888/large",
  "url": "https://tsdr.uspto.gov/#caseNumber=88888888&caseType=SERIAL_NO&searchType=statusSearch",
  "documents": [
    {
      "date": "Dec. 13, 2022",
      "description": "ITU Unit Action",
      "category": "",
      "document_type": "MULTI"
    },
    {
      "date": "Dec. 12, 2022",
      "description": "Notice of Abandonment",
      "category": "",
      "document_type": "XML"
    },
    {
      "date": "May 11, 2022",
      "description": "ITU Unit Action",
      "category": "",
      "document_type": "MULTI"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "USPTO Trademark Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
