'use client';

import { useState, useEffect } from 'react';

interface Experience {
  company: string;
  role: string;
  period: string;
  highlights: string[];
}

export default function Background() {
  const [experiences, setExperiences] = useState<Experience[]>([
    {
      company: 'Leading Financial Services',
      role: 'Senior Test Architect',
      period: 'Recent Years',
      highlights: [
        'Standardized practices for 1,000+ testers',
        'CIO/CTO advisor on quality strategy',
        'Built enterprise dashboards for quality risk visibility',
        'Implemented shift-left and contract testing'
      ]
    },
    {
      company: 'Enterprise Organizations',
      role: 'QE Leader & Architect',
      period: '15+ Years',
      highlights: [
        'Designed complex test automation frameworks',
        'Built QE organizations from ground up',
        'Architected quality transformations',
        'Led teams across multiple geographies'
      ]
    }
  ]);

  // Fetch background from API
  useEffect(() => {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
    fetch(`${apiUrl}/api/profile/background`)
      .then(res => res.json())
      .then(data => setExperiences(data))
      .catch(err => console.error('Failed to fetch background:', err));
  }, []);

  return (
    <div className="bg-white rounded-xl shadow-lg border border-gray-200 p-4">
      <h2 className="text-lg font-bold text-gray-900 mb-4 flex items-center gap-2">
        <span className="text-2xl">📚</span>
        Professional Background
      </h2>
      
      <div className="space-y-4">
        {experiences.map((exp, index) => (
          <div key={index} className="relative pl-8 pb-6 border-l-2 border-gray-300 last:border-l-0 last:pb-0">
            <div className="absolute -left-2 top-0 w-4 h-4 bg-blue-600 rounded-full border-2 border-white"></div>
            
            <div className="mb-1.5">
              <h3 className="font-bold text-sm text-gray-900">{exp.role}</h3>
              <p className="text-blue-600 font-semibold text-xs">{exp.company}</p>
              <p className="text-xs text-gray-500">{exp.period}</p>
            </div>
            
            <ul className="mt-2 space-y-1">
              {exp.highlights.map((highlight, hIndex) => (
                <li key={hIndex} className="text-gray-700 text-xs flex items-start gap-1.5">
                  <span className="text-blue-500 mt-0.5">•</span>
                  <span>{highlight}</span>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>

      <div className="mt-4 p-3 bg-gradient-to-r from-blue-50 to-slate-50 rounded-lg">
        <p className="text-xs text-gray-700">
          <strong>15+ years</strong> of experience in building QE organizations and architecting 
          test automation frameworks for enterprise-scale applications.
        </p>
      </div>
    </div>
  );
}

