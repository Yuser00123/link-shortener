# SHRINKR
It is a website which can shrink any long url. It is made using python flask.
It uses Redis DB to store the links.

![screenshot](https://cdn.hackclub.com/01a2c7f9-6535-7b9f-ad64-d7d725c579d6/shrinkr.yash7.me-2026-12-30-2233.png)

## SETUP
First clone the repository by running,
```
git clone https://github.com/Yuser00123/link-shortener
```
Then go to the repo folder by running,
```
cd link-shortener
```
Then install necessary libraries by running,
```
pip install -r requirements.txt
```
Then set these environment variables in .env file :-
- UPSTASH_REDIS_DB_URL : The upstash redis db url (eg. https://YOUR-DB.upstash.io). To get one [click here!](https://upstash.com/redis)
- UPSTASH_TOKEN : Your upstash redis db token.
- BASE_URL : The url on which the project is hosted (eg. https://shrinkr.yash7.me).
Make sure that you set the base url and upstash redis db url without back slash('/') at the end in the url.

After you set the env vars then run,
python app.py

Then open http://127.0.0.1:5000 on your web browser.

## FEATURES
- Can shrink any link
- Stores link in Upstash Redis DB
- Has admin page to view total no. of links created
- Has a info page also

## DEMO LINK
For demo, [click here!](https://shrinkr.yash7.me/)