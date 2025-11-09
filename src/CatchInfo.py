"""
Basic enterprise information query on TYC
"""
import re
import requests
import json
import time
import threading


class CatchInfo(object):
    def __init__(self, url=''):
        self.company = []
        self.company_intro = ''
        self.company_product = ''
        self.company_industry = ''
        self.company_address = ''
        self.resultJson = None
        # Encoding selection
        self.encode = 'utf-8'

        # 1. Configure request headers (suggest adding more browser features)
        # 1.1 TYC URL
        self.url = url

        # 1.2 Request headers
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 '
                          'Safari/537.36 Edg/129.0.0.0',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6'
        }

        # 1.3 Authentication cache, may need periodic updates after logging into the account
        self.cookies = {'auth_token': ''}

        # # 1.4 Proxy IP (set as needed)
        # proxies = {'http': 'http://10.10.1.10:3128', 'https': 'http://10.10.1.10:1080'}

        # # 2. (API query, cannot be used without purchase)
        # appKey = 'appKey'
        # secretKey = 'secretKey'
        # reqInterNme = 'https://.qcc.com/'
        # paramStr = 'keyword=中国工商银行股份有限公司'
        # url = reqInterNme + paramStr
        # # Http request header settings
        # timespan = str(int(time.time()))
        # token = appKey + timespan + secretKey;
        # hl = hashlib.md5()
        # hl.update(token.encode(encoding=encode))
        # token = hl.hexdigest().upper()
        # print('MD5 encrypted result: ' + token)
        # # Set request Url - please set Url yourself
        # reqInterNme = 'https://api.qichacha.com/'
        # paramStr = 'keyword=中国工商银行股份有限公司'
        # url = reqInterNme + '?key=' + appKey + '&' + paramStr;
        # headers = {'Token': token, 'Timespan': timespan}

    def get_save_html(self):
        """
        Get webpage and save as HTML and TXT
        """
        # Send web request
        if self.url == '':
            self.url = 'https://www.tianyancha.com/company/22944923'
        try:
            response = requests.get(self.url, headers=self.headers, timeout=10, cookies=self.cookies)
            response.raise_for_status()  # Automatically detect HTTP errors
            # print(response.content.decode('utf-8'))
        except requests.exceptions.RequestException as e:
            print(f'Request failed: {e}')
            exit()

        # Convert webpage to Python dictionary
        self.resultJson = json.dumps(str(response.content, encoding=self.encode))
        # Convert binary code to recognizable characters
        self.resultJson = self.resultJson.encode(self.encode).decode('unicode-escape')
        # print(self.resultJson)

        # Save HTML file (two methods)
        # 1. Binary write (preserves original encoding)
        with open('data/info_page.html', 'wb') as f:
            f.write(response.content)
            print('HTML file saved')
        # 2. Text write (encoding needs to be confirmed)
        with open('data/info_page.txt', 'w', encoding=self.encode) as f:
            f.write(self.resultJson)
            print('Text file saved')

    def get_intro(self):
        """
        Get company profile
        Save to self.company[0]
        :return: Returns str -> self.company_intro
        """
        data = self.resultJson
        data_list = data.split('\n')

        for line in data_list:
            pattern = re.compile(r'.*简介：</span><span>(.*?)</span></div>', re.IGNORECASE)
            result = re.search(pattern, line)
            if result:
                self.company.append(result.group(1))
                self.company_intro = str(result.group(1))
                return self.company_intro
        else:
            print('Company profile not obtained')

    def get_product(self):
        """
        Get business scope
        Save to self.company[1]
        :return: Returns str -> self.company_product
        """
        data = self.resultJson
        data_list = data.split('\n')
        # Match pattern
        for line in data_list:
            pattern = re.compile(r'.*"businessScope":"(.*?)","', re.IGNORECASE)
            result = re.search(pattern, line)
            if result:
                self.company.append(result.group(1))
                self.company_product = result.group(1)
                return self.company_product
        else:
            print('Business scope not obtained')

    def get_industry(self):
        """
        Get industry
        Save to self.company[2]
        :return: Returns str -> self.company_industry
        """
        data = self.resultJson
        data_list = data.split('\n')

        for line in data_list:
            # pattern = '.*行业</td><td>(.*?)</td><td>'
            pattern = re.compile(
                r'.*国标行业：</span><span class="index_detail-text__Ac9Py index_detail-tooltips__5QOeW index_hoverable__djkjG">(.*?)<i class="index_up-icon__c48_P tic tic-icon-arrow-up index_new-icon__YhFqe">',
                re.IGNORECASE)
            result = re.search(pattern, line)
            if result:
                self.company.append(result.group(1))
                self.company_industry = result.group(1)
                return self.company_industry
        else:
            print('National standard industry not obtained')

    def get_address(self):
        """
        Get registered address
        Save to self.company[3]
        :return: Returns str -> self.company_address
        """
        data = self.resultJson
        data_list = data.split('\n')
        for line in data_list:
            pattern = re.compile(
                r'.*地址：</span><div class="index_address-flex__umT58"><span class="index_detail-address-moretext__9R_Z1"><span class="index_inline-flex__QLDiW">(.*?)</span>',
                re.IGNORECASE)
            pattern1 = re.compile(
                r'.*注册地址<i class="tic tic-circle-question-o index_icon-name__Khq2a"></i></td><td colSpan="3"><div class="index_copy-box__7b6Aq"><span class="index_copy-text__ri7W6">(.*?)</span>',
                re.IGNORECASE)
            result = re.search(pattern, line)
            result1 = re.search(pattern1, line)
            if result:
                self.company.append(result.group(1))
                self.company_address = result.group(1)
                return self.company_address
            elif result1:
                self.company.append(result1.group(1))
                self.company_address = result1.group(1)
                return self.company_address
        else:
            print('Company address not obtained')

    def main(self):
        self.get_save_html()
        get_info_thread = threading.Thread(target=self.get_intro)
        get_product_thread = threading.Thread(target=self.get_product)
        get_industry_thread = threading.Thread(target=self.get_industry)
        get_address_thread = threading.Thread(target=self.get_address)
        get_info_thread.start()
        get_product_thread.start()
        get_industry_thread.start()
        get_address_thread.start()


if __name__ == '__main__':
    company_info = CatchInfo('https://www.tianyancha.com/company/403135518')
    company_info.main()

    # print(company_info.company)
    time.sleep(0.5)
    print(company_info.company_intro)
    print(company_info.company_product)
    print(company_info.company_industry)
    print(company_info.company_address)
