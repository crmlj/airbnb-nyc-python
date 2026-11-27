# NYC Airbnb Market Analysis

Combine **25,209 Airbnb listings** from CSV, TSV and Excel files into one validated dataset using Python and pandas. This educational DataCamp project summarizes review dates, the number of private rooms and the average nightly listing price in a 2019 New York City dataset.

## Results at a glance

| Metric | Result |
| --- | ---: |
| Listings analyzed | 25,209 |
| Earliest date in `last_review` | 2019-01-01 |
| Latest date in `last_review` | 2019-07-09 |
| Private-room listings | 11,356 |
| Average nightly price, all listings | US$141.78 |

Private rooms account for approximately **45.05%** of these listings. The price is an overall mean, not the mean for private rooms. These figures describe the supplied historical sample, not the current NYC market.

## Approach

1. Read three source formats with `read_csv`, a tab separator for TSV, and `read_excel`.
2. Check that listing IDs are unique, non-null and consistent across the sources.
3. Join the datasets on `listing_id`, validating both merges as one-to-one.
4. Remove the currency suffix from prices and convert them to integers. Parse English month names with an explicit date format.
5. Normalize room labels and store them as categorical data.
6. Build `review_dates`, a one-row DataFrame with the four columns required by the exercise.

The source files have the same 25,209 IDs, so no listings are lost in the joins. Missing descriptions (10) and host names (8) do not affect the requested calculations and are retained.

## Run locally

Requires Python 3.10 or later. Obtain the source files from the DataCamp Airbnb project and place them beside `airbnb.py`:

```text
airbnb-nyc-python/
├── airbnb.py
├── airbnb_price.csv
├── airbnb_last_review.tsv
├── airbnb_room_type.xlsx
└── requirements.txt
```

Source datasets are excluded from version control. From the project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python airbnb.py
```

On Windows, activate the environment with `.venv\Scripts\activate`. The script resolves input paths relative to its own location, so it can also be launched from another directory. In VS Code, the `# %%` cells can be run in order.

Expected output:

```text
first_reviewed last_reviewed  nb_private_rooms  avg_price
    2019-01-01    2019-07-09             11356     141.78
```

## Interpretation and scope

`last_review` contains each listing's most recent review date. Its minimum is the earliest **among those recorded dates**, not the first review ever received by a listing. Prices are listed nightly prices in USD; the analysis does not estimate occupancy, revenue or profitability. A mean alone does not describe the price distribution.

**Skills demonstrated:** multi-format ingestion, relational joins, key validation, text cleaning, date parsing, categorical types and aggregation with pandas.

**Source:** DataCamp educational project and its supplied 2019 Airbnb data. For a DataCamp notebook, use its `data/` paths in the loading cell; notebooks may not define `__file__`.
