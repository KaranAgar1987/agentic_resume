'use client';

import { useState, useEffect } from 'react';

interface Skill {
  category: string;
  items: string[];
}

export default function KeySkills() {
  const [skills, setSkills] = useState<Skill[]>([
    {
      category: 'Leadership & Strategy',
      items: [
        'Enterprise Quality Strategy',
        'Team Building & Scaling',
        'Executive Engagement',
        'Vendor Management',
        'Talent Development'
      ]
    },
    {
      category: 'Technical Expertise',
      items: [
        'Microservices & Cloud-Native Testing',
        'Kubernetes (CKS/CKAD)',
        'Shift-Left & Contract Testing',
        'AI/ML in Testing',
        'Test Automation Architecture'
      ]
    },
    {
      category: 'Technology Stack',
      items: [
        'Playwright, Cypress, Selenium',
        'Kubernetes, Docker, AWS, Azure',
        'Java, Python, TypeScript',
        'Jenkins, GitHub Actions, GitLab CI'
      ]
    }
  ]);

  // Fetch skills from API
  useEffect(() => {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
    fetch(`${apiUrl}/api/profile/skills`)
      .then(res => res.json())
      .then(data => setSkills(data))
      .catch(err => console.error('Failed to fetch skills:', err));
  }, []);

  return (
    <div className="bg-white rounded-xl shadow-lg border border-gray-200 p-4">
      <h2 className="text-lg font-bold text-gray-900 mb-4 flex items-center gap-2">
        <span className="text-2xl">🎯</span>
        Key Skills
      </h2>
      
      <div className="space-y-4">
        {skills.map((skillGroup, index) => (
          <div key={index} className="border-l-4 border-blue-500 pl-4">
            <h3 className="font-semibold text-gray-800 mb-1.5 text-sm">
              {skillGroup.category}
            </h3>
            <ul className="space-y-1">
              {skillGroup.items.map((item, itemIndex) => (
                <li key={itemIndex} className="text-gray-600 text-xs flex items-start gap-1.5">
                  <span className="text-blue-500 mt-0.5">▸</span>
                  <span>{item}</span>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
    </div>
  );
}

