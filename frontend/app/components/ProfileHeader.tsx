'use client';

import { useState, useEffect } from 'react';
import Image from 'next/image';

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

  return (
    <header className="bg-white shadow-lg border-b-4 border-blue-600">
      <div className="container mx-auto px-4 py-8 max-w-7xl">
        <div className="flex flex-col md:flex-row items-center md:items-start gap-6">
          {/* Photo Section */}
          <div className="flex-shrink-0">
            <div className="relative w-48 h-48 rounded-full overflow-hidden border-4 border-blue-600 shadow-xl bg-gradient-to-br from-blue-100 to-blue-200">
              {profile.photoUrl ? (
                <Image
                  src={profile.photoUrl}
                  alt={profile.name}
                  fill
                  className="object-cover"
                  priority
                />
              ) : (
                <div className="w-full h-full flex items-center justify-center text-blue-600 text-6xl font-bold">
                  {profile.name.split(' ').map(n => n[0]).join('')}
                </div>
              )}
            </div>
          </div>

          {/* Info Section */}
          <div className="flex-1 text-center md:text-left">
            <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-2">
              {profile.name}
            </h1>
            <p className="text-xl md:text-2xl text-blue-600 font-semibold mb-4">
              {profile.title}
            </p>
            
            {/* Contact Info */}
            <div className="flex flex-wrap justify-center md:justify-start gap-4 text-sm text-gray-600 mb-4">
              <div className="flex items-center gap-2">
                <span className="text-gray-400">📍</span>
                <span>{profile.location}</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="text-gray-400">✉️</span>
                <a href={`mailto:${profile.email}`} className="hover:text-blue-600 transition-colors">
                  {profile.email}
                </a>
              </div>
              <div className="flex items-center gap-2">
                <span className="text-gray-400">💼</span>
                <a 
                  href={`https://${profile.linkedin}`} 
                  target="_blank" 
                  rel="noopener noreferrer"
                  className="hover:text-blue-600 transition-colors"
                >
                  LinkedIn
                </a>
              </div>
            </div>

            {/* Summary */}
            <div className="mt-4 p-4 bg-gradient-to-r from-blue-50 to-slate-50 rounded-lg border-l-4 border-blue-600">
              <p className="text-gray-700 leading-relaxed">
                {profile.summary}
              </p>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}

