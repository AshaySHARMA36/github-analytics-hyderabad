# GitHub Developer Analytics – Hyderabad (India)

This project automates the collection and analysis of GitHub developer data
specifically for users in Hyderabad, India with 100+ followers.  
The data was collected using the GitHub REST API and explored using Python, Pandas, StatsModels, and Jupyter Notebook.

The project outputs:
- users.csv (developer profile data)
- repositories.csv (repository-level data)
- analysis.ipynb (Jupyter Notebook EDA)
- github_analysis_report.txt (final insights)
- main.py (scraper)
- scrapping_start.png, scrapping_end.png (scraping screenshots)

------------------------------------------------------------

## Project Objectives

1. Scrape active GitHub users in Hyderabad.
2. Collect profile-level and repository-level metadata.
3. Process data into clean CSV files.
4. Perform exploratory data analysis (EDA).
5. Identify patterns in companies, languages, followers, activity, etc.

------------------------------------------------------------

## Project Structure

github-analytics/
│
├── main.py                
├── analysis.ipynb         
├── github_analysis_report.txt
├── users.csv
├── repositories.csv
├── scrapping_start.png
├── scrapping_end.png
├── .gitignore
└── README.md

------------------------------------------------------------

## Technologies Used

- Python 3
- GitHub REST API
- Requests
- Pandas
- StatsModels
- Jupyter Notebook
- python-dotenv

------------------------------------------------------------

## Environment Setup

Create a .env file in the project folder:

GITHUB_TOKEN=your_github_personal_access_token_here

Install dependencies:

pip install requests pandas python-dotenv statsmodels

------------------------------------------------------------

## Running the Scraper

From the project directory:

python main.py

This will:
- Find Hyderabad developers with 100+ followers
- Fetch their repositories
- Save everything into users.csv and repositories.csv

------------------------------------------------------------

## Running the Analysis (Jupyter Notebook)

Open the notebook:

jupyter notebook analysis.ipynb

The notebook answers 16 analytical questions, including:
- Top followed developers
- Most used languages
- Oldest accounts
- Most common companies
- Correlation between repos and followers
- Regression analysis
- Weekend activity
- Popular licenses
- Most common surnames

------------------------------------------------------------

## Key Insights

1. JavaScript is the most dominant programming language.
2. Microsoft is the most common employer among high-follower developers.
3. Perl had the highest average stars due to a few highly starred repos.
4. Bio length strongly correlates with follower count.
5. The number of repositories does not correlate with follower count.
6. Many developers are active on weekends, indicating strong personal project culture.
7. Hireable users follow more people and are slightly more likely to display email.
8. The most common surname among developers is "Kumar".

Full answers are stored in:  
github_analysis_report.txt

------------------------------------------------------------

## Screenshots

Scraping Started  
![scrapping_start](scrapping_start.png)

Scraping Completed  
![scrapping_end](scrapping_end.png)

------------------------------------------------------------

## Future Improvements

- Add an interactive dashboard (Flask / Streamlit)
- Add multi-city support (Bangalore, Pune, Chennai)
- Build ML models to predict followers
- Add visual charts for languages and stars

------------------------------------------------------------

## Disclaimer

Only public GitHub data is used.  
No private information is accessed or stored.

------------------------------------------------------------

## Contact

Developer: Ashay Sharma  
GitHub: https://github.com/AshaySHARMA36
