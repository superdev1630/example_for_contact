import requests
from openai import OpenAI
import json
import sqlalchemy
from fixed_data import *
import time
import sqlalchemy
import schema

class ApiError(Exception):
    pass

level_map = []


client = OpenAI(api_key="")



def fetch_data(search_query , page = 1):
    url = fetch_data_url
    is_next_exist = False
    querystring = {
        'q':search_query,
        'sort':"best match",
        "per_page":100,
        "page":page
        }
    headers = {
        "Authorization":fetch_key,
        'X-GitHub-Api-Version': '2022-11-28'
    }
    fetched_data = []
    try:
        while url:
            if is_next_exist:
                response = requests.get(url, headers=headers)
            else:
                response = requests.get(url, headers=headers, params=querystring)
            is_next_exist = False
            
            if response.status_code == 403:
                print("forbidden")
                time.sleep(60)
                response = requests.get(url, headers=headers)
                
                # return fetched_data
            if response.status_code == 200:
                if response.links['next']['url']:
                    url = response.links['next']['url']
                    is_next_exist = True
                res_data = response.json()
                print(f"----{len(res_data["items"])}-----")
                fetched_data  = fetched_data + res_data["items"]
            else:
                print(response)
        return fetched_data
        
            
    except Exception as e:
            print(e)
            return fetched_data

def compare_with_db_store_data():
    
    return


def level_reg_compare(level):

    querystring = {"email": level}
    headers = { 
        "x-rapidapi-key": compare_key,
        "x-rapidapi-host": "validect-email-verification-v1.p.rapidapi.com"
    }
    try:
        response = requests.get(level_compare_url, headers=headers, params=querystring)
        if response.status_code == 429:
            print(response.status_code, response.text, flush=True)
            raise ApiError("No results for API")
        if response.status_code == 200:
            return response.json()
            # return response.json().get('request_id', {})
        else:
            print(f"Get request id API request failed: {response.status_code} {response.text}", flush=True)
            return {}
    except Exception as e:
        print(f"Error fetching request id: {e} - retrying...", flush=True)
        time.sleep(1)
        if depth <= 5:
            return verify_email(rapidapi_key, email, depth+1)
        else:
            return {}


def level_change(compared_level_id):
    compared_level_id = compared_level_id + 1
    return compared_level_id, level_map[compared_level_id]


def level_swap():

    return
def level_match():
    
    """
    Select the correct company from search results and extract key fields.
    """

    system_prompt = """
    You are a company-matching engine.
    Your job:
    1. Determine which search result best matches the user's intended company.
    2. Use name similarity, industry relevance, location, and snippet content.
    3. If none of the results appear to reference the user's intended company,
       return:
       {
         "matched_company": null,
         "reason": "No strong match found."
       }
    4. Extract the following fields ONLY from the provided search results:
       - title
       - link
       - industry (if it is not in the search results, return "-")
       - company_size (only number range for example "10-20", no units, if it is not in the search results, return "-")
       - headquarters (if it is not in the search results, return "-")
    5. If a field is missing in the snippet, return "unknown".
    6. Output only valid JSON.
    """

    user_prompt = f"""
    User searched for: "{"user_query"}"

    Here are the search results (JSON):
    {json.dumps("search_results")}
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
         
        data = json.loads(response.choices[0].message.content)
        return data
    except Exception as e:
        print(f"Error in match_company: {e}")


data = fetch_data("location:virginia",1)













print(len(data))