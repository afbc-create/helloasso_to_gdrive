#!/usr/bin/python3

import sys
import helloasso_python
import requests
import json

# Configuration
url_hello = "https://api.helloasso.com/v5"
client_id = '4ab27f2fe8aa4fbf9e20bd1d540c9d16'
client_secret = 'ld/8dhEzuKfpPw0Q1LQrnW8EzUin/D6t'
token_url = 'https://api.helloasso.com/oauth2/token'

organizationSlug="association-fournoise-basket-club"

def get_access_token():
    # Étape 1 : Obtenir le token
    auth_url = "https://api.helloasso.com/oauth2/token"
    auth_data = {
        "grant_type": "client_credentials",
        "client_id": client_id,
        "client_secret": client_secret
    }

    auth_response = requests.post(auth_url, data=auth_data)
    token = auth_response.json()["access_token"]
    return token

def get_organization():
    #print(f"DEBUG - url : {url_hello}")
    url = f"{url_hello}/organizations/{organizationSlug}"
    response = requests.get(url, headers=headers)
    data = response.json()
    #print(f"response : {data}")

def get_forms():

    all_forms=[]
    #print(f"DEBUG - url : {url_hello}")
    print(f"DEBUG - headers : {headers}")
    #url = f"{url_hello}/organizations/{organizationSlug}/forms/bulletin-adhesion-2025-26/items"
    url = f"{url_hello}/organizations/{organizationSlug}/forms/Membership/bulletin-adhesion-2025-26/public"
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        content = response.json()
        print(f"DEBUG : content - {content}")
        # for form in content['data']:
        #     all_forms.append({"title" : form['title'], "state": form['state'], "formSlug" : form['formSlug']})
        # #print(f"response data : {data}")
        # #print(json.dumps(data, indent=4))
        # print(all_forms)
    else:
        print(f"response : status-code : {response.status_code} - error : {response.text}")
    

def main():
    global url, headers
        # Usage
    token = get_access_token()
    
    headers = {
    "Accept": "application/json",
    "Authorization": f"Bearer {token}"
    }

    get_forms()

main()