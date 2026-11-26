import scrapy

class JobItem(scrapy.Item):
    title = scrapy.Field()
    company = scrapy.Field()
    location = scrapy.Field()
    job_type = scrapy.Field()
    posted_date = scrapy.Field()
    job_url = scrapy.Field()
