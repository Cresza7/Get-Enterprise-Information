"""
Gets the corresponding URL based on company name from TYC and saves it to a CSV file
"""
import json
import re
import requests
import csv


class SearchCompany(object):
    def __init__(self, name):
        self.company_name = name
        self.urls = []
        self.resultJson = None

        # Encoding selection
        self.encode = 'utf-8'

        # Configure request headers (it is recommended to add more browser features)
        # Request headers
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 '
                          'Safari/537.36 Edg/129.0.0.0',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6'
        }

        # Authentication cache, periodic updates are required after logging into the account
        # Enter the information you obtained after logging into your account (the actual content has been omitted here)
        self.cookies = {'auth_token': ''}

    def request_save_url(self):
        """
        Get the corresponding URL and save it as TXT or HTML
        """
        # Check if company name is compliant, concatenate query webpage
        if not isinstance(self.company_name, str):
            print('Error: Please enter the correct content (string type)')

        url = 'https://www.tianyancha.com/nsearch?key=' + self.company_name

        try:
            response = requests.get(url, headers=self.headers, timeout=10, cookies=self.cookies)
            response.raise_for_status()  # Automatically detect HTTP errors
            # print(response.content.decode('utf-8'))
        except requests.exceptions.RequestException as e:
            print(f'Request failed: {e}')
            exit()

        # Web page converted to Python dictionary
        self.resultJson = json.dumps(str(response.content, encoding=self.encode))
        # Binary code converted to recognizable characters
        self.resultJson = self.resultJson.encode(self.encode).decode('unicode-escape')
        # print(self.resultJson)

        # Save HTML file (two ways, optional non-essential)
        # 1. Binary write (preserves original encoding)
        with open('data/urls_page.html', 'wb') as f:
            f.write(response.content)
            print('HTML file saved')
        # 2. Text write (encoding needs to be confirmed)
        with open('data/urls_page.txt', 'w', encoding=self.encode) as f:
            f.write(self.resultJson)
            print('Text file saved')

    def get_company_url(self, max_count=10):
        """
        Get URLs of companies with similar names
        :param max_count: Maximum number of extractions
        :return: List of extracted URLs
        """
        # Start crawling URLs directly
        data = self.resultJson
        data_list = data.split('\n')
        # print(len(data_list))
        count = 0
        for line in data_list:
            patten = re.compile(r'<a class="index_alink__zcia5 link-click" href="(.*?)" target="_blank"><span>')
            # Consider possible spaces and attribute order changes
            pattern1 = re.compile(
                r'<a\s+class="index_alink__zcia5\s+link-click"[^>]*?href="(.*?)"[^>]*?target="_blank"[^>]*?>\s*<span>',
            )

            results = patten.findall(line)
            if results:
                # Many results will be matched in the same line, need to count in the same line
                for url in results:
                    self.urls.append(url)
                    count += 1
                    if count >= max_count:
                        return self.urls
        else:
            print('No company details URL obtained')

    def save_to_csv(self, filename='data/urls.csv'):
        """
        Save extracted URLs to CSV file
        :param filename: Output file name
        """
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                # Write header
                writer.writerow(['Serial Number', 'URL'])
                # Write data
                for i, url in enumerate(self.urls, 1):
                    writer.writerow([i, url])
            print(f'Successfully saved {len(self.urls)} URLs to {filename}')
        except Exception as e:
            print(f'Failed to save file: {str(e)}')


if __name__ == '__main__':
    company_url = SearchCompany('中国工商银行')
    company_url.request_save_url()
    company_url.get_company_url(5)
    print(company_url.urls)
    company_url.save_to_csv()
