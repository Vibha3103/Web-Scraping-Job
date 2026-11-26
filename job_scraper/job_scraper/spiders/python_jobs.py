import scrapy
from job_scraper.items import JobItem

class PythonJobsSpider(scrapy.Spider):
    name = "python_jobs"
    allowed_domains = ["python.org"]
    start_urls = ["https://www.python.org" + "/jobs/"]

    def parse(self, response):
        for job in response.css("ol.list-recent-jobs li"):
            item = JobItem()
            item["title"] = job.css("h2.listing-company span.listing-company-name a::text").get()

            company_texts = job.css("h2.listing-company span.listing-company-name::text").getall()
            item["company"] = "".join(company_texts).strip()

            item["location"] = job.css("span.listing-location a::text").get()
            item["job_type"] = ", ".join(job.css("span.listing-job-type a::text").getall())
            item["posted_date"] = job.css("span.listing-posted time::text").get()

            relative_url = job.css("h2.listing-company span.listing-company-name a::attr(href)").get()
            item["job_url"] = response.urljoin(relative_url)

            yield item

        next_page = response.css("ul.pagination li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
