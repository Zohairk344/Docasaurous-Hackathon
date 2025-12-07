import React, { useState } from 'react';
import clsx from 'clsx';
import styles from './Questionnaire.module.css';

type ExperienceLevel = 'Beginner' | 'Intermediate' | 'Advanced';

interface QuestionnaireProps {
  onSubmit: (data: UserProfileData) => void;
}

interface UserProfileData {
  softwareExperience: ExperienceLevel;
  hardwareExperience: ExperienceLevel;
  aiMlFamiliarity: ExperienceLevel;
  roboticsExposure: ExperienceLevel;
}

const experienceOptions: ExperienceLevel[] = ['Beginner', 'Intermediate', 'Advanced'];

function Questionnaire({ onSubmit }: QuestionnaireProps): JSX.Element {
  const [softwareExperience, setSoftwareExperience] = useState<ExperienceLevel>('Beginner');
  const [hardwareExperience, setHardwareExperience] = useState<ExperienceLevel>('Beginner');
  const [aiMlFamiliarity, setAiMlFamiliarity] = useState<ExperienceLevel>('Beginner');
  const [roboticsExposure, setRoboticsExposure] = useState<ExperienceLevel>('Beginner');

  const handleSubmit = (event: React.FormEvent) => {
    event.preventDefault();
    onSubmit({
      softwareExperience,
      hardwareExperience,
      aiMlFamiliarity,
      roboticsExposure,
    });
  };

  const renderSelect = (
    label: string,
    value: ExperienceLevel,
    onChange: (e: React.ChangeEvent<HTMLSelectElement>) => void
  ) => (
    <div className={clsx(styles.formGroup)}>
      <label>{label}:</label>
      <select value={value} onChange={onChange} className={styles.select}>
        {experienceOptions.map((option) => (
          <option key={option} value={option}>
            {option}
          </option>
        ))}
      </select>
    </div>
  );

  return (
    <div className={clsx(styles.questionnaireContainer)}>
      <h2>Welcome! Tell us about your experience:</h2>
      <form onSubmit={handleSubmit}>
        {renderSelect(
          'Software Experience',
          softwareExperience,
          (e) => setSoftwareExperience(e.target.value as ExperienceLevel)
        )}
        {renderSelect(
          'Hardware Experience',
          hardwareExperience,
          (e) => setHardwareExperience(e.target.value as ExperienceLevel)
        )}
        {renderSelect(
          'AI/ML Familiarity',
          aiMlFamiliarity,
          (e) => setAiMlFamiliarity(e.target.value as ExperienceLevel)
        )}
        {renderSelect(
          'Robotics Exposure',
          roboticsExposure,
          (e) => setRoboticsExposure(e.target.value as ExperienceLevel)
        )}
        <button type="submit" className={clsx('button button--primary', styles.submitButton)}>
          Save Profile
        </button>
      </form>
    </div>
  );
}

export default Questionnaire;