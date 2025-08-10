export interface Message {
  sender: 'user' | 'agent';
  text: string;
  actionResult?: any;
}

export interface ChatResponse {
  reply: string;
  session_id: string;
  action_triggered?: any;
}

export interface ChatRequest {
  message: string;
  session_id?: string;
}

export interface ActionResult {
  success: boolean;
  message: string;
  order_id: string;
  action_type: string;
  amount?: number;
  order_details?: any;
} 