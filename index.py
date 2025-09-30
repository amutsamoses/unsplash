import requests

from requests.exceptions import RequestException

def lambda_handler(event, contxt):
    
    try:
        # GET request to url
        response = requests.get("https://api.unsplash.com/photos/random?count=1")
        
        # check if the request was successful
        if response.status_code == 200:
            # get JSON data from response
            data = response.json()
            return data
        
        else:
            # handle request error
            return {
                "statusCode": response.status_code,
                "body": response.text
            }
            
    except RequestException as e:
        # handle the case where the server is down or unreachable
        return {
            "statusCode": 503,
            "body": "Service Unavailable"
        }