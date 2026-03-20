
##keyword based detection
# def detect_task(user_input):

#     prompt = user_input.lower()

#     if "summarize" in prompt:
#         return "summarize"
    
#     elif "question" in prompt or "?" in prompt:
#         return "qa"
    
#     else:
#         return "summerize"


from services.llm import call_llm

def detect_task(user_input):

    prompt=f"""
Classify the task:
Input:
{user_input}

Options:
- summarize
- qa

by default it is summerize

Answer only one word
"""
    return call_llm(prompt)