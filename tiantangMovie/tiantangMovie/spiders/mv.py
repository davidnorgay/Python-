import scrapy
from tiantangMovie.items import TiantangmovieItem

class MvSpider(scrapy.Spider):
    name = "mv"
    allowed_domains = ["www.dytt8.net"]
    start_urls = ["http://www.dytt8.net/index.htm"]

    def parse(self, response):
        a_list=response.xpath("//div[@class='co_content8']//td//a[2]")
        for i in a_list:
            name=i.xpath("./text()").extract_first()
            href=i.xpath("./@href").extract_first()
            url='http://www.dytt8.net'+href
            print(name,url)
            yield scrapy.Request(url=url,callback=self.parse_second,meta={'name':name})

    def parse_second(self,response):
        src=response.xpath('//div[@id="Zoom"]//img/@src').extract_first()
        name=response.meta['name']
        movie=TiantangmovieItem(src=src,name=name)
        yield movie
        print(src)

