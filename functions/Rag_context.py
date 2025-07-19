from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.tools import tool

loader = PyPDFLoader(r"C:\Users\sahai\OneDrive\Desktop\GenAI proj\MediAssisst-DL\Data\PDFBIO.EL28.pdf")
pages = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=70)
texts = splitter.split_documents(pages)

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(texts, embedding_model)


@tool
def rag(question: str, threshold: float = 0.6) -> str:
    """
    Retrieve relevant medical context or information based on the user's question.

    Parameters:
    - question (str): The natural language query or symptoms from the user.
    - threshold (float, optional): Similarity threshold for selecting relevant documents.

    Returns:
    - str: A string containing the most relevant retrieved information or a fallback message.
    """
    try:
        threshold = float(threshold)
    except Exception:
        threshold = 0.6

    results = vectorstore.similarity_search_with_score(question, k=1)

    if not results:
        return "No context found."

    doc, score = results[0]

    if score < threshold:
        return "Sorry, your question is out of context for this medical assistant."

    return doc.page_content
