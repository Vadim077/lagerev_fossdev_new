import requests

def main():
    print("Running app")
    response = requests.get("https://api.github.com")
    print(f"GitHub API status: {response.status_code}")

if __name__ == "__main__":
    main()