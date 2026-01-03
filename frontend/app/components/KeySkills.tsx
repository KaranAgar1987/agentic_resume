'use client';

import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ChevronDown, Target } from 'lucide-react';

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

  const [isExpanded, setIsExpanded] = useState(false);

  // Fetch skills from API
  useEffect(() => {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
    fetch(`${apiUrl}/api/profile/skills`)
      .then(res => res.json())
      .then(data => setSkills(data))
      .catch(err => console.error('Failed to fetch skills:', err));
  }, []);

  return (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, delay: 0.2 }}
      className="bg-white/90 dark:bg-gray-800/90 backdrop-blur-xl rounded-2xl shadow-xl border border-gray-200/50 dark:border-gray-700/50 p-6 transition-all duration-300"
      style={{
        boxShadow: '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)'
      }}
    >
      <button
        onClick={() => setIsExpanded(!isExpanded)}
        className="w-full flex items-center justify-between mb-4 group"
      >
        <h2 className="text-xl font-black text-gray-900 dark:text-white flex items-center gap-2">
          <Target className="w-5 h-5 text-blue-600 dark:text-blue-400" />
          Key Skills
        </h2>
        <motion.div
          animate={{ rotate: isExpanded ? 180 : 0 }}
          transition={{ duration: 0.3 }}
        >
          <ChevronDown className="w-5 h-5 text-gray-500 dark:text-gray-400 group-hover:text-blue-600 dark:group-hover:text-blue-400 transition-colors" />
        </motion.div>
      </button>
      
      <AnimatePresence>
        {isExpanded && (
          <motion.div
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: 'auto', opacity: 1 }}
            exit={{ height: 0, opacity: 0 }}
            transition={{ duration: 0.3 }}
            className="overflow-hidden"
          >
            <div className="space-y-5 pt-2">
              {skills.map((skillGroup, index) => (
                <motion.div
                  key={index}
                  initial={{ opacity: 0, x: -20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: index * 0.1 }}
                  className="border-l-4 border-blue-600 dark:border-blue-500 pl-4"
                >
                  <h3 className="font-bold text-gray-800 dark:text-gray-200 mb-2 text-sm">
                    {skillGroup.category}
                  </h3>
                  <ul className="space-y-1.5">
                    {skillGroup.items.map((item, itemIndex) => (
                      <motion.li
                        key={itemIndex}
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        transition={{ delay: (index * 0.1) + (itemIndex * 0.05) }}
                        className="text-gray-600 dark:text-gray-400 text-xs flex items-start gap-2"
                      >
                        <span className="text-blue-600 dark:text-blue-400 mt-1">▸</span>
                        <span>{item}</span>
                      </motion.li>
                    ))}
                  </ul>
                </motion.div>
              ))}
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.div>
  );
}
