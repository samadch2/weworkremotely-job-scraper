import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

def scrape_weworkremotely_rss():
    rss_url = "https://weworkremotely.com/remote-jobs.rss"
    project_folder = r"C:\Users\silicon computers\Desktop\Python-90Days\weworkremotely-scraper"
    output_path = os.path.join(project_folder, "weworkremotely_jobs_rss.csv")
    unfiltered_output_path = os.path.join(project_folder, "weworkremotely_jobs_rss_original.csv")

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }

    print(f"Accessing RSS feed: {rss_url}")
    try:
        response = requests.get(rss_url, headers=headers, timeout=10)
        if response.status_code != 200:
            print(f"Failed to access RSS feed. HTTP Status: {response.status_code}")
            return
    except requests.exceptions.RequestException as e:
        print(f"Error accessing RSS feed: {e}")
        return

    soup = BeautifulSoup(response.content, 'xml')
    items = soup.find_all('item')
    jobs = []

    print(f"Found {len(items)} items in RSS feed. Starting extraction...")

    for item in items:
        title = item.title.get_text(strip=True) if item.title else "N/A"
        link = item.link.get_text(strip=True) if item.link else "N/A"
        pub_date = item.pubDate.get_text(strip=True) if item.pubDate else "N/A"
        category = item.category.get_text(strip=True) if item.category else "N/A"
        
        if ": " in title:
            company, job_title = title.split(': ', 1)
        else:
            company = "N/A"
            job_title = title

        jobs.append({
            'Title': job_title,
            'Company': company,
            'Job Category': category,
            'Job Type': 'N/A',
            'Date Posted': pub_date,
            'Apply URL': link
        })

    if jobs:
        df = pd.DataFrame(jobs)
        
        # Save original unfiltered CSV.
        df.to_csv(unfiltered_output_path, index=False)
        original_count = len(df)
        print(f"Original unfiltered data saved to {unfiltered_output_path} ({original_count} jobs)")

        # Remove duplicate jobs using Apply URL.
        df = df.drop_duplicates(subset=['Apply URL'])
        
        # Robust pandas UTC date handling for 30-day filtering.
        df['Datetime'] = pd.to_datetime(df['Date Posted'], errors='coerce', utc=True)
        
        # Filter jobs posted within the last 30 days. Handle missing dates.
        # Set to True to enable filtering, False to disable.
        filter_last_30_days = True 
        
        if filter_last_30_days:
            # Replace with pd.Timestamp filtering.
            thirty_days_ago = pd.Timestamp.now(tz="UTC") - pd.Timedelta(days=30)
            # Remove NaT (Not a Time) values from filtering
            df = df[df['Datetime'].notna() & (df['Datetime'] >= thirty_days_ago)]

        # Show the actual number of unique jobs extracted.
        unique_count = len(df)
        print(f"Unique jobs extracted (filtered): {unique_count}")

        # Prepare final dataframe by dropping Datetime helper column
        df = df.drop(columns=['Datetime'])
        # Ensure correct column order
        df = df[['Title', 'Company', 'Job Category', 'Job Type', 'Date Posted', 'Apply URL']]
        df.to_csv(output_path, index=False)
        print(f"Filtered data with {unique_count} jobs saved to {output_path}")
    else:
        print("No jobs found in RSS feed.")

if __name__ == "__main__":
    scrape_weworkremotely_rss()
