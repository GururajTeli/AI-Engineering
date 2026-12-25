from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from tools import execute_query, get_schema

load_dotenv()

model = ChatOpenAI(model = "gpt-6-luna")

schema = get_schema()

while True:
    user_input = input("ask your question : ")

    if user_input == "exit":
        break

    prompt = f''' 
              Give me postgres compatible sql query. Give me sql only
              question is : {user_input}
              schema : {schema}
    '''

    response = model.invoke(input = prompt)
    print(response.text)
    final_output = execute_query(response.text)
    print(final_output)

