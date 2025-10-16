import urllib.request
import urllib.parse

def create_request(page):
    header={
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'    }
    url='https://movie.douban.com/j/chart/top_list?type=5&interval_id=100%3A90&action=&'
    name={
        'start':(page-1)*20,
        'limit':20
    }
    url=url+urllib.parse.urlencode(name)

    request=urllib.request.Request(url=url,headers=header)
    #https://movie.douban.com/j/chart/top_list?type=5&interval_id=100%3A90&action=&start=0&limit=20
    return request

def get_content(request):
    response=urllib.request.urlopen(request)
    content=response.read().decode('utf-8')
    return content

def download_content(content,page):
    with open('douban_'+str(page)+'.json','w',encoding='utf-8') as fl:
        fl.write(content)

if __name__ =='__main__':
    start_page=int(input("input the start_page:"))
    end_page=int(input("input the end_page:"))

    for page in range(start_page,end_page+1):
        request=create_request(page)
        content=get_content(request)
        download_content(content,page)
