import React from 'react';

interface PredefinedQuestionsProps {
  questions: string[];
  onQuestionClick: (question: string) => void;
}

export const PredefinedQuestions: React.FC<PredefinedQuestionsProps> = ({ 
  questions, 
  onQuestionClick 
}) => {
  return (
    <div className="question-section">
      <div className="question-title">Or choose a common question:</div>
      <div className="question-buttons">
        {questions.map((question, index) => (
          <button 
            key={index} 
            onClick={() => onQuestionClick(question)} 
            className="question-button"
          >
            {question}
          </button>
        ))}
      </div>
    </div>
  );
}; 