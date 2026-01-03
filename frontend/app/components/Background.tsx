'use client';

import { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ChevronDown, BookOpen } from 'lucide-react';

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

  const [isExpanded, setIsExpanded] = useState(false);

  // Fetch background from API
  useEffect(() => {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
    fetch(`${apiUrl}/api/profile/background`)
      .then(res => res.json())
      .then(data => setExperiences(data))
      .catch(err => console.error('Failed to fetch background:', err));
  }, []);

  return (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, delay: 0.3 }}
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
          <BookOpen className="w-5 h-5 text-blue-600 dark:text-blue-400" />
          Professional Background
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
              {experiences.map((exp, index) => (
                <motion.div
                  key={index}
                  initial={{ opacity: 0, x: -20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: index * 0.1 }}
                  className="relative pl-6 pb-4 border-l-2 border-gray-300 dark:border-gray-600 last:border-l-0 last:pb-0"
                >
                  <div className="absolute -left-2 top-0 w-4 h-4 bg-blue-600 dark:bg-blue-500 rounded-full border-2 border-white dark:border-gray-800"></div>
                  
                  <div className="mb-2">
                    <h3 className="font-bold text-sm text-gray-900 dark:text-white">{exp.role}</h3>
                    <p className="text-blue-600 dark:text-blue-400 font-semibold text-xs">{exp.company}</p>
                    <p className="text-xs text-gray-500 dark:text-gray-400">{exp.period}</p>
                  </div>
                  
                  <ul className="mt-2 space-y-1.5">
                    {exp.highlights.map((highlight, hIndex) => (
                      <motion.li
                        key={hIndex}
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        transition={{ delay: (index * 0.1) + (hIndex * 0.05) }}
                        className="text-gray-700 dark:text-gray-300 text-xs flex items-start gap-2"
                      >
                        <span className="text-blue-600 dark:text-blue-400 mt-0.5">•</span>
                        <span>{highlight}</span>
                      </motion.li>
                    ))}
                  </ul>
                </motion.div>
              ))}
            </div>

            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ delay: 0.3 }}
              className="mt-5 p-3 bg-gray-50 dark:bg-gray-900/50 rounded-lg"
            >
              <p className="text-xs text-gray-700 dark:text-gray-300">
                <strong className="font-bold">15+ years</strong> of experience in building QE organizations and architecting 
                test automation frameworks for enterprise-scale applications.
              </p>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.div>
  );
}
