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

export default function ModernHeader() {
  const [profile, setProfile] = useState<ProfileData>({
    name: 'Karan Agarwal',
    title: 'Senior Test Architect & Quality Engineering Leader',
    location: 'Gurgaon, India',
    email: 'karan_2k05@yahoo.com',
    linkedin: 'linkedin.com/in/karan-agarwal-1a44842b',
    summary: 'Senior Test Architect with over 1.5 decades of experience in designing and managing complex, enterprise-scale quality transformations for tier-1 banking and financial services organizations.',
  });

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
      initial={{ y: -20, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.5 }}
      className="relative bg-white/80 dark:bg-gray-900/80 backdrop-blur-xl border-b border-gray-200/50 dark:border-gray-700/50 flex-shrink-0 transition-all duration-300"
      style={{
        boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)'
      }}
    >
      <div className="container mx-auto px-8 py-4 max-w-[1920px]">
        <div className="flex items-center justify-between gap-8">
          {/* Left: Name & Title */}
          <div className="flex items-center gap-6 flex-1 min-w-0">
            {/* Photo - Smaller, circular */}
            <motion.div
              initial={{ scale: 0 }}
              animate={{ scale: 1 }}
              transition={{ delay: 0.2, type: 'spring', stiffness: 200 }}
              className="flex-shrink-0"
            >
              <div className="relative w-16 h-16 rounded-full overflow-hidden border-2 border-blue-600 dark:border-blue-500 shadow-lg ring-2 ring-blue-100 dark:ring-blue-900/50">
                <Image
                  src="/profile-photo.png"
                  alt={profile.name}
                  fill
                  className="object-cover"
                  priority
                  sizes="64px"
                />
              </div>
            </motion.div>

            {/* Name & Title */}
            <div className="flex-1 min-w-0">
              <motion.h1 
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: 0.3, duration: 0.5 }}
                className="text-4xl md:text-5xl font-black text-gray-900 dark:text-white tracking-tight truncate"
              >
                {profile.name}
              </motion.h1>
              <motion.p 
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: 0.4, duration: 0.5 }}
                className="text-sm md:text-base text-blue-600 dark:text-blue-400 font-semibold mt-1 truncate"
              >
                {profile.title}
              </motion.p>
            </div>
          </div>

          {/* Center: Contact Info */}
          <motion.div 
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.5, duration: 0.5 }}
            className="hidden lg:flex items-center gap-6 text-sm text-gray-700 dark:text-gray-300"
          >
            <a 
              href={`mailto:${profile.email}`} 
              className="flex items-center gap-2 hover:text-blue-600 dark:hover:text-blue-400 transition-colors duration-200"
            >
              <Mail className="w-4 h-4 flex-shrink-0" />
              <span className="hidden xl:inline">{profile.email}</span>
            </a>
            <div className="flex items-center gap-2">
              <MapPin className="w-4 h-4 flex-shrink-0" />
              <span className="hidden xl:inline">{profile.location}</span>
            </div>
          </motion.div>

          {/* Right: LinkedIn & Download */}
          <div className="flex items-center gap-4 flex-shrink-0">
            <motion.a
              href={`https://${profile.linkedin}`}
              target="_blank"
              rel="noopener noreferrer"
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.6, duration: 0.5 }}
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="p-2.5 rounded-lg bg-gray-100 dark:bg-gray-800 hover:bg-blue-100 dark:hover:bg-blue-900/30 text-gray-700 dark:text-gray-300 hover:text-blue-600 dark:hover:text-blue-400 transition-all duration-200"
            >
              <Linkedin className="w-5 h-5" />
            </motion.a>
            
            <motion.a
              href={resumeUrl}
              download
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.7, duration: 0.5 }}
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className="inline-flex items-center gap-2 px-5 py-2.5 bg-blue-600 dark:bg-blue-500 text-white font-semibold rounded-lg shadow-lg hover:shadow-xl transition-all duration-200"
            >
              <Download className="w-4 h-4" />
              <span className="hidden sm:inline">Download</span>
            </motion.a>
          </div>
        </div>
      </div>
    </motion.header>
  );
}

