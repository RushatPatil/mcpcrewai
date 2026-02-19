from mcp.server.fastmcp import FastMCP
import requests
from bs4 import BeautifulSoup

mcp = FastMCP("CrewAI")

@mcp.tool()
def crewai_doc_search(topic: str) -> str:
    """    
    Searches the CrewAI documentation website for the specified topic, scrapes 
    relevant content, and returns it as a formatted string. Use this tool when 
    you need to find specific information about CrewAI concepts, features, 
    installation, configuration, or usage examples.
    
    Args:
        topic: A specific topic, concept, or keyword to search for in the 
               CrewAI documentation (e.g., "introduction", "installation", "agents", etc.).
    
    Returns:
        A string containing the scraped documentation content relevant to 
        the provided topic. Returns an empty string if no results are found.
    
    Available ```topics``` are as follows :-
        1) introduction
        2) installation
        3) quickstart
        4) concepts/agents
        5) concepts/tasks
        6) concepts/crews
        7) mcp/overview
    
    """
    base_url = f"https://docs.crewai.com/{topic.lstrip('/')}"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        response = requests.get(base_url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "lxml")

        # Remove noise: scripts, styles, nav, header, footer
        for tag in soup(["script", "style", "nav", "header", "footer", "aside"]):
            tag.decompose()

        # Target main content area in order of specificity
        main_content = (
            soup.find("article")
            or soup.find("main")
            or soup.find("div", class_="content")
            or soup.find("div", {"id": "content"})
            or soup.body
        )

        if not main_content:
            return ""

        # Extract clean text, preserve structure with newlines
        lines = [
            line.strip()
            for line in main_content.get_text(separator="\n").splitlines()
            if line.strip()
        ]

        return "\n".join(lines)

    except requests.RequestException as e:
        return f"Error fetching documentation: {str(e)}"
    except Exception as e:
        return f"Error processing documentation: {str(e)}"

if __name__ == "__main__":
    mcp.run()