from flask import Flask, render_template, request
import requests
import os
import validators
import urllib.parse

app = Flask(__name__)

UPSTASH_DB_URL = os.environ.get("UPSTASH_REDIS_DB_URL")
UPSTASH_TOKEN = os.environ.get("UPSTASH_TOKEN")
BASE_URL = os.environ.get("BASE_URL")

ADMIN_PASS = os.environ.get("ADMIN_PASS")

qr_url = "https://api.qrserver.com/v1/create-qr-code/?size=150x150&data="

@app.route('/')
def homepage():
    return render_template('index.html', hide_or_show='hide', hid_no='hide')

@app.route('/shrink', methods=['POST'])
def shrink():
    long_url = request.form.get("link").strip()
    alias = request.form.get("alias").strip().lower()
    header = {
        'Authorization': f'Bearer {UPSTASH_TOKEN}'
    }
    valid_or_not = validators.url(long_url)
    if valid_or_not == True:
        try:
            check_url = UPSTASH_DB_URL + "/exists/" + alias
            response = requests.get(check_url, headers=header)
            if response.status_code == 200:
                data = response.json()
                if data['result'] == 0:
                    add_url = UPSTASH_DB_URL
                    try:
                        n_response = requests.post(add_url, headers=header, json=["SET", alias, long_url, "EX", 604800])
                        data_comf = n_response.json()
                        if data_comf["result"].lower() == "ok":
                            shrnk_link = BASE_URL + f"/redirect?code={alias}"
                            encoded_link = urllib.parse.quote(shrnk_link, safe="")
                            qr_code = qr_url + encoded_link
                            return render_template('link.html', final_link=shrnk_link, img_src=qr_code)
                        else:
                            return render_template('error.html', text="Failed to shrink the url...")
                    except Exception as e:
                        return render_template('error.html', text=f"Error occured: {str(e)}")
                else:
                    return render_template('index.html', hide_or_show='shw1', hid_no='hide')
            else:
                return render_template('error.html', text="Database service is having issues, please try again later....")
        except Exception as e:
            return render_template('error.html', text=f"Error occured: {str(e)}")
    else:
        return render_template('index.html', hide_or_show='hide', hid_no='shw1')


@app.route('/redirect')
def redirect():
    header = {
        'Authorization': f'Bearer {UPSTASH_TOKEN}'
    }
    key_alias = request.args.get("code")
    if key_alias == None:
        return render_template('error.html', text='There is no url code...')
    else :
        try:
            check_url = UPSTASH_DB_URL + "/exists/" + key_alias
            response = requests.get(check_url, headers=header)
            if response.status_code == 200:
                data = response.json()
                if data["result"] == 1:
                    try:
                        getting_url = UPSTASH_DB_URL + '/get/' + key_alias
                        n_response = requests.get(getting_url, headers=header)
                        if n_response.status_code == 200:
                            url_data = n_response.json()
                            finl_link = url_data['result']
                            return render_template('redirect.html', finl_link=finl_link)
                        else:
                            return render_template('error.html', text='Sorry we were not able to retrieve the url...')
                    except Exception as e:
                        return render_template('error.html', text=f"Error occurred: {str(e)}")
                else:
                    return render_template('error.html', text='The url is wrong...')
            else:
                return render_template('error.html', text='Database services are unavailable right now...Please try again later')
        except Exception as e:
            return render_template('error.html', text=f"Error occurred: {str(e)}")

@app.route('/admin')
def admin_p():
    return render_template('admin.html')

@app.route('/admin-success', methods=['POST'])
def admin_page():
    user_pass = request.form.get('my-pass')
    if user_pass == ADMIN_PASS:
        size_url = UPSTASH_DB_URL + "/dbsize"
        header = {
            'Authorization': f"Bearer {UPSTASH_TOKEN}"
        }
        try:
            response = requests.get(size_url, headers=header)
            if response.status_code == 200:
                data = response.json()
                num_key = data["result"]
                return render_template('admin-success.html', total_links=num_key)
            else:
                error_msg = "Sorry, API request failed to fetch data... Please try again later"
                return render_template('error.html', text=error_msg)
        except Exception as e:
            error = f"Error occurred: {str(e)}"
            return render_template('error.html', text=error)
    else:
        return render_template('error.html', text='Your entered password is wrong....')

@app.route('/info')
def info():
    return render_template('info.html')

if __name__ == '__main__':
    app.run(debug=True)