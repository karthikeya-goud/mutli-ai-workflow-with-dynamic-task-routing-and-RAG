
from services.llm import call_llm

def run(context, question):
    context_prompt = f'Find the context for this {question}'
    context_res = call_llm(context_prompt)
    
    # prompt = f"Answer the quetsion based on the context.\n Context: {context} \n Question:{question}"
    # answer_res = call_llm(prompt)
    prompt = f"Answer the quetsion based on the context.\n Context: {context_res} \n Question:{question}"
    answer_res = call_llm(prompt)

    check = call_llm(f"Is the answer correct for this question {question}\n answer : {answer_res}")
    # print(res)
    # return {
    #     "answer":answer_res,
    # }
    return {
        "answer":answer_res,
        "confidence":check
    }