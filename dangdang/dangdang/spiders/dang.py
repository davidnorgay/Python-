import scrapy
#导入item文件中的类
from dangdang.items import DangdangItem

class DangSpider(scrapy.Spider):
    name = "dang"
    allowed_domains = ["category.dangdang.com"]
    start_urls = ["https://category.dangdang.com/cp01.01.02.00.00.00.html"]

    #进行多页爬取
    base_url='https://category.dangdang.com/pg'
    page=1

    def parse(self, response):
        #src=//ul[@id="component_59"]/li//img/@src
        #name=//ul[@id="component_59"]/li//img/@alt
        #price=//ul[@id="component_59"]/li//p[@class="price"]/span[1]
        li_list=response.xpath('//ul[@id="component_59"]/li')

        for li in li_list:
            #注意，这里的图片来源有一个懒加载，因此不是获取src
            src=li.xpath('.//img/@data-original').extract_first()
            #第一张图片是没有data-original的，只有src,因此第一个src输出应该是NONE
            if src:
                src=src
            #获取不到data-original就获取src，即此时src变量值为NONE
            else:
                src=li.xpath('.//img/@src').extract_first()
            name=li.xpath('.//img/@alt').extract_first()
            price=li.xpath('.//p[@class="price"]/span[1]').extract_first()

            book=DangdangItem(src=src,name=name,price=price)
            #获取一个数据就交给pipelines，yield相当于return但是是每获取到一个数据就return一次，进行多次的return
            yield book

#进行多页爬取
        #最大100页
        if self.page<100:
            self.page+=1
            url=self.base_url+str(self.page)+'cp01.01.02.00.00.00.html'
            yield scrapy.Request(url=url,callback=self.parse)