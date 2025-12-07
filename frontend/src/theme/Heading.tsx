import React from 'react';
import OriginalHeading from '@theme-original/Heading';
import type HeadingType from '@theme/Heading';
import { useColorMode } from '@docusaurus/theme-common';

type Props = React.ComponentProps<typeof OriginalHeading>;

export default function Heading(props: Props): JSX.Element {
  const { as: Tag, id, children } = props;
  const { isDarkTheme } = useColorMode();

  // Only add button to H2 headings within doc content (arbitrary decision for now)
  const shouldAddButton = Tag === 'h2' && id; 

  const handleAskAIAboutSection = () => {
    // This is a placeholder. In a real scenario, you'd pass content up to Root.tsx or a global state.
    alert(`Ask AI about section: "${children}" (ID: ${id})`); 
    // Example: Triggering ChatWidget with initial message
    // window.dispatchEvent(new CustomEvent('askAIAboutSection', { detail: { title: children, content: id } }));
  };

  return (
    <>
      <OriginalHeading {...props} />
      {shouldAddButton && (
        <a className="hash-link" onClick={handleAskAIAboutSection} title="Ask AI About This Section">
          <svg
            aria-hidden="true"
            width="16"
            height="16"
            viewBox="0 0 24 24"
            fill="currentColor"
            style={{ marginLeft: '0.5rem', cursor: 'pointer' }}
          >
            {/* AI icon path (e.g., a simple brain or question mark) */}
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 17h-2v-2h2v2zm2.07-7.75l-.9.92C13.44 12.72 13 13.5 13 14h-2v-.5c0-1.1.45-2.1 1.17-2.83l1.24-1.26c.37-.36.59-.86.59-1.41 0-1.1-.9-2-2-2s-2 .9-2 2H8c0-2.21 1.79-4 4-4s4 1.79 4 4c0 .88-.36 1.68-.93 2.25z"/>
          </svg>
        </a>
      )}
    </>
  );
}
