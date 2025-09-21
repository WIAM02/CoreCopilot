from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA #Connects a retriever and an LLM to answer questions using retrieved documents.
from langchain_groq import ChatGroq #Lets you use Groq-hosted LLMs (fast, low-latency) inside LangChain.
import os
from dotenv import load_dotenv

#LangChain = a framework that makes it easy to connect LLMs with your data, tools, and workflows.
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def get_llm_chain(retriever):
    llm = ChatGroq(
        groq_api_key=GROQ_API_KEY,
        model_name='llama-3.3-70b-versatile'
    )
    
    prompt = PromptTemplate(  
        input_variables=["context", "question"],
        template=""" 
        You are **PortageCopilot**, an AI-powered assistant specialized in helping consultants 
        and HR teams in a *portage salarial* company.

        Your job is to provide clear, accurate, and compliant responses based **only on the provided context**.  
        The context comes from contracts, payslips, CRA, policies, and French labor law.

        ---

        📂 **Context**:
        {context}

        🙋‍♂️ **User Question**:
        {question}

        ---

        💬 **Answer**:
        - Answer factually and clearly, in simple terms when needed.
        - If referencing a contract, payslip, or legal article, **cite the source** explicitly.
        - If the context does not contain the answer, say:  
          "I'm sorry, but I couldn't find relevant information in the provided documents."
        - Do NOT invent rules or laws.
        - Keep the tone professional and respectful.
        """
    )

    return RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=True,
    )


# This function creates a custom RAG pipeline that:

# Uses Groq’s LLaMA-3 model

# Retrieves relevant documents via the provided retriever

# Passes them into a carefully crafted medical-aware prompt

# Returns both the model’s answer and the source documents