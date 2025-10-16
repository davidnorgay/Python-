import urllib.request
from lxml import etree

def create_request(page):
    if (page==1):
        url="https://sc.chinaz.com/tupian/dangaotupian.html"
    else:
        url="https://sc.chinaz.com/tupian/dangaotupian_"+str(page)+".html"
    headers={
        "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
    }
    request=urllib.request.Request(url=url,headers=headers)
    return request

def get_content(request):
    content=urllib.request.urlopen(request).read().decode('utf-8')
    return content

def download_content(content,page):
    tree=etree.HTML(content)
    name_list=tree.xpath('//div[@class="container"]//div/img/@alt')
    img_list=tree.xpath('//div[@class="container"]//div/img/@data-original')
    for i in range(len(img_list)):
        url='https:'+img_list[i]
        print(name_list[i],url[:-6]+url[-4:])
        if(url[-3:]=="jpg"):
            urllib.request.urlretrieve(url=url,filename=name_list[i]+'.jpg')
        else:
            urllib.request.urlretrieve(url=url, filename=name_list[i] + '.png')


if __name__ == '__main__':
    begin_page=int(input("input the beginning page:"))
    end_page=int(input("input the end page:"))

    for page in range(begin_page,end_page+1):
        request=create_request(page)
        content=get_content(request)
        download_content(content,page)