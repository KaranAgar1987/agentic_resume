import Chat from './components/Chat';
import ProfileHeader from './components/ProfileHeader';
import KeySkills from './components/KeySkills';
import Background from './components/Background';

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-slate-100">
      {/* Header Section with Photo and High-Level Info */}
      <ProfileHeader />

      <div className="container mx-auto px-4 py-8 max-w-7xl">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column - Key Skills & Background */}
          <div className="lg:col-span-1 space-y-8">
            {/* Key Skills Section */}
            <KeySkills />

            {/* Past Background Section */}
            <Background />
          </div>

          {/* Right Column - Chat Section */}
          <div className="lg:col-span-2">
            <div className="bg-white rounded-xl shadow-xl border border-gray-200 h-[700px] flex flex-col">
              <div className="px-6 py-4 border-b border-gray-200 bg-gradient-to-r from-blue-600 to-blue-700 rounded-t-xl">
                <h2 className="text-xl font-semibold text-white flex items-center gap-2">
                  <span className="text-2xl">💬</span>
                  Chat with Karan
                </h2>
                <p className="text-sm text-blue-100 mt-1">
                  Ask me anything about my experience, skills, or background
                </p>
              </div>
              <Chat />
            </div>
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="bg-slate-800 text-gray-300 text-center py-6 mt-12">
        <p className="text-sm">
          © 2024 Karan Agarwal - Senior Test Architect & QE Leader
        </p>
      </footer>
    </main>
  );
}
