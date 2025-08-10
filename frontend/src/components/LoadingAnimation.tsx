import React from 'react';

interface LoadingAnimationProps {
  className?: string;
}

export const LoadingAnimation: React.FC<LoadingAnimationProps> = ({ className = '' }) => {
  return (
    <div className={`loading-container ${className}`}>
      <div className="bouncing-ball"></div>
      <div className="bouncing-ball"></div>
      <div className="bouncing-ball"></div>
    </div>
  );
}; 