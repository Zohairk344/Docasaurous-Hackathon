import React, { useState, useEffect } from 'react';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import Heading from '@theme/Heading';
import clsx from 'clsx';
import Questionnaire from '@site/src/components/Onboarding/Questionnaire';
import PersonalizationToggle from '@site/src/components/Chapter/PersonalizationToggle';
import TranslateButton from '@site/src/components/Chapter/TranslateButton'; // Import TranslateButton
import ReactMarkdown from 'react-markdown'; // Assuming react-markdown is installed or will be

import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          {siteConfig.title}
        </Heading>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <a className="button button--secondary button--lg" href="/docs/intro">
            Docusaurus Tutorial - 5min ⏱️
          </a>
        </div>
      </div>
    </header>
  );
}

type DifficultyLevel = 'Beginner' | 'Intermediate' | 'Advanced'; // Define type here for consistency
type Language = 'en' | 'ur'; // Define language type

export default function Home(): JSX.Element {
  const {siteConfig} = useDocusaurusContext();
  const [showQuestionnaire, setShowQuestionnaire] = useState(true);
  const [personalizedContent, setPersonalizedContent] = useState<string | null>(null);
  const [translatedContent, setTranslatedContent] = useState<string | null>(null);
  const [selectedDifficulty, setSelectedDifficulty] = useState<DifficultyLevel>('Beginner'); // Default to Beginner
  const [selectedLanguage, setSelectedLanguage] = useState<Language>('en'); // Default to English


  // Function to fetch personalized content
  const fetchPersonalizedContent = async (chapterId: string, difficulty: DifficultyLevel) => {
    try {
      // TODO: Replace with actual chapter ID dynamic retrieval
      const response = await fetch(`http://localhost:8000/api/v1/chapters/${chapterId}/personalize?level=${difficulty}`, {
        headers: {
          // 'Authorization': `Bearer YOUR_AUTH_TOKEN`, // TODO: Add actual auth token
        },
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const result = await response.json();
      setPersonalizedContent(result.data.content);
    } catch (error) {
      console.error("Error fetching personalized content:", error);
      setPersonalizedContent("Failed to load personalized content.");
    }
  };

  // Function to fetch translated content
  const fetchTranslatedContent = async (chapterId: string, lang: Language) => {
    try {
      // TODO: Replace with actual chapter ID dynamic retrieval
      const response = await fetch(`http://localhost:8000/api/v1/chapters/${chapterId}/translate?lang=${lang}`, {
        headers: {
          // 'Authorization': `Bearer YOUR_AUTH_TOKEN`, // TODO: Add actual auth token
        },
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const result = await response.json();
      setTranslatedContent(result.data.content);
    } catch (error) {
      console.error("Error fetching translated content:", error);
      setTranslatedContent("Failed to load translated content.");
    }
  };


  // Effect to fetch personalized content when difficulty changes (and questionnaire is hidden)
  useEffect(() => {
    if (!showQuestionnaire) {
      // TODO: Replace 'intro' with dynamic chapter ID
      fetchPersonalizedContent('intro', selectedDifficulty);
    }
  }, [selectedDifficulty, showQuestionnaire]);

  // Effect to fetch translated content when language changes (and questionnaire is hidden)
  useEffect(() => {
    if (!showQuestionnaire) {
      // TODO: Replace 'intro' with dynamic chapter ID
      fetchTranslatedContent('intro', selectedLanguage);
    }
  }, [selectedLanguage, showQuestionnaire]);


  const handleQuestionnaireSubmit = async (data: any) => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/users/profile', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          // 'Authorization': `Bearer YOUR_AUTH_TOKEN`, // TODO: Add actual auth token
        },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const result = await response.json();
      console.log("Questionnaire submitted successfully:", result);
      setShowQuestionnaire(false);
      // After questionnaire, fetch initial personalized content
      // TODO: Replace 'intro' with dynamic chapter ID
      fetchPersonalizedContent('intro', selectedDifficulty);
      fetchTranslatedContent('intro', selectedLanguage); // Fetch translated content too

    } catch (error) {
      console.error("Error submitting questionnaire:", error);
      // Handle error, e.g., show an error message to the user
    }
  };

  const handlePersonalizationToggle = (level: DifficultyLevel) => {
    setSelectedDifficulty(level);
  };

  const handleTranslationToggle = (lang: Language) => {
    setSelectedLanguage(lang);
  };


  return (
    <Layout
      title={`Hello from ${siteConfig.title}`}
      description="Description will go into a meta tag in <head />">
      {showQuestionnaire ? (
        <Questionnaire onSubmit={handleQuestionnaireSubmit} />
      ) : (
        <>
          <HomepageHeader />
          <main>
            <div className="container margin-vert--lg">
              <div className="row">
                <div className="col col--10 col--offset-1">
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '20px' }}>
                    <PersonalizationToggle onToggle={handlePersonalizationToggle} initialLevel={selectedDifficulty} />
                    <TranslateButton onToggle={handleTranslationToggle} initialLanguage={selectedLanguage} />
                  </div>
                  {translatedContent && selectedLanguage === 'ur' ? (
                    <ReactMarkdown>{translatedContent}</ReactMarkdown>
                  ) : personalizedContent ? (
                    <ReactMarkdown>{personalizedContent}</ReactMarkdown>
                  ) : (
                    <p>Loading content...</p>
                  )}
                </div>
              </div>
            </div>
            {/* <HomepageFeatures /> This is commented out as content from personalize api is preferred */}
          </main>
        </>
      )}
    </Layout>
  );
}
