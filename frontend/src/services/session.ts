/**
 * Session management service
 */
export class SessionService {
  private static readonly SESSION_ID_KEY = 'chat_session_id';

  /**
   * Generate a new session ID
   */
  static generateSessionId(): string {
    return `session_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
  }

  /**
   * Get current session ID from localStorage or generate new one
   */
  static getSessionId(): string {
    const stored = localStorage.getItem(this.SESSION_ID_KEY);
    if (stored) {
      return stored;
    }
    
    const newSessionId = this.generateSessionId();
    this.setSessionId(newSessionId);
    return newSessionId;
  }

  /**
   * Set session ID in localStorage
   */
  static setSessionId(sessionId: string): void {
    localStorage.setItem(this.SESSION_ID_KEY, sessionId);
  }

  /**
   * Clear session ID from localStorage
   */
  static clearSessionId(): void {
    localStorage.removeItem(this.SESSION_ID_KEY);
  }

  /**
   * Reset session (clear and generate new)
   */
  static resetSession(): string {
    this.clearSessionId();
    return this.getSessionId();
  }
} 