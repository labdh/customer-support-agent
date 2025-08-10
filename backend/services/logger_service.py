from datetime import datetime
from config.settings import CHAT_LOG_FILE

class LoggerService:
    """Service for handling chat logging."""
    
    def __init__(self, log_file: str = CHAT_LOG_FILE):
        self.log_file = log_file
    
    def log_chat(self, session_id: str, user_message: str, bot_reply: str, action_result: dict = None) -> None:
        """Log a chat interaction."""
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(f"{datetime.now()} - Session: {session_id}\n")
                f.write(f"User: {user_message}\n")
                f.write(f"Stan: {bot_reply}\n")
                if action_result:
                    f.write(f"Action: {action_result}\n")
                f.write("\n")
        except Exception as e:
            print(f"Error logging chat: {e}")
    
    def log_error(self, session_id: str, error_message: str) -> None:
        """Log an error."""
        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(f"{datetime.now()} - Session: {session_id}\n")
                f.write(f"Error: {error_message}\n\n")
        except Exception as e:
            print(f"Error logging error: {e}")

# Global logger service instance
logger_service = LoggerService() 