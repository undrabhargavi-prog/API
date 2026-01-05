import requests
import json
from tabulate import tabulate

#step1:defining API interface
def define_api_interface():
    print("\n-- Defining API Interface --")
    api_url="https://api.openweathermap.org/data/2.5/weather"
    print(f"API Endpoint: (api_url)")
    print(f"Supported Methods:(supported_methods)")

#step2:
def remote_api_example():
    print("\n-- Remote API Example")
    url_age="http://api.agify.io?name=michael"
    try:
        response=requests.get(url_age)
        response.raise_for_status()
        data=response.json()
        print("Agify API Response(predict Age):")
        print(tabulate(data.item(),headers=["Field","Value"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching Coingecko API:",e)
        
    url_crypto="https://api.coingecko.com/api/v3/simple/price?vs_currencies=usd&ids=bitcoin&x_cg_demo_api_key=CG-868VaSwW6TCZzBPu9oMvtbyY"
    try:
        response=requests.get(url_crypto)
        response.raise_for_status()
        crypto_data=response.json()
        print("\nCoingecko API Response (Bitcoin Price USD):")
        print(tabulate(crypto_data['bitcoin'].item(),headers=["Current","Value"]))
    except requests.exceptions.RequestException as e:
        print(f"Error fetching Coingecko API: ",{e})
    url_covid="https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_covid)
        response.raise_for_status()
        covid_data = response.json()
        print("\nCOVID-19 Global Cases:{covid_data['cases']:,},Deaths:{covid_data['deaths']:,}")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching COVID-19 API: ",e)
        

        