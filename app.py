from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

UPSTASH_DB_URL = os.environ.get("UPSTASH_REDIS_DB_URL")
UPSTASH_TOKEN = os.environ.get("UPSTASH_TOKEN")
BASE_URL = os.environ.get("BASE_URL")

@app.route('/')
def homepage():
    return render_template('index.html', hide_or_show='hide', hide_or_not='hide')

@app.route('/shrink', methods=['POST'])
def shrink():
    long_url = request.form.get("link").strip()
    alias = request.form.get("alias").strip().lower()
    header = {
        'Authorization': f'Bearer {UPSTASH_TOKEN}'
    }
    try:
        check_url = UPSTASH_DB_URL + "/exists/" + alias
        response = requests.get(check_url, headers=header)
        if response.status_code == 200:
            data = response.json()
            if data['result'] == 0:
                add_url = UPSTASH_DB_URL
                try:
                    n_response = requests.post(add_url, headers=header, json=["SET", alias, long_url])
                    data_comf = n_response.json()
                    if data_comf["result"].lower() == "ok":
                        shrnk_link = BASE_URL + f"/redirect?code={alias}"
                        return render_template('index.html', final_link=shrnk_link, hide_or_show='hide', hide_or_not='shw2')
                    else:
                        return render_template('error.html', text="Failed to shrink the url...")
                except Exception as e:
                    return render_template('error.html', text=f"Error occured: {str(e)}")
            else:
                return render_template('index.html', hide_or_show='shw1', hide_or_not='hide')
        else:
            return render_template('error.html', text="Database service is having issues, please try again later....")
    except Exception as e:
        return render_template('error.html', text=f"Error occured: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)