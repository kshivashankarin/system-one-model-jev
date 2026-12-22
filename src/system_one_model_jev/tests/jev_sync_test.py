import os
from dotenv import load_dotenv

load_dotenv()

from typesafe_sdk import Noul, TypeSafeClient, Choice

client = TypeSafeClient()

state = "My name is shiva shankar, eager on learning new things"
# state = "His name is shiva shankar, eager on learning new things"

questions = {
    "self_intro": Noul(instructions="Is this about self introduction?"),
    "mood": Choice(
        instructions= "What is the mood?", 
        criteria={"calm": None, "angry": None}
    )
}

result = client.system_one(state, questions)

print(result.answers['self_intro'].noul)
print(result.answers['mood'].choice)