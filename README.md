# census
Analysis of US census data by age and race/ethnicity, to *update* the 2019 Pew Research Center report on the [most common age among US racial and ethnic groups](https://www.pewresearch.org/short-reads/2019/07/30/most-common-age-among-us-racial-ethnic-groups/).

## 2026 update
In December 2026 the most common age is 66 for White Americans, 36 for Asian Americans, 26 for Black Americans and 19 for Hispanic Americans. Across everyone it is 26, and 67 million people are 65 or older.

![US population by age and group, December 2026](./assets/us-population-by-age-december-2026.png)
![Age profile of each group, 2020 and 2026](./assets/age-profiles-2020-2026.png)

* `census_2026.ipynb`: the analysis, with a population pyramid, cohort changes and an extrapolation to 2036 and 2046
* `index.html`: interactive version; open it in a browser

**Data.** Census Bureau [Vintage 2025](https://www.census.gov/data/datasets/time-series/demo/popest/2020s-national-detail.html) (NC-EST2025-ALLDATA). Estimates run to July 1, 2025; December 2026 is a Census projection. The repository holds an extract for December 2020, 2025 and 2026 (`census_data/nc-est2025-december-extract.csv`). Run `python census_data/download_vintage2025.py` to get the full monthly files.

**Groups.** Hispanic is of any race; all other groups are non-Hispanic. The 2024 notebook counted only White Hispanics as "Hispanic", and included Hispanics in the Black, Asian and other groups, so its curves are not directly comparable. The two vintages also differ.

## December 2024 version
`census.ipynb`, based on Vintage 2023:

![Total US population by age and characteristics in December 2024](./assets/Total-US-population-by-Age-and-Characteristics-in-December-2024-A-Islegen-Wojdyla.jpg)

I've used this data in my blog post and my Bluesky post:
* [Missing millions – Subliminal](http://antoine.wojdyla.fr/blog/2025/01/07/missing-millions/)
* [Antonymous – Bluesky](https://bsky.app/profile/antonymous.bsky.social/post/3lbuprrxg7s2v)
