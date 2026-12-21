import os
from dotenv import load_dotenv

load_dotenv()

from typesafe_sdk import Noul, TypeSafeClient

client = TypeSafeClient()

state = "My name is shiva shankar, eager on learning new things"
# state = "His name is shiva shankar, eager on learning new things"

questions = {
    "self_intro": Noul(instructions="Is this about self introduction?")
}

result = client.system_one(state, questions)

print(result.answers['self_intro'].noul)