# We Work Remotely Job Scraper

A Python web scraping project that collects remote job listings from the public RSS feed of [We Work Remotely](https://weworkremotely.com/).

The scraper uses Requests and BeautifulSoup to extract job information, removes duplicate listings, filters jobs posted within the last 30 days, and exports the results into CSV files using Pandas.

## Features

- Extracts job titles
- Extracts company names
- Collects job categories
- Extracts posting dates
- Collects job application URLs
- Removes duplicate job listings using application URLs
- Filters jobs posted within the last 30 days
- Saves original and filtered datasets separately
- Exports structured data into CSV files

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- RSS / XML Parsing
- CSV

## Project Structure

```text
weworkremotely-job-scraper/
│
├── weworkremotely_scraper_rss.py
├── weworkremotely_jobs_rss.csv
├── remote.png
└── README.md
remote.png
```

The script also generates:

```text
weworkremotely_jobs_rss_original.csv
```

## Data Fields

| Field | Description |
|---|---|
| Title | Job title |
| Company | Company name |
| Job Category | Job category |
| Job Type | Not provided by the RSS feed (N/A) |
| Date Posted | Job posting date |
| Apply URL | Link to the job listing |

## Installation

Make sure Python is installed on your computer.

Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas lxml
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/samadh2/weworkremotely-job-scraper.git
```

Open the project folder:

```bash
cd weworkremotely-job-scraper
```

Run the scraper:

```bash
python weworkremotely_scraper_rss.py
```

## Output Files

The scraper generates two CSV files:

**1. weworkremotely_jobs_rss_original.csv**

Contains the original job records collected from the RSS feed before duplicate removal and date filtering.

**2. weworkremotely_jobs_rss.csv**

Contains unique job records posted within the last 30 days.

## Sample Results

During one test run:

- Original RSS records: 100
- Filtered unique job records: 80

*These are results from a particular run. The number of available jobs may change whenever the scraper runs.*

## Important Notes

- The scraper uses the public RSS feed rather than scraping individual job pages.
- Job Type is marked as N/A because the RSS feed does not provide a reliable employment-type field.
- Jobs with missing or invalid posting dates are excluded from the 30-day filtered dataset.
- The number of available listings depends on the RSS feed at the time of execution.
- The script currently uses a Windows project-folder path. Update the `project_folder` variable if running it from a different location.

## Disclaimer

This project is created for educational and portfolio purposes. Please respect the source website's terms and use its publicly available RSS feed responsibly.

## Author

**Abdul Samad**

Python Web Scraping Developer | Data Extraction Specialist

GitHub: [@samadch2](https://github.com/samadch2)
