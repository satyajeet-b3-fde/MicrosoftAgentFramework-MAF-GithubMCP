import asyncio
import os

from agent_framework import Agent, MCPStreamableHTTPTool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv

load_dotenv()


async def main():
    github = MCPStreamableHTTPTool(
        name="github",
        url="https://api.githubcopilot.com/mcp/",
        static_headers={
            "Authorization": f"Bearer {os.environ['GITHUB_PAT']}",
            "X-MCP-Readonly": "true",  # the agent can read but not change anything
        },
        load_prompts=False,
    )
    async with github:
        agent = Agent(
            client=FoundryChatClient(credential=AzureCliCredential()),
            instructions="Answer questions about GitHub using the GitHub tools.",
            tools=[github],
        )
        repo = os.environ["GITHUB_REPO"]
        print(await agent.run(f"Summarise the open issues in {repo}"))


asyncio.run(main())
