from dotenv import load_dotenv
import os

# lightweight fallback parser for simple commands if GROQ/LLM is not available
load_dotenv()


def _local_parse(command: str):
    # Very small heuristic parser: handles 'create X', 'delete X', 'update X to Y', 'read'
    cmd = command.strip().lower()
    if cmd.startswith('create '):
        name = command[len('create '):].strip()
        return {'intent': 'create', 'name': name}
    if cmd.startswith('delete '):
        name = command[len('delete '):].strip()
        return {'intent': 'delete', 'name': name}
    if cmd.startswith('update '):
        # expect: update OLD to NEW
        rest = command[len('update '):]
        if ' to ' in rest:
            old, new = rest.split(' to ', 1)
            return {'intent': 'update', 'old_name': old.strip(), 'new_name': new.strip()}
    if cmd.startswith('read') or cmd == 'list':
        return {'intent': 'read'}
    return {'intent': 'unknown'}


def interpret_command(command: str):
    # Try to use GROQ/LLM if configured, otherwise fallback to local parse
    try:
        from langchain_groq import ChatGroq
        from langchain_core.prompts import ChatPromptTemplate
    except Exception:
        return _local_parse(command)

    groq_api_key = os.getenv('GROQ_API_KEY')
    if not groq_api_key:
        return _local_parse(command)

    try:
        groq = ChatGroq(
            temperature=0,
            model="llama-3.1-8b-instant",
            api_key=groq_api_key
        )
        prompt = ChatPromptTemplate.from_template("""
        You are a command parser for MongoDB CRUD operations.
        Extract intent and name.
        Example output format:
        {"intent": "create", "name": "Rushi"}

        Command: "{command}"
        """)
        chain = prompt | groq
        response = chain.invoke({"intent": "", "command": command})
        return eval(response.content)
    except Exception:
        return _local_parse(command)
