from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()

def search(query: str) -> str:
    """
    Tool to search the web for information
    Args:
        query: The query to search for
    Returns:
        The search results
    """
    print(f"Search the web for information: {query}")
    return tavily.search(query)

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

tools = [search]

agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": HumanMessage(content="What is the weather in Tokyo?")})
    print(result)


if __name__ == "__main__":
    main()
