# Get Enterprise Information

This project is a Python-based web crawler designed to automatically fetch basic information and geospatial coordinates of enterprises. By providing a list of company names, it can retrieve details such as company profile, business scope, industry, and registered address from TYC, and then obtain the corresponding latitude and longitude coordinates through the Gaode Maps API.

Fifty representative companies were selected and their order was randomly rearranged in `data/CompanyData.xlsx`. `data/CompanyDataDone.xlsx`  is the output file.

## Features

- **Automated Information Retrieval**: Automatically searches for and scrapes enterprise information based on company names.
- **Coordinate Conversion**: Converts registered addresses into latitude and longitude coordinates.
- **Data Export**: Saves the collected information in an Excel file for easy viewing and analysis.
- **Extensible**: The code is modular, making it easy to add new data fields or crawling sources.

## How It Works

The project consists of the following main modules:

1. **`MainSearchCatch.py`**: The main execution script that orchestrates the entire process. It reads company names from an Excel file, calls other modules to fetch information, and saves the results.
2. **`SearchCompany.py`**: Searches for companies on TYC by name and retrieves the URLs of their respective pages.
3. **`CatchInfo.py`**: Scrapes detailed information from a given company's TYC page, including its profile, business scope, and address.
4. **`CatchCoordinate.py`**: Uses the Gaode Maps API to convert addresses into latitude and longitude coordinates.
5. **`Cookies_to_keyvalue.py`**: A utility script to convert browser cookie strings into a format usable by the project.

## Configuration

Before running the project, you need to configure the following:

### 1. Gaode Maps API Key

This project uses the Gaode Maps API to obtain geographic coordinates. You need to apply for a free API key on the [Gaode Maps Open Platform](https://lbs.amap.com/).

Once you have the key, create a `.env` file in the project's root directory and add the following line:

```
MAP_API_KEY=your_gaode_api_key
```

### 2. Website Cookies

To access company data, you need to provide an authentication cookie. Follow these steps to obtain it:

Can use the `Cookies_to_keyvalue.py` script to convert the copied cookie string into a Python dictionary format.

### 3. Input File

Prepare an Excel file named `CompanyData.xlsx` in the `data/` directory. This file should contain a sheet named `公司基本信息` with a column named `公司名称` with the list of company names you want to search for.


## Project Structure

```
.
├── data/
│   ├── CompanyData.xlsx    # Input file with company names
│   ├── CompanyDataDone.xlsx # Output file with collected data
│   ├── info_page.txt       # Temporary file for scraped page content
│   └── urls_page.txt       # Temporary file for search result URLs
├── CatchCoordinate.py      # Module for coordinate conversion
├── CatchInfo.py            # Module for scraping company information
├── Cookies_to_keyvalue.py  # Utility for cookie conversion
├── MainSearchCatch.py      # Main execution script
└── SearchCompany.py        # Module for searching companies
```

## Disclaimer

This project is for educational and research purposes only. The data is obtained from public sources on the internet, and its accuracy and timeliness are not guaranteed.

**Users must comply with the terms of service of the respective websites and the relevant laws and regulations. This project must not be used for any commercial or malicious purposes. The developers of this project are not responsible for any legal consequences arising from its use.**