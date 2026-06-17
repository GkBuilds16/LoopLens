from newspaper import Article


def scrape_text(url):

    article = Article(url)

    article.download()

    article.parse()

    return article.text


# TESTING
if __name__ == "__main__":

    url = "https://www.geeksforgeeks.org/google-interview-experience-for-software-engineer/"

    text = scrape_text(url)

    print(text[:5000])