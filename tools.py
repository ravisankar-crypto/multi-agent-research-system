

from langchain.tools import tool
import requests
import os
from tavily import TavilyClient
from rich import print
from bs4 import BeautifulSoup
from dotenv import load_dotenv
load_dotenv()
travily=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
@tool
def web_search(query:str)->str:
    """"search the web for the recent ande reliable information on a topic. Return topic,URLs and snippets. """
    result=travily.search(query=query,max_results=3)
    out=[]
    for r in result["results"]:
        out.append(f"Title:{r['title']}\nURLs:{r['url']}\nSnippet:{r['content'][:300]}\n")

    return "\n----\n".join(out)
@tool
def scrape_url(url:str)->str:
    """Scrape and return the clean text content from a given URL for deep reading and analysis."""
    try:
        response=requests.get(url,timeout=8,headers={"User-Agent":"Mozilla/5.0"})
        soup=BeautifulSoup(response.text,"html.parser")
        for tag in soup(["script","style","nav","footer"]):
            tag.decompose()

        return soup.get_text(separator=" ",strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape the URL: {str(e)}"
print(scrape_url.invoke("https://www.shiksha.com/engineering/articles/average-package-of-iit-2026-vs-2025-blogId-248956"))
    