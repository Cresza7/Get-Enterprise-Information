text = str(input('请输入Cookies内容: '))

list1 = text.split('; ')

str1 = ''
for i in list1:
    i = i.replace('=', "': '")
    str1 = str1 + f"'{i}'" + ', '

print(str1)

