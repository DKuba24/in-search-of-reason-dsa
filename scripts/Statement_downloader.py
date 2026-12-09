
#! python3
"""
Statement_downloader.py

Downloads the "full" data archives of the DSA Transparency Database
(https://transparency.dsa.ec.europa.eu/explore-data/download)
for the platforms listed in plat_ID and the period START_DATE - END_DATE.

HOW TO USE
  1. Edit START_DATE / END_DATE (format DD-MM-YYYY) and, if needed, plat_ID
     (platform name -> platform ID used by the database) below.
     The date ranges used for each study are listed in the repository README.
     The values currently set below are those of the 2026 follow-up study.
  2. Run:  python Statement_downloader.py
  3. Archives are saved as ./repository/<Platform>/<download_id>-full.zip

NEXT (manual) STEP
  The archives are compressed twice. Extract them manually and put the
  resulting partial .csv files into a folder called "data" next to merger.py
  (one platform at a time). Then run merger.py.
"""

import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


START_DATE = '01-11-2026'
END_DATE = '07-11-2026'

plat_ID = {
    'Facebook': '32',
    'X': '22',
    'TikTok': '30',
    'Reddit': '58',
    'YouTube': '27',
    'Instagram': '33',
    'Snapchat': '34',
    'LinkedIn': '35'
}

session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0'
})

for platform, ID in plat_ID.items():

    url = (
        'https://transparency.dsa.ec.europa.eu/explore-data/download'
        f'?from_date={START_DATE}'
        f'&to_date={END_DATE}'
        f'&platform_id={ID}'
    )

    print(f'\nProcessing platform: {platform}')

    save_dir = f'./repository/{platform}'
    os.makedirs(save_dir, exist_ok=True)

    # Retrieve the download page
    res = session.get(url, timeout=60)
    res.raise_for_status()

    soup = BeautifulSoup(res.content, 'html.parser')

    # Find full archive download links
    zip_links = []

    for link in soup.find_all('a', href=True):
        href = link['href']

        if '/download-file/' in href and href.rstrip('/').endswith('/full'):
            zip_links.append(urljoin(url, href))

    # Remove duplicates
    zip_links = list(dict.fromkeys(zip_links))

    print(f'Found {len(zip_links)} full archives for {platform}.')

    if not zip_links:
        print('WARNING: No download links found.')
        print(f'HTTP status: {res.status_code}')
        print(f'Final URL: {res.url}')
        continue

    for link in zip_links:

        # Extract download ID from URL
        path = urlparse(link).path.rstrip('/')
        download_id = path.split('/')[-2]

        file_name = os.path.join(
            save_dir,
            f'{download_id}-full.zip'
        )

        print(f'Downloading {file_name}...')

        # Download archive
        zip_res = session.get(link, stream=True, timeout=300)
        zip_res.raise_for_status()

        with open(file_name, 'wb') as file:
            for chunk in zip_res.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    file.write(chunk)

        print(f'Saved {file_name}')

print('\nAll downloads completed.')
