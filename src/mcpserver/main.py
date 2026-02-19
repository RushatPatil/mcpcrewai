from mcpserver.deployment import crewai_mcp

def main_call():
    crewai_mcp.run(transport="stdio")

if __name__ == "__main__":
    main_call()