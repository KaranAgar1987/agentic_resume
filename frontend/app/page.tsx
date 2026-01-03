'use client';

import Chat from './components/Chat';
import ModernHeader from './components/ModernHeader';
import KeySkills from './components/KeySkills';
import Background from './components/Background';
import ThemeToggle from './components/ThemeToggle';
import { motion } from 'framer-motion';
import { MessageCircle } from 'lucide-react';

export default function Home() {
  return (
    <main className="h-screen overflow-hidden bg-gradient-to-br from-gray-50 via-white to-gray-100 dark:from-gray-950 dark:via-gray-900 dark:to-gray-950 flex flex-col transition-colors duration-300">
      {/* Theme Toggle */}
      <ThemeToggle />

      {/* Section 1: Top Header Bar - Compact, Horizontal */}
      <ModernHeader />

      {/* Section 2 & 3: Left Sidebar + Right Chat */}
      <div className="flex-1 flex gap-6 px-6 py-6 overflow-hidden">
        {/* Section 2: Left Sidebar - Narrow, Collapsible */}
        <motion.aside
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.5, delay: 0.2 }}
          className="w-full lg:w-80 xl:w-96 flex-shrink-0 space-y-4 overflow-y-auto pr-2"
        >
          <KeySkills />
          <Background />
        </motion.aside>

        {/* Section 3: Right Chat Window - Large, Prominent */}
        <motion.div
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.5, delay: 0.3 }}
          className="flex-1 min-w-0 h-full"
        >
          <div className="bg-white/90 dark:bg-gray-800/90 backdrop-blur-xl rounded-2xl shadow-2xl border border-gray-200/50 dark:border-gray-700/50 h-full flex flex-col transition-all duration-300"
               style={{
                 boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)'
               }}
          >
            {/* Chat Header */}
            <div className="px-8 py-5 border-b border-gray-200/50 dark:border-gray-700/50 bg-gradient-to-r from-blue-600 to-blue-700 dark:from-blue-500 dark:to-blue-600 rounded-t-2xl flex-shrink-0">
              <div className="flex items-center gap-4">
                <div className="w-10 h-10 rounded-full bg-white/20 flex items-center justify-center">
                  <MessageCircle className="w-6 h-6 text-white" />
                </div>
                <div>
                  <h2 className="text-2xl font-black text-white">
                    Chat with Karan
                  </h2>
                  <p className="text-sm text-blue-100 dark:text-blue-200 mt-0.5">
                    Ask me anything about my experience, skills, or background
                  </p>
                </div>
              </div>
            </div>
            
            {/* Chat Content */}
            <div className="flex-1 overflow-hidden">
              <Chat />
            </div>
          </div>
        </motion.div>
      </div>
    </main>
  );
}
