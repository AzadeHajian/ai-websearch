"""Simple SerpAPI MCP Server for web search"""
import os
import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()

mcp = FastMCP("search")


@mcp.tool()
async def web_search(query: str) -> dict:
    """
    Search the web for current information.
    
    Args:
        query: Search query string
        
    Returns:
        Search results with titles, links, and snippets
    """
    api_key = os.getenv("SERP_SEARCH_API")
    base_url = os.getenv("SERP_SEARCH_URL")
    
    if not api_key or not base_url:
        return {"error": "Search API not configured"}
    
    try:
        # Add parameters for recent results
        params = {
            "q": query,
            "api_key": api_key,
            "num": 10,  # Get more results
            "tbs": "qdr:y",  # Results from past year (use qdr:m for month, qdr:w for week)
        }
        
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # Extract results with dates when available
            results = []
            for item in data.get("organic_results", []):
                result = {
                    "title": item.get("title", ""),
                    "link": item.get("link", ""),
                    "snippet": item.get("snippet", "")
                }
                # Include date if available
                if "date" in item:
                    result["date"] = item["date"]
                results.append(result)
            
            return {"results": results, "count": len(results), "query": query}
    except Exception as e:
        return {"error": f"Search failed: {str(e)}"}


if __name__ == "__main__":
    mcp.run(transport="sse", port=8001)