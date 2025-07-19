from langgraph.prebuilt import create_react_agent
from functions.predict import final_pre
from functions.Rag_context import rag
from functions.helper import helper 
from functions.predictionSystem import tell
from langchain_tavily import TavilySearch
from langchain.tools import Tool
from langgraph.checkpoint.memory import InMemorySaver
from pydantic import BaseModel,Field
from langchain.output_parsers import PydanticOutputParser
from functions.reranker import reranker
from pydantic_models import medstate
from pydantic_models import response


parser= PydanticOutputParser(pydantic_object=response)
format_instructions = parser.get_format_instructions()


from dotenv import load_dotenv
load_dotenv()
search = TavilySearch(max_results=2)
memory=InMemorySaver()

from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
model = ChatGroq(model="llama3-70b-8192")


def press_inp(state:medstate):
    user_input = state.symptoms
    agent = create_react_agent(
        model=model,
        tools=[final_pre, rag, reranker, search],
        checkpointer=memory,
        prompt=f"""
    You are an expert AI doctor designed to diagnose diseases based on patient-reported symptoms.
    Use the tools provided to gather information, reason through the options, and generate accurate diagnoses.

    ⚠️ DO NOT make predictions on your own. Only use the tools.

    ## Step-by-step instructions:
    
    1. **First**, call the `final_pre` tool to get a list of top probable diseases based on the symptoms.
    - This tool returns possible diseases with brief symptom descriptions.
    - Always call `final_pre` first.
    - If you skip `final_pre`, your reasoning will be considered invalid.
    - If you try to diagnose without using it, your output will be rejected.
    - Your first action must always be a call to the `final_pre` tool. No exceptions.


    2. **Next**, pass the output of `final_pre` to the `reranker` tool to re-analyze and re-rank the diseases using LLM reasoning.
    - This is a mandatory step. Do not skip it.
    - `reranker` should be used to decide the most probable disease.

    3. **Next ** call the `rag` tool if:
    - Multiple diseases have similar likelihoods and need deeper clinical differentiation.
    - You need more verified info to finalize a difficult case.

    4. **Optionally ** Use the `search` tool  if:
    - Recent updates are needed (e.g., COVID variants, emerging symptoms).
    - You need external validation from up-to-date web sources.

    ✅ After using the tools, return the **most accurate diagnosis** along with:
    - The predicted disease name
    - A short description including hint symptoms
    - Generic medicine suggestions (chemical names only, no brand names)

    You MUST respond in the following JSON schema only:

    {format_instructions}

    ⚠️ Do not include explanations, notes, or additional text.
    Return only the **pure JSON output**, nothing else.
    """
    )


    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": user_input}
            ]
        },
        config={
            "configurable": {
                "thread_id": "test-123"
            }
        }
    )
    ans=parser.parse(result["messages"][-1].content)
    state.summary= ans.__dict__
    return state
print("predictor_done")