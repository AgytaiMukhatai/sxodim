"""
Almaty Events Agent class.
"""

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langgraph.prebuilt import create_react_agent

from .config import DEFAULT_MODEL, DEFAULT_TEMPERATURE, SYSTEM_PROMPT
from .tools import all_tools


class AlmatyEventsAgent:
    """Agent for answering questions about Almaty events using LangChain + Jina."""

    def __init__(self, model: str = DEFAULT_MODEL, temperature: float = DEFAULT_TEMPERATURE):
        """Initialize the agent.

        Args:
            model: OpenAI model to use
            temperature: LLM temperature setting
        """
        self.llm = ChatOpenAI(model=model, temperature=temperature)
        self.agent = create_react_agent(
            self.llm,
            all_tools,
            prompt=SYSTEM_PROMPT
        )

    def chat(self, user_message: str) -> str:
        """Process a user message and return a response.

        Args:
            user_message: The user's question or request

        Returns:
            Agent's response as a string
        """
        result = self.agent.invoke({
            "messages": [HumanMessage(content=user_message)]
        })

        # Get the last AI message with content (not a tool call)
        for msg in reversed(result["messages"]):
            if msg.__class__.__name__ == "AIMessage":
                if msg.content and not (hasattr(msg, "tool_calls") and msg.tool_calls):
                    return msg.content

        return "No response generated."

    def chat_stream(self, user_message: str):
        """Stream the agent's response with tool call visibility.

        Args:
            user_message: The user's question or request

        Yields:
            Chunks of the agent's response
        """
        for chunk in self.agent.stream({
            "messages": [HumanMessage(content=user_message)]
        }):
            yield chunk

    def get_tool_calls(self, user_message: str) -> tuple[list[dict], str]:
        """Get tool calls and final response for a message.

        Args:
            user_message: The user's question or request

        Returns:
            Tuple of (list of tool calls, final response)
        """
        tool_calls = []
        final_response = ""

        for chunk in self.chat_stream(user_message):
            if "agent" in chunk:
                for msg in chunk["agent"]["messages"]:
                    if hasattr(msg, "tool_calls") and msg.tool_calls:
                        for tc in msg.tool_calls:
                            tool_calls.append({
                                "name": tc["name"],
                                "args": tc["args"]
                            })
                    elif (msg.__class__.__name__ == "AIMessage" and
                          msg.content and
                          not (hasattr(msg, "tool_calls") and msg.tool_calls)):
                        final_response = msg.content

        return tool_calls, final_response
