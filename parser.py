import requests
from bs4 import BeautifulSoup
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

URL = "https://realpython.github.io/fake-jobs/"

HOST     = os.getenv("DB_HOST", "localhost")
USER     = os.getenv("DB_USER", "root")
PASSWORD = os.getenv("DB_PASSWORD", "mnzbosco")
DATABASE = os.getenv("DB_NAME", "jobs_db")

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

cards = soup.find_all("div", class_="card-content")

jobs = []
for card in cards:
    title    = card.find("h2", class_="title").text.strip()
    company  = card.find("h3", class_="company").text.strip()
    location = card.find("p", class_="location").text.strip()
    date     = card.find("time").text.strip()
    
    jobs.append([title, company, location, date])

conn = mysql.connector.connect(
    host=HOST,
    user=USER,
    password=PASSWORD,
    database=DATABASE
)

cursor = conn.cursor()

cursor.execute("""
    create table if not exists jobs (
        id          int auto_increment primary key,
        title       varchar(200),
        company     varchar(200),
        location    varchar(200),
        date_posted varchar(50)
    )
""")

sql = "INSERT INTO jobs (title, company, location, date_posted) VALUES (%s, %s, %s, %s)"
cursor.executemany(sql, jobs)

conn.commit()

cursor.close()
conn.close()