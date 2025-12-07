import React, { useState } from 'react';
import clsx from 'clsx';
import styles from './TranslateButton.module.css';

interface TranslateButtonProps {
  onToggle: (language: 'en' | 'ur') => void;
  initialLanguage?: 'en' | 'ur';
}

function TranslateButton({ onToggle, initialLanguage = 'en' }: TranslateButtonProps): JSX.Element {
  const [currentLanguage, setCurrentLanguage] = useState<'en' | 'ur'>(initialLanguage);

  const toggleLanguage = () => {
    const newLanguage = currentLanguage === 'en' ? 'ur' : 'en';
    setCurrentLanguage(newLanguage);
    onToggle(newLanguage);
  };

  return (
    <button
      className={clsx('button button--secondary', styles.translateButton)}
      onClick={toggleLanguage}
    >
      {currentLanguage === 'en' ? 'Translate to Urdu' : 'Show Original (English)'}
    </button>
  );
}

export default TranslateButton;
