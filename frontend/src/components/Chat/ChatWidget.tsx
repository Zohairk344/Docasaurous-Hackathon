import React, { useState } from 'react';
import clsx from 'clsx';
import styles from './ChatWidget.module.css';

interface ChatWidgetProps {
  initialMessage?: string;
}

function ChatWidget({ initialMessage = "" }: ChatWidgetProps): JSX.Element {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<{ text: string; sender: 'user' | 'ai' }[]>([]);
  const [input, setInput] = useState(initialMessage);

  const toggleChat = () => {
    setIsOpen(!isOpen);
  };

  const handleInputChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    setInput(event.target.value);
  };

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    if (!input.trim()) return;

    const userMessage = { text: input, sender: 'user' };
    setMessages((prevMessages) => [...prevMessages, userMessage]);
    setInput('');

    try {
      const aiResponse = await sendQueryToBackend(userMessage.text);
      setMessages((prevMessages) => [...prevMessages, aiResponse]);
    } catch (error) {
      console.error("Error getting AI response:", error);
      setMessages((prevMessages) => [...prevMessages, { text: "Sorry, I couldn't get a response.", sender: 'ai' }]);
    }
  };

  const sendQueryToBackend = async (query: string): Promise<{ text: string; sender: 'user' | 'ai' }> => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/rag/ask', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          // 'Authorization': `Bearer YOUR_AUTH_TOKEN`, // TODO: Add actual auth token
        },
        body: JSON.stringify({ query: query }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(`HTTP error! status: ${response.status}, message: ${errorData.message || 'Unknown error'}`);
      }

      const result = await response.json();
      return { text: result.data.answer, sender: 'ai' };
    } catch (error) {
      console.error("Error sending query to backend:", error);
      throw error; // Re-throw to be caught by handleSubmit
    }
  };

  return (
    <>
      <button className={clsx(styles.chatToggleButton)} onClick={toggleChat}>
        {isOpen ? 'Close Chat' : 'Open AI Chat'}
      </button>

      {isOpen && (
        <div className={clsx(styles.chatContainer)}>
          <div className={clsx(styles.chatHeader)}>
            <h3>AI Assistant</h3>
            <button onClick={toggleChat}>X</button>
          </div>
          <div className={clsx(styles.chatMessages)}>
            {messages.map((msg, index) => (
              <div key={index} className={clsx(styles.message, styles[msg.sender])}>
                {msg.text}
              </div>
            ))}
          </div>
          <form className={clsx(styles.chatInputForm)} onSubmit={handleSubmit}>
            <input
              type="text"
              value={input}
              onChange={handleInputChange}
              placeholder="Ask me anything..."
            />
            <button type="submit">Send</button>
          </form>
        </div>
      )}
    </>
  );
}

export default ChatWidget;