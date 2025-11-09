"""
Main file for retrieving enterprise information by company name
Since the provided names are highly similar to the enterprise registration information, 
we crawl the first search result by default
"""
import os
import time
import threading
import pandas as pd
from CatchInfo import CatchInfo
from SearchCompany import SearchCompany
from CatchCoordinate import save_coordinate


def catch_info(name):
    """
    Retrieve company information

    :param name: Company name
    :return: Returns list -> [Company Introduction, Business Scope, Industry, Registered Address]
    """
    # Get company URL
    company = SearchCompany(name)
    # print(name)
    company.request_save_url()
    url = str(company.get_company_url(1)[0])
    time.sleep(1)

    # Retrieve company information from URL
    company_info = CatchInfo(url)
    company_info.get_save_html()
    get_info_thread = threading.Thread(target=company_info.get_intro)
    get_product_thread = threading.Thread(target=company_info.get_product)
    get_industry_thread = threading.Thread(target=company_info.get_industry)
    get_address_thread = threading.Thread(target=company_info.get_address)
    get_info_thread.start()
    get_product_thread.start()
    get_industry_thread.start()
    get_address_thread.start()
    time.sleep(1)

    return company_info.company


class CompanyDataUpdate(object):
    def __init__(self, file_path='data/CompanyData.xlsx', save_path='data/CompanyDataDone.xlsx',
                 sheet_name='公司基本信息'):
        self.path = file_path
        self.output_path = save_path
        self.sheet_name = sheet_name
        self.data = pd.read_excel(self.path, self.sheet_name)

    def main(self):
        data = pd.read_excel(self.path, self.sheet_name)
        for index, row in data.iterrows():
            company_name = row['公司名称']
            company_info = catch_info(company_name)
            data.at[index, '公司简介'] = company_info[0] if len(company_info) > 0 else ''
            data.at[index, '经营范围'] = company_info[1] if len(company_info) > 1 else ''
            data.at[index, '所属行业'] = company_info[2] if len(company_info) > 2 else ''
            data.at[index, '注册地址'] = company_info[3] if len(company_info) > 3 else ''
            time.sleep(1)
        data.to_excel(self.output_path, sheet_name='公司基本信息', index=False)
        api_key = os.getenv('MAP_API_KEY')
        if not api_key:
            raise ValueError('GAODE_API_KEY not found in environment variables!')
        save_coordinate(self.output_path, api_key, self.sheet_name)


if __name__ == '__main__':
    searcher = CompanyDataUpdate(file_path='data/CompanyData.xlsx',sheet_name='公司基本信息', save_path='data/CompanyDataDone.xlsx',)
    searcher.main()
