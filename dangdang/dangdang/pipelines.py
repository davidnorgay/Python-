# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

#要是用管道的话就必须在settings中开启管道，其中61行的内容进行解开注释
class DangdangPipeline:

    #在爬虫文件开始前就执行的方法
    def open_spider(self, spider):
        self.fp=open('book.json','w',encoding='utf-8')

    #函数中的item就是yield传过来的对象
    def process_item(self, item, spider):
            #以下方法打开文件操作太过频繁，每次书写都要打开文件
            # #注意书写方式是a，追加
            # with open('book.json','a',encoding='utf-8') as fp:
            #     #write方法必须书写字符串，不可写别的数据
            #     fp.write(str(item))

        self.fp.write(str(item))
        return item

    #在爬虫文件执行之后执行的方法
    def close_spider(self,spider):
        self.fp.close()


#多管道下载图片(自定义管道类，并且在settings中开启管道类,即65行的内容）
import urllib.request
class DangDangDownloadPipeline:
    def process_item(self, item, spider):

        url='http:'+item.get('src')
        filename='./books/'+item.get('name')+'.jpg'
        urllib.request.urlretrieve(url,filename)
        return item