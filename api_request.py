import requests
import json

def edit_response(response: dict):
    common_path = response.get("data", {}).get("attributes", {}) #Common path for all the principal attributes
    puntuation = common_path.get("last_analysis_stats", {}) #Path for all the puntuation
    malicious = puntuation.get("malicious", {})
    suspicious = puntuation.get("suspicious", {})
    undetected = puntuation.get("undetected", {})
    harmless = puntuation.get("harmless", {})
    name = common_path.get("meaningful_name", {}) #File name 
    names = common_path.get("names", {}) #All the posibles names (optional)
    description = common_path.get("crowdsourced_ai_results", {})[0].get("analysis", {}) #AI Description of the file
    
    new_response = f"* File Name: {name}\n* Simple Description: {description}\n* Puntuation:\n -Malicious: {malicious}\n -Suspicious: {suspicious}\n -Undetected: {undetected}\n -Harmless: {harmless}\n"
    return new_response

def get_api_request(hash_id, api_key):

    url = f"https://www.virustotal.com/api/v3/files/{hash_id}"
    headers = {
        "accept": "application/json",
        "x-apikey": f"{api_key}"
    }
    
    response = requests.get(url, headers=headers)
    dict_response = json.loads(response.text)
    new_response = edit_response(dict_response)

    return new_response