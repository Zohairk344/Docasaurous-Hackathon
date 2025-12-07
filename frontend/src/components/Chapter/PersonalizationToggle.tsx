import React, { useState } from 'react';
import clsx from 'clsx';
import styles from './PersonalizationToggle.module.css';

type DifficultyLevel = 'Beginner' | 'Intermediate' | 'Advanced';

interface PersonalizationToggleProps {
  onToggle: (level: DifficultyLevel) => void;
  initialLevel?: DifficultyLevel;
}

const difficultyOptions: DifficultyLevel[] = ['Beginner', 'Intermediate', 'Advanced'];

function PersonalizationToggle({ onToggle, initialLevel = 'Beginner' }: PersonalizationToggleProps): JSX.Element {
  const [selectedLevel, setSelectedLevel] = useState<DifficultyLevel>(initialLevel);

  const handleChange = (event: React.ChangeEvent<HTMLSelectElement>) => {
    const newLevel = event.target.value as DifficultyLevel;
    setSelectedLevel(newLevel);
    onToggle(newLevel);
  };

  return (
    <div className={clsx(styles.toggleContainer)}>
      <label htmlFor="difficulty-toggle" className={styles.label}>Content Difficulty:</label>
      <select
        id="difficulty-toggle"
        className={styles.select}
        value={selectedLevel}
        onChange={handleChange}
      >
        {difficultyOptions.map((option) => (
          <option key={option} value={option}>
            {option}
          </option>
        ))}
      </select>
    </div>
  );
}

export default PersonalizationToggle;
