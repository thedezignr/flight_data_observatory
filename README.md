# Flight Data Observatory

A Python-based project for collecting, storing, and observing flight price data over time.

## About

Flight Data Observatory aims to build a historical dataset of flight prices, starting with routes to and from Nigeria.

The goal is to make flight pricing patterns observable over time by collecting search results, preserving historical records, and eventually making it possible to explore changes in fares across different routes and dates.

## Current Features

- Fetches flight data using the SerpApi Google Flights API.
- Supports configurable origin, destination, travel date, and currency.
- Stores raw flight search results locally in JSON.
- Prevents duplicate records through fingerprint-based deduplication.

## Tech Stack

- Python
- SerpApi
- JSON
- python-dotenv

## Project Structure

```text
flight-data-observatory/
├── data/
│   └── raw/
│       └── flights.json
├── fetcher.py
├── storage.py
├── .env
└── README.md
```

## Project Status

Early development. Core data collection and local storage functionality are being implemented.

## Future Direction

- Build a consistent historical flight dataset.
- Explore flight price trends across routes.
- Identify patterns in flight availability and pricing.
- Develop ways to query and analyse the collected data.

## Disclaimer

The project observes publicly available flight search results. Collected prices represent snapshots at the time of retrieval and should not be interpreted as guaranteed booking prices.
