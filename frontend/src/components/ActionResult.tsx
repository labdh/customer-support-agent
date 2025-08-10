import React from 'react';
import { ActionResult as ActionResultType } from '../types/chat';

interface ActionResultProps {
  actionResult: ActionResultType;
}

export const ActionResult: React.FC<ActionResultProps> = ({ actionResult }) => {
  if (!actionResult) return null;
  
  const isSuccess = actionResult.success;
  const icon = isSuccess ? '✅' : '❌';
  const className = isSuccess ? 'action-success' : 'action-error';
  
  return (
    <div className={`action-result ${className}`}>
      <div className="action-header">
        <span className="action-icon">{icon}</span>
        <span className="action-type">
          {actionResult.action_type.replace('_', ' ').toUpperCase()}
        </span>
      </div>
      <div className="action-message">{actionResult.message}</div>
      {actionResult.order_id && (
        <div className="action-details">
          Order ID: {actionResult.order_id}
          {actionResult.amount && ` | Amount: $${actionResult.amount}`}
        </div>
      )}
    </div>
  );
}; 