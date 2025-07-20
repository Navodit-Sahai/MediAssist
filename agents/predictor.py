from dotenv import load_dotenv
load_dotenv()

from langgraph.prebuilt import create_react_agent
from functions.predict import final_pre
from functions.Rag_context import rag
from functions.helper import helper
from functions.predictionSystem import tell
from functions.reranker import reranker

from langchain_tavily import TavilySearch
from langchain.tools import Tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_groq import ChatGroq
from langchain.output_parsers import PydanticOutputParser

from pydantic_models import medstate, response

# === LLM + Tools ===
model = ChatGroq(model="llama3-70b-8192")
parser = PydanticOutputParser(pydantic_object=response)
format_instructions = parser.get_format_instructions()

search = TavilySearch(max_results=2)
memory = InMemorySaver()

# === Define tools ===
tools = [
    Tool.from_function(
        func=rag,
        name="rag",
        description="Retrieves detailed clinical knowledge from trusted datasets"
    ),
    Tool.from_function(
        func=final_pre,
        name="final_pre",
        description="Predicts top diseases based on symptoms"
    ),
    Tool.from_function(
        func=reranker,
        name="reranker",
        description="Re-ranks diseases using reasoning and symptom analysis"
    ),
    Tool.from_function(
        func=search,
        name="search",
        description="Performs a web search for recent medical updates"
    )
]

# === Diagnosis Logic ===
def press_inp(state: medstate):
    user_input = state.symptoms

    agent = create_react_agent(
        model=model,
        tools=tools,
        checkpointer=memory,
        prompt=f"""
You are an expert AI doctor built to diagnose diseases using patient symptoms and trusted tools.

⚕️ TOOL STRATEGY:
1. ✅ First, call the `rag` tool to gather high-quality clinical knowledge about the symptoms.
   - You must call `rag` before any other tool.
   - This helps you understand rare symptoms, comorbidities, and disease overlaps.
2. Then call the `final_pre` tool to predict possible diseases based on symptoms.
3. Use the `reranker` tool to refine and identify the most probable disease.
4. Use the `search` tool only if you require the latest updates or recent findings (e.g., COVID variants).

💡 Never skip `rag`. It is the core of your decision-making.
Return your output ONLY in this JSON format:
{format_instructions}

⚠️ Do NOT add extra explanation or notes. Only return the pure JSON object.
"""
    )

    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": user_input}
            ]
        },
        config={"configurable": {"thread_id": "test-123"}}
    )

    raw_output = result["messages"][-1].content
    print("🔍 Raw LLM Output:\n", raw_output)

    ans = parser.parse(raw_output)
    state.summary = ans
    return state

print("✅ predictor_done")
