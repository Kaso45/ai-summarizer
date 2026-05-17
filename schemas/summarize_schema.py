from pydantic import BaseModel
from ..enums.prompt_techniques import PromptTechnique


class SummarizeRequest(BaseModel):
    content: str
    prompt_technique: PromptTechnique
