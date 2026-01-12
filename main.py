import requests
from bs4 import BeautifulSoup

def main():
    api_url = "https://inspirobot.me/api/?generate=true"
    for i in range(1, 6):
        api_response = requests.get(api_url)

        image_url = api_response.text.strip()
        
        print(image_url)
        
        image_response = requests.get(image_url)
        
        filename = f"{i}image.jpg"
        
        if image_response.status_code == 200:
            with open(filename, "wb") as f:
                f.write(image_response.content)
            print('Image successfully saved')
        else: 
            print("The status code isn't 200")

main()