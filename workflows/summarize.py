
from services.llm import call_llm


def clean_text(text):

    return text


def run(text):

    cleaned_text = clean_text(text)
    
    # prompt = f"Summarize the topic {text}"
    prompt = f"Summarize the topic {cleaned_text}"
    
    summary_res = call_llm(prompt)

    bullet_points= f"Convert this into billent points : \n {summary_res}"

    bullet_point_res = call_llm(summary_res)

    # print(res)
    return {
        "summary":summary_res,
        "bullets":bullet_point_res
    }