"""
Crawl latitude and longitude information by address
Directly read and write Excel files
"""
import requests
from openpyxl import load_workbook
import os
import time
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def catch_coordinate(key, url='', address=''):
    """
    Get latitude and longitude from company address

    :param key: Gaode map API key
    :param url: Gaode map API URL
    :param address: Company address
    :return: Returns tuple -> (longitude, latitude)
    """
    # Set request parameters
    params = {
        'address': address,
        'key': key,
        'output': 'json'
    }

    # Send web request
    if url == '':
        url = 'https://restapi.amap.com/v3/geocode/geo'
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()         # Automatically detect HTTP errors
        # print(response.content.decode('utf-8'))

        # Parse response data
        data = response.json()

        # Extract latitude and longitude information
        if data['status'] == '1' and data['geocodes']:
            location_str = data['geocodes'][0]['location']
            longitude, latitude = location_str.split(',')
            return float(longitude), float(latitude)
        else:
            print(f'Could not find latitude and longitude information for address {address}')
            return None, None
    except Exception as e:
        print(f'Error occurred while processing address {address}: {str(e)}')
        return None, None


def save_coordinate(file, key, sheet_name='公司基本信息', address_col_name='注册地址', lon_col_name='经度', lat_col_name='纬度'):
    """
    Read address information by column name and save latitude and longitude coordinates

    :param file: Excel file path
    :param sheet_name: Sheet name
    :param key: Gaode map API key
    :param address_col_name: Address column name
    :param lon_col_name: Longitude column name
    :param lat_col_name: Latitude column name
    :return: Save to Excel file
    """
    current_file_path = os.path.abspath(__file__)
    current_directory = os.path.dirname(current_file_path)
    company = load_workbook(current_directory + f'\\{file}')
    ws = company[sheet_name]

    # Find column index corresponding to column name
    header_row = ws[1]
    address_col_index = None
    lon_col_index = None
    lat_col_index = None

    for cell in header_row:
        if cell.value == address_col_name:
            address_col_index = cell.column
        elif cell.value == lon_col_name:
            lon_col_index = cell.column
        elif cell.value == lat_col_name:
            lat_col_index = cell.column

    # Check if all required columns are found
    if address_col_index is None:
        raise ValueError(f'Address column {address_col_name} not found')
    if lon_col_index is None:
        raise ValueError(f'Longitude column {lon_col_name} not found')
    if lat_col_index is None:
        raise ValueError(f'Latitude column {lat_col_name} not found')

    # Process data starting from the second row (first row is header)
    for row in range(2, ws.max_row + 1):
        # Get address information
        address_cell = ws.cell(row=row, column=address_col_index)
        if address_cell.value:  # Only process non-empty addresses
            longitude, latitude = catch_coordinate(key, url='', address=address_cell.value)
            time.sleep(0.2)

            # Write latitude and longitude information
            ws.cell(row=row, column=lon_col_index, value=longitude)
            ws.cell(row=row, column=lat_col_index, value=latitude)

    company.save(current_directory + f'\\{file}')


if __name__ == '__main__':
    # Get API key from environment variables
    api_key = os.getenv('MAP_API_KEY')
    if not api_key:
        raise ValueError('GAODE_API_KEY not found in environment variables!')
    save_coordinate('data/CompanyData.xlsx', api_key, '公司基本信息')
