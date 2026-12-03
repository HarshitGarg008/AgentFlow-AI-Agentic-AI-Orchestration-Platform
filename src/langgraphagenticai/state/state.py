from pydantic import BaseModel , Field
from typing_extensions import TypedDict , List
from langgraph.graph.message import add_messages
from typing import Annotated

## With Annotated[Type, reducer]: LangGraph passes 
## (existing_value, new_value) into the reducer function and stores the result.
class State(TypedDict):
    """
    Represent the structure of the state used in graph

    """
    
    messages: Annotated[List , add_messages]