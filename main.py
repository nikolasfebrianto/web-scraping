import requests
from config import HEADERS, BASE_URL

def fetching_content(url):
    '''Get html content from url'''
    session = requests.Session()
    response = session.get(url, headers=HEADERS)
    try:
        response.raise_for_status()
        return response.content
    except requests.exceptions.HTTPError as e:
        print(f'HTTP error from server: {e}')
    except requests.exceptions.ConnectionError:
        print('Failed to connect! check your internet connection.')
    except requests.exceptions.Timeout:
        print('Timeout! server is busy.')
    except requests.exceptions.RequestException as e:
        print(f'An unexpected error occurred {url}: {e}')

def main():
    print(fetching_content('https://books.toscrape.com/catalogue/page-1.html'))

if __name__ == '__main__':
    main()