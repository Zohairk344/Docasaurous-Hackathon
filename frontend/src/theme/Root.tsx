import React, { useEffect, useState } from 'react';
import { useLocation } from '@docusaurus/router';
import ChatWidget from '@site/src/components/Chat/ChatWidget'; // Import ChatWidget

export default function Root({ children }) {
  const [selectedText, setSelectedText] = useState('');
  const [showPopup, setShowPopup] = useState(false);
  const [popupPosition, setPopupPosition] = useState({ x: 0, y: 0 });
  const [chatInitialMessage, setChatInitialMessage] = useState('');
  const location = useLocation();

  useEffect(() => {
    const handleMouseUp = (event: MouseEvent) => {
      const selection = window.getSelection();
      const text = selection?.toString().trim();

      if (text && text.length > 0 && selection && selection.rangeCount > 0) {
        setSelectedText(text);
        setShowPopup(true);

        const range = selection.getRangeAt(0);
        const rect = range.getBoundingClientRect();
        setPopupPosition({
          x: rect.right + window.scrollX + 10,
          y: rect.top + window.scrollY,
        });
      } else {
        setShowPopup(false);
        setSelectedText('');
      }
    };

    document.addEventListener('mouseup', handleMouseUp);

    return () => {
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, []);

  useEffect(() => {
    setShowPopup(false);
    setSelectedText('');
    setChatInitialMessage(''); // Clear initial message on route change
  }, [location.pathname]);


  const handleAskAISelection = async () => {
    if (selectedText) {
      setChatInitialMessage(`Explain "${selectedText}"`);
      setShowPopup(false);
      // alert(`Ask AI about: "${selectedText}" (Placeholder for actual RAG call)`);
      // TODO: Implement actual call to /api/v1/rag/ask-selection
    }
  };

  // Function to be called from a swizzled Heading component
  const handleAskAIAboutSection = (sectionTitle: string, sectionContent: string) => {
    setChatInitialMessage(`Summarize and explain "${sectionTitle}" based on this context: ${sectionContent}`);
  };

  return (
    <>
      {children}
      {showPopup && selectedText && (
        <div
          style={{
            position: 'absolute',
            top: popupPosition.y,
            left: popupPosition.x,
            backgroundColor: 'var(--ifm-navbar-background-color)',
            border: '1px solid var(--ifm-toc-border-color)',
            borderRadius: '5px',
            padding: '8px',
            boxShadow: '0 2px 10px rgba(0,0,0,0.2)',
            zIndex: 10000,
            cursor: 'pointer',
          }}
          onClick={handleAskAISelection}
        >
          Ask AI about "{selectedText.substring(0, Math.min(selectedText.length, 20))}..."
        </div>
      )}
      <ChatWidget initialMessage={chatInitialMessage} />
    </>
  );
}