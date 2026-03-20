import workflows

## this code is not extensible 
# def run_workflow(task,data):

#     if task == "summarize":
#         return workflows.summarize.run(data['text'])
    
#     elif task=="qa":
#         return workflows.qa.run(data['context'],data['question'])



WORKFLOWS = {
    "summarize":workflows.summarize.run,
    "qa":workflows.qa.run
}


def run_workflow(task,data):

    return WORKFLOWS[task](**data)



def main():

    user_input = "some text"

    # detect_task = workflows.taskrouter.detect_task(user_input) ## we detecting based ont he keywords

    detect_task = workflows.taskrouter.detect_task(user_input)
    
    res = run_workflow(
        detect_task,
        {
            "text":user_input,
            "context":user_input
        }
    )
    return res

