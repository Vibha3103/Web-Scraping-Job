import psycopg
from itemadapter import ItemAdapter

class PostgresPipeline:
    def open_spider(self):
        self.conn = psycopg.connect(
            host="localhost",
            dbname="tech_jobs_db",
            user="postgres",
            password="kadamba", 
            port="5432"
        )
        self.cur = self.conn.cursor()
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                company VARCHAR(255),
                location VARCHAR(255),
                job_type VARCHAR(100),
                posted_date VARCHAR(100),
                job_url TEXT UNIQUE NOT NULL,
                scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        self.conn.commit()

    def close_spider(self):
        self.conn.commit()
        self.cur.close()
        self.conn.close()

    def process_item(self, item):
        adapter = ItemAdapter(item)
        title = (adapter.get("title") or "").strip()
        company = (adapter.get("company") or "Unknown").strip()
        location = (adapter.get("location") or "Remote / Unspecified").strip()
        job_type = (adapter.get("job_type") or "Not specified").strip()
        posted_date = (adapter.get("posted_date") or "").strip()
        job_url = adapter.get("job_url")

        query = """
            INSERT INTO jobs (title, company, location, job_type, posted_date, job_url)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (job_url) DO UPDATE SET
                title = EXCLUDED.title,
                location = EXCLUDED.location,
                job_type = EXCLUDED.job_type,
                scraped_at = CURRENT_TIMESTAMP;
        """
        self.cur.execute(query, (title, company, location, job_type, posted_date, job_url))
        self.conn.commit()
        return item
