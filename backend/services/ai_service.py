import json
import re
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain_core.prompts import PromptTemplate
from typing import Dict
from config.settings import (
    INTENTS,
    OPENAI_API_KEY,
    OPENAI_INTENT_MAX_TOKENS,
    OPENAI_INTENT_TEMPERATURE, 
    OPENAI_MODEL, 
    OPENAI_TEMPERATURE, 
    OPENAI_MAX_TOKENS,
    LANGCHAIN_MEMORY_KEY,
    SYSTEM_PROMPT,
    classification_prompt
)

class AIService:
    """Service for handling AI interactions using LangChain."""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model=OPENAI_MODEL,
            temperature=OPENAI_TEMPERATURE,
            max_tokens=OPENAI_MAX_TOKENS,
            openai_api_key=OPENAI_API_KEY
        )
        self.intent_llm = ChatOpenAI(
            model=OPENAI_MODEL,
            temperature=OPENAI_INTENT_TEMPERATURE,  # deterministic
            max_tokens=OPENAI_INTENT_MAX_TOKENS,
            openai_api_key=OPENAI_API_KEY
        )
        self.conversation_memories: Dict[str, ConversationBufferMemory] = {}

    def classify_intent_with_llm(self, message: str, conversation_history: list) -> dict:
        """Classify intent using LLM and return structured result."""
        history_text = "\n".join(conversation_history[-5:])

        prompt = classification_prompt.format(
            message=message,
            history=history_text,
            intents=", ".join(INTENTS)
        )

        response = self.intent_llm.invoke(prompt)
        raw = response.content if hasattr(response, "content") else str(response)
        output_text = raw.strip()
        # Remove Markdown code fences
        output_text = re.sub(r"^```[a-zA-Z0-9]*\n?", "", output_text)  # remove opening ```
        output_text = re.sub(r"\n?```$", "", output_text)              # remove closing ```

        try:
            result = json.loads(output_text)

            intent = result.get("intent", "").strip().lower()
            if intent in INTENTS:
                result["intent"] = intent
                return result
        except Exception:
            pass
        return {"intent": "none", "confidence": 0.0}
    
    def get_or_create_memory(self, session_id: str) -> ConversationBufferMemory:
        """Get or create conversation memory for a session."""
        if session_id not in self.conversation_memories:
            self.conversation_memories[session_id] = ConversationBufferMemory(
                return_messages=True,
                memory_key=LANGCHAIN_MEMORY_KEY
            )
        return self.conversation_memories[session_id]
    
    def create_conversation_chain(self, session_id: str) -> ConversationChain:
        """Create a conversation chain with memory for a session."""
        memory = self.get_or_create_memory(session_id)
        
        # Create a custom prompt template
        prompt_template = PromptTemplate(
            input_variables=["history", "input"],
            template=f"{SYSTEM_PROMPT}\n\nCurrent conversation:\n{{history}}\nHuman: {{input}}\nStan:"
        )
        
        conversation = ConversationChain(
            llm=self.llm,
            memory=memory,
            prompt=prompt_template,
            verbose=False
        )
        
        return conversation
    
    def get_conversation_history(self, session_id: str) -> list:
        """Get conversation history for a session."""
        memory = self.conversation_memories.get(session_id)
        if not memory or not hasattr(memory, 'chat_memory'):
            return []
        
        conversation_history = []
        for msg in memory.chat_memory.messages:
            if hasattr(msg, 'content'):
                conversation_history.append(msg.content)
        
        return conversation_history
    
    def clear_session(self, session_id: str) -> bool:
        """Clear conversation memory for a session."""
        if session_id in self.conversation_memories:
            del self.conversation_memories[session_id]
            return True
        return False
    
    def get_all_sessions(self) -> list:
        """Get list of all active session IDs."""
        return list(self.conversation_memories.keys())

# Global AI service instance
ai_service = AIService() 