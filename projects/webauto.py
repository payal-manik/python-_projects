import webbrowser as wb

def webauto():
    chrome_path = 'C:/Program Files/Google/Chrome/Application/chrome.exe %s'
    URls = (
        "stackoverflow.com",
        "https://github.com/payal-manik",
        "gmail.com",
        "google.com",
        "youtube.com"
    )
    for url in URls:
        print("opening :"+url)
        wb.get(chrome_path).open(url)
        
webauto()