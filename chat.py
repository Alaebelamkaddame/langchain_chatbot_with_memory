from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.6
)

prompt = ChatPromptTemplate.from_messages([
        ('system', 'You are a helpful assisstant. Remeber what we talk about'),
        MessagesPlaceholder(variable_name='history'),
        ('human', '{input}')
])

parser = StrOutputParser()

chain = prompt | llm | parser

store = {}

def get_session_history(session_id: str)->str:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

chatbot = RunnableWithMessageHistory(
    chain, 
    get_session_history, 
    input_messages_key="input",
    history_messages_key="history"
)

while True:
    user_input = input("Enter your message : ")
    if user_input == "Exit":
        print("Good bye")
        break

    response = chatbot.invoke(
        {'input': user_input},
        config={
            "configurable": {
                'session_id': 'alae_1'
            }
        }
    )

    print(response)


