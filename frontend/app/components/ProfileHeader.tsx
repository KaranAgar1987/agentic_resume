'use client';

import { useState, useEffect } from 'react';
import Image from 'next/image';
import { motion } from 'framer-motion';
import { Download, Mail, MapPin, Linkedin } from 'lucide-react';

interface ProfileData {
  name: string;
  title: string;
  location: string;
  email: string;
  linkedin: string;
  summary: string;
  photoUrl?: string;
}

export default function ProfileHeader() {
  const [profile, setProfile] = useState<ProfileData>({
    name: 'Karan Agarwal',
    title: 'Senior Test Architect & Quality Engineering Leader',
    location: 'Gurgaon, India',
    email: 'karan_2k05@yahoo.com',
    linkedin: 'linkedin.com/in/karan-agarwal-1a44842b',
    summary: 'Senior Test Architect with over 1.5 decades of experience in designing and managing complex, enterprise-scale quality transformations for tier-1 banking and financial services organizations.',
  });

  // Fetch profile data from API endpoint
  useEffect(() => {
    const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
    fetch(`${apiUrl}/api/profile`)
      .then(res => res.json())
      .then(data => setProfile(prev => ({ ...prev, ...data })))
      .catch(err => console.error('Failed to fetch profile:', err));
  }, []);

  const resumeUrl = '/resume/Karan_Agarwal_Test_Architect_SVP.docx';

  return (
    <motion.header 
      initial={{ y: -50, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.6, ease: 'easeOut' }}
      className="bg-white dark:bg-gray-900 border-b-2 border-blue-600 dark:border-blue-500 flex-shrink-0 transition-colors duration-300"
    >
      <div className="container mx-auto px-6 py-6 max-w-7xl">
        <div className="flex flex-col md:flex-row items-center md:items-start gap-6">
          {/* Photo Section */}
          <motion.div 
            className="flex-shrink-0"
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2, type: 'spring', stiffness: 200 }}
          >
            <div className="relative w-36 h-36 md:w-44 md:h-44 rounded-full overflow-hidden border-4 border-blue-600 dark:border-blue-500 shadow-2xl ring-4 ring-blue-100 dark:ring-blue-900/50">
              <Image
                src="/profile-photo.png"
                alt={profile.name}
                fill
                className="object-cover"
                priority
                sizes="(max-width: 768px) 144px, 176px"
              />
            </div>
          </motion.div>

          {/* Info Section */}
          <div className="flex-1 text-center md:text-left">
            <motion.h1 
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.3, duration: 0.5 }}
              className="text-5xl md:text-6xl font-black text-gray-900 dark:text-white mb-2 tracking-tight"
            >
              {profile.name}
            </motion.h1>
            <motion.p 
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.4, duration: 0.5 }}
              className="text-xl md:text-2xl text-blue-600 dark:text-blue-400 font-bold mb-4"
            >
              {profile.title}
            </motion.p>
            
            {/* Contact Info */}
            <motion.div 
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ delay: 0.5, duration: 0.5 }}
              className="flex flex-wrap justify-center md:justify-start gap-4 text-sm text-gray-700 dark:text-gray-300 mb-4"
            >
              <a 
                href={`mailto:${profile.email}`} 
                className="flex items-center gap-2 hover:text-blue-600 dark:hover:text-blue-400 transition-colors duration-200"
              >
                <Mail className="w-4 h-4" />
                <span>{profile.email}</span>
              </a>
              <div className="flex items-center gap-2">
                <MapPin className="w-4 h-4" />
                <span>{profile.location}</span>
              </div>
              <a 
                href={`https://${profile.linkedin}`} 
                target="_blank" 
                rel="noopener noreferrer"
                className="flex items-center gap-2 hover:text-blue-600 dark:hover:text-blue-400 transition-colors duration-200"
              >
                <Linkedin className="w-4 h-4" />
                <span>LinkedIn</span>
              </a>
            </motion.div>

            {/* Download Resume Button */}
            <motion.a
              href={resumeUrl}
              download
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.6, duration: 0.5 }}
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="inline-flex items-center gap-2 px-6 py-3 bg-blue-600 dark:bg-blue-500 text-white font-semibold rounded-lg shadow-lg hover:shadow-xl transition-all duration-300 mb-4"
            >
              <Download className="w-5 h-5" />
              <span>Download Resume</span>
            </motion.a>

            {/* Summary */}
            <motion.div 
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.7, duration: 0.5 }}
              className="mt-4 p-4 bg-gray-50 dark:bg-gray-800/50 rounded-lg border-l-4 border-blue-600 dark:border-blue-500"
            >
              <p className="text-gray-700 dark:text-gray-300 text-sm md:text-base leading-relaxed">
                {profile.summary}
              </p>
            </motion.div>
          </div>
        </div>
      </div>
    </motion.header>
  );
}
