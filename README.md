# In Search of Reason – DSA Transparency Database exploratory study

<!-- Add the DOI badge:
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
-->

Exploratory analysis of the **statements of reasons (SoRs)** that online platforms submit to the
[DSA Transparency Database](https://transparency.dsa.ec.europa.eu/) of the European Commission.
The notebooks look at the free text fields in which platforms state the grounds, explanations and facts behind
their moderation decisions.

This repository accompanies the article **In Search of Reason. Are Statements of Reason Under the Digital Services Act a Valuable Source of Information on Content Moderation Practices?** (https://doi.org/10.2139/ssrn.5257655). It contains the notebooks
behind the analyses and the scripts used to obtain the data. It is aimed at showcasing the outputs of the exploratory study on the data extracted from the DSA Database.

The study was carried out twice:

| Study | Period covered |
|---|---|
| **2024 study** | 01/07/2024–30/09/2024 |
| **2026 follow-up study** | 01/11/2026–07/11/2026 |

**Read the notebooks online (no installation needed):**
hhttps://DKuba24.github.io/in-search-of-reason-dsa/

## Platforms and notebooks

| Platform | 2024 study | 2026 follow-up | Records analysed (2024 / 2026) |
|---|---|---|---|
| Facebook | [`part 1 (Jul)`](facebook/2024_study/facebook_2024_study_part1_july.ipynb) · [`html`](facebook/2024_study/facebook_2024_study_part1_july.html)<br>[`part 2 (Aug)`](facebook/2024_study/facebook_2024_study_part2_august.ipynb) · [`html`](facebook/2024_study/facebook_2024_study_part2_august.html)<br>[`part 3 (Sep)`](facebook/2024_study/facebook_2024_study_part3_september.ipynb) · [`html`](facebook/2024_study/facebook_2024_study_part3_september.html) | [`notebook`](facebook/2026_followup/facebook_2026_followup.ipynb) · [`html`](facebook/2026_followup/facebook_2026_followup.html) | 119,171,681 (40,065,542 + 39,994,212 + 39,111,927) / 8,690,220 |
| Instagram | [`notebook`](instagram/2024_study/instagram_2024_study.ipynb) · [`html`](instagram/2024_study/instagram_2024_study.html) | [`notebook`](instagram/2026_followup/instagram_2026_followup.ipynb) · [`html`](instagram/2026_followup/instagram_2026_followup.html) | 13,130,630 / 1,122,484 |
| LinkedIn | [`notebook`](linkedin/2024_study/linkedin_2024_study.ipynb) · [`html`](linkedin/2024_study/linkedin_2024_study.html) | [`notebook`](linkedin/2026_followup/linkedin_2026_followup.ipynb) · [`html`](linkedin/2026_followup/linkedin_2026_followup.html) | 130,991 / 9,149 |
| Reddit | [`notebook`](reddit/2024_study/reddit_2024_study.ipynb) · [`html`](reddit/2024_study/reddit_2024_study.html) | [`notebook`](reddit/2026_followup/reddit_2026_followup.ipynb) · [`html`](reddit/2026_followup/reddit_2026_followup.html) | 210,317 / 10,129 |
| Snapchat | [`notebook`](snapchat/2024_study/snapchat_2024_study.ipynb) · [`html`](snapchat/2024_study/snapchat_2024_study.html) | [`notebook`](snapchat/2026_followup/snapchat_2026_followup.ipynb) · [`html`](snapchat/2026_followup/snapchat_2026_followup.html) | 968,478 / 141,683 |
| X | [`notebook`](x/2024_study/x_2024_study.ipynb) · [`html`](x/2024_study/x_2024_study.html) | [`notebook`](x/2026_followup/x_2026_followup.ipynb) · [`html`](x/2026_followup/x_2026_followup.html) | 210,184 / 104,373 |
| YouTube | [`notebook`](youtube/2024_study/youtube_2024_study.ipynb) · [`html`](youtube/2024_study/youtube_2024_study.html) | [`notebook`](youtube/2026_followup/youtube_2026_followup.ipynb) · [`html`](youtube/2026_followup/youtube_2026_followup.html) | 28,114,605 / 1,233,511 |

*Records analysed* = rows of the merged data file loaded in each notebook (10–11 selected columns, see "Data").

**Note on Facebook:** the Facebook data were too large to be processed in one go with pandas, so the 2024 study is split
into three notebooks, one for each month of the three-month period (July, August, September 2024). The 2026 follow-up
covers only one week and is a single notebook.

**Note on TikTok:** TikTok is not included at this time. Its platform ID is still listed in
`scripts/Statement_downloader.py`.

## Repository structure

```
.
├── README.md
├── index.html                     landing page of the online (GitHub Pages) version
├── requirements.txt               Python libraries needed
├── CITATION.cff                   how to cite this repository
├── LICENSE, LICENSE-CONTENT.md    licences
├── scripts/
│   ├── Statement_downloader.py    downloads the data archives from the Database
│   └── merger.py                  merges the partial .csv files of one platform
└── <platform>/                    facebook, instagram, linkedin, reddit, snapchat, x, youtube
    ├── 2024_study/                <platform>_2024_study.ipynb  + .html
    └── 2026_followup/             <platform>_2026_followup.ipynb  + .html
```

Each study folder holds the notebook (`.ipynb`) and a static, already executed copy of it (`.html`).

## Data

The data are **not** stored in this repository (a few GB per platform and study). They come from the
public [DSA Transparency Database](https://transparency.dsa.ec.europa.eu/), "data download" section.

* **Obtained with:** `scripts/Statement_downloader.py` (date range and platform IDs are set at the top of the script).
* **Selected columns:** `decision_ground`, `decision_ground_reference_url`, `illegal_content_legal_ground`,
  `illegal_content_explanation`, `incompatible_content_ground`, `incompatible_content_explanation`,
  `incompatible_content_illegal`, `decision_facts`, `category`, `automated_detection`, `automated_decision`.
  This is the list in `scripts/merger.py`, i.e. the column set of the 2026 follow-up files. To keep memory use manageable for
  datasets of this size, columns judged irrelevant were left out already at the merging stage, and the column list varied slightly
  between merging runs (`category` and `content_type` were tested and found not relevant). As a result, the 2024 files contain the ten
  core columns (the Reddit, LinkedIn and Snapchat 2024 files additionally contain `content_type`, which their notebooks drop), and
  the 2026 files additionally contain `category`. Neither column is used in any analysis.
* **Not archived here:** the data total over 300 GB, so they are not deposited. The executed `.html` notebooks preserve
  the outputs. Past records are not normally changed, so downloading the same period again should return the same data.
  Availability of the daily dumps is governed by the Database's
  [Data Retention Policy](https://transparency.dsa.ec.europa.eu/page/data-retention-policy). Since 18 February 2025 the
  daily dumps are downloadable for five years after their creation (previously 18 months); afterwards they are moved to
  cold storage. The 2024 files were still available when checked in December 2026. If the policy is unchanged, the
  2024 files remain downloadable until 2029 and the 2026 files until 2031. The policy may change, so check the page.

Before reusing the data, check the Database's own terms of reuse.

## How to reproduce

1. **Install Python 3.12** (the analyses ran on 3.12.1) and the libraries:
   `pip install -r requirements.txt`
2. **Get the data** by rebuilding it from the Database:
   1. In `scripts/Statement_downloader.py` set `START_DATE`, `END_DATE` (DD-MM-YYYY) and, if needed, `plat_ID`; run
      `python Statement_downloader.py`. Archives are saved in `./repository/<Platform>/`.
   2. The archives are compressed twice: **extract them manually** and put the resulting partial `.csv` files
      of one platform into a folder called `data` next to `merger.py`.
   3. Run `python merger.py`. It writes `PlatformData.csv`.
   4. **Rename** `PlatformData.csv` to the filename the notebook expects (e.g. `RedditData.csv`; the exact name is in the
      `pd.read_csv(...)` line near the top of each notebook).
3. **Place the `.csv` file in the same folder as the notebook** (e.g. `reddit/2026_followup/`). The expected filenames are not
   fully uniform, so always use the one in the notebook's `pd.read_csv(...)` line. Known examples:

   | Notebook | Expected file |
   |---|---|
   | Reddit (both studies) | `RedditData.csv` |
   | Instagram (both studies) | `InstaData.csv` |
   | LinkedIn 2024 study | `LinkedInData.csv` |
   | LinkedIn 2026 follow-up | `LinkedData.csv` |
   | Snapchat (both studies) | `SnapchatData.csv` |
   | X (both studies) | `XData.csv` |
   | YouTube (both studies) | `YTData.csv` |
   | Facebook 2024 study | `07FBData.csv`, `08FBData.csv`, `09FBData.csv` (one per part) |
   | Facebook 2026 follow-up | `FBData.csv` |

4. Run `jupyter lab`, open the notebook and *Run → Run All Cells*.

## How to cite

You may cite the article (for the findings), this repository (for the full detail of the analyses), or both.

**The article:**
> Klafkowska-Waśniowska, Katarzyna and Drąg, Jakub (2025). In Search of Reason. Are Statements of Reason Under the Digital Services Act a Valuable Source of Information on Content Moderation Practices?. SSRN. https://doi.org/10.2139/ssrn.5257655

**The notebooks and scripts (this repository)** [[add after the Zenodo DOI exists]]:
> Drąg, Jakub (2026). *In Search of Reason – DSA Transparency Database exploratory study* (Version 1.0.0)
> [Software/Notebooks]. Zenodo. https://doi.org/10.5281/zenodo.[[XXXXXXX]]

GitHub also offers a "Cite this repository" button (right-hand side of the repository page), generated from `CITATION.cff`.

## Licence

* Code in `scripts/`: MIT (`LICENSE`).
* Notebooks, HTML exports and documentation: CC BY 4.0 (`LICENSE-CONTENT.md`).
* Data: property of their source (DSA Transparency Database, European Commission) – not covered by these licences.

Parts of the code and documentation were drafted with the help of generative AI tools and reviewed by the author.

## Contact
https://orcid.org/0009-0007-3417-4075
