from src.retriever import search_leave
from src.llm import llm
from src.prompts import leave_prompt



def retrieve_node(state):

    docs=search_leave(
        state["question"]
    )


    context="\n".join(
        d.page_content for d in docs
    )


    state["context"]=context

    return state




def answer_node(state):


    prompt=LEAVE_PROMPT.format(
        context=state["context"],
        question=state["question"]
    )


    response=llm.invoke(prompt)


    state["answer"]=response.content


    return state