import React, { useState } from 'react';
import { Search, Send, User, MapPin, Hash, TrendingUp, Mail, Sparkles, CheckCircle, Loader2, Instagram, Youtube, Twitter } from 'lucide-react';
import axios from 'axios';
import { auth } from '../config/firebase';
import DashboardLayout from '../components/DashboardLayout';
import toast from 'react-hot-toast';
import { motion } from 'framer-motion';

const InfluencerOutreach = () => {
  const [city, setCity] = useState('');
  const [niche, setNiche] = useState('');
  const [platform, setPlatform] = useState('Instagram');
  const [influencers, setInfluencers] = useState([]);
  const [loading, setLoading] = useState(false);
  const [selectedInfluencer, setSelectedInfluencer] = useState(null);
  const [brandName, setBrandName] = useState('');
  const [campaignDetails, setCampaignDetails] = useState('');
  const [generatedMessage, setGeneratedMessage] = useState('');
  const [messageLoading, setMessageLoading] = useState(false);

  const searchInfluencers = async () => {
    if (!city || !niche) {
      toast.error('Please enter both city and niche');
      return;
    }

    setLoading(true);
    try {
      const token = await auth.currentUser?.getIdToken();
      const response = await axios.post(
        'http://localhost:8000/api/influencers/search',
        { city, niche, platform },
        { headers: { Authorization: `Bearer ${token}` } }
      );
      setInfluencers(response.data.influencers);
      toast.success(`Found ${response.data.influencers.length} influencers`);
    } catch (error) {
      console.error('Error searching influencers:', error);
      toast.error('Failed to search influencers');
    } finally {
      setLoading(false);
    }
  };

  const generateMessage = async (influencer) => {
    if (!brandName || !campaignDetails) {
      toast.error('Please enter brand name and campaign details first');
      return;
    }

    setMessageLoading(true);
    setSelectedInfluencer(influencer);
    try {
      const token = await auth.currentUser?.getIdToken();
      const response = await axios.post(
        'http://localhost:8000/api/influencers/generate-message',
        { influencer, brand_name: brandName, campaign_details: campaignDetails },
        { headers: { Authorization: `Bearer ${token}` } }
      );
      setGeneratedMessage(response.data.message);
    } catch (error) {
      console.error('Error generating message:', error);
      toast.error('Failed to generate message');
    } finally {
      setMessageLoading(false);
    }
  };

  const saveOutreach = async () => {
    if (!selectedInfluencer || !generatedMessage) return;

    try {
      const token = await auth.currentUser?.getIdToken();
      await axios.post(
        'http://localhost:8000/api/influencers/save-outreach',
        {
          influencer: selectedInfluencer,
          message: generatedMessage,
          brand_name: brandName,
          campaign_details: campaignDetails
        },
        { headers: { Authorization: `Bearer ${token}` } }
      );
      toast.success('Outreach campaign saved!');
      setSelectedInfluencer(null);
      setGeneratedMessage('');
    } catch (error) {
      console.error('Error saving outreach:', error);
      toast.error('Failed to save outreach');
    }
  };

  const getSocialIcon = (url) => {
    if (!url) return null;
    if (url.includes('instagram')) return <Instagram className="w-4 h-4" />;
    if (url.includes('tiktok')) return <span className="text-xs font-bold">TT</span>;
    if (url.includes('youtube')) return <Youtube className="w-4 h-4" />;
    if (url.includes('twitter') || url.includes('x.com')) return <Twitter className="w-4 h-4" />;
    return null;
  };

  return (
    <DashboardLayout>
      <motion.div
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3 }}
        className="mb-12"
      >
        <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900 mb-3">
          Influencer Outreach
        </h1>
        <p className="text-lg text-primary-600">
          Find and connect with local influencers using AI-powered search
        </p>
      </motion.div>

      {/* Search Section */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3, delay: 0.1 }}
        className="card mb-8"
      >
        <h2 className="text-xl font-semibold text-primary-900 mb-6">Campaign Details</h2>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <div>
            <label className="block text-sm font-medium text-primary-900 mb-2">
              Brand Name
            </label>
            <input
              type="text"
              value={brandName}
              onChange={(e) => setBrandName(e.target.value)}
              className="input-field"
              placeholder="Your Brand"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-primary-900 mb-2">
              Campaign Details
            </label>
            <input
              type="text"
              value={campaignDetails}
              onChange={(e) => setCampaignDetails(e.target.value)}
              className="input-field"
              placeholder="Product launch, event promotion, etc."
            />
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div>
            <label className="block text-sm font-medium text-primary-900 mb-2">
              City
            </label>
            <input
              type="text"
              value={city}
              onChange={(e) => setCity(e.target.value)}
              className="input-field"
              placeholder="New York, Los Angeles..."
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-primary-900 mb-2">
              Niche
            </label>
            <input
              type="text"
              value={niche}
              onChange={(e) => setNiche(e.target.value)}
              className="input-field"
              placeholder="Fitness, Fashion, Tech..."
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-primary-900 mb-2">
              Platform
            </label>
            <select
              value={platform}
              onChange={(e) => setPlatform(e.target.value)}
              className="input-field"
            >
              <option value="Instagram">Instagram</option>
              <option value="TikTok">TikTok</option>
              <option value="YouTube">YouTube</option>
            </select>
          </div>
        </div>

        <button
          onClick={searchInfluencers}
          disabled={loading}
          className="btn-primary w-full mt-6 flex items-center justify-center gap-2"
        >
          {loading ? (
            <Loader2 className="w-5 h-5 animate-spin" />
          ) : (
            <Search className="w-5 h-5" />
          )}
          <span>{loading ? 'Searching...' : 'Find Influencers'}</span>
        </button>
      </motion.div>

      {/* Influencers Grid */}
      {influencers.length > 0 && (
        <div>
          <h2 className="text-2xl font-semibold text-primary-900 mb-6">
            Search Results
            <span className="text-primary-600 font-normal ml-2">({influencers.length})</span>
          </h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
            {influencers.map((influencer, index) => (
              <motion.div
                key={index}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: index * 0.05 }}
                className="card-hover"
              >
                <div className="flex items-start justify-between mb-4">
                  <div className="flex items-center gap-3">
                    <div className="w-12 h-12 bg-primary-900 rounded-full flex items-center justify-center text-white">
                      <User className="w-6 h-6" />
                    </div>
                    <div>
                      <h3 className="font-semibold text-primary-900">{influencer.name}</h3>
                      <p className="text-sm text-primary-600">@{influencer.handle}</p>
                    </div>
                  </div>
                  {influencer.verified && (
                    <CheckCircle className="w-5 h-5 text-blue-500 flex-shrink-0" />
                  )}
                </div>

                <div className="space-y-2 mb-4">
                  <div className="flex items-center gap-2 text-sm text-primary-600">
                    <MapPin className="w-4 h-4 flex-shrink-0" />
                    <span>{influencer.location}</span>
                  </div>
                  <div className="flex items-center gap-2 text-sm text-primary-600">
                    <Hash className="w-4 h-4 flex-shrink-0" />
                    <span>{influencer.niche}</span>
                  </div>
                  <div className="flex items-center gap-2 text-sm text-primary-600">
                    <TrendingUp className="w-4 h-4 flex-shrink-0" />
                    <span>{influencer.followers} • {influencer.engagement_rate} engagement</span>
                  </div>
                </div>

                <p className="text-sm text-primary-600 mb-4 leading-relaxed line-clamp-3">
                  {influencer.bio}
                </p>

                {/* Social Media Links */}
                <div className="flex gap-2 mb-4">
                  {influencer.instagram_url && (
                    <a
                      href={influencer.instagram_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center justify-center w-8 h-8 rounded-md bg-primary-100 text-primary-900 hover:bg-primary-200 transition-colors"
                      title="Instagram"
                    >
                      {getSocialIcon(influencer.instagram_url)}
                    </a>
                  )}
                  {influencer.tiktok_url && (
                    <a
                      href={influencer.tiktok_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center justify-center w-8 h-8 rounded-md bg-primary-100 text-primary-900 hover:bg-primary-200 transition-colors"
                      title="TikTok"
                    >
                      {getSocialIcon(influencer.tiktok_url)}
                    </a>
                  )}
                  {influencer.youtube_url && (
                    <a
                      href={influencer.youtube_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center justify-center w-8 h-8 rounded-md bg-primary-100 text-primary-900 hover:bg-primary-200 transition-colors"
                      title="YouTube"
                    >
                      {getSocialIcon(influencer.youtube_url)}
                    </a>
                  )}
                  {influencer.twitter_url && (
                    <a
                      href={influencer.twitter_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center justify-center w-8 h-8 rounded-md bg-primary-100 text-primary-900 hover:bg-primary-200 transition-colors"
                      title="Twitter/X"
                    >
                      {getSocialIcon(influencer.twitter_url)}
                    </a>
                  )}
                </div>

                <div className="flex gap-2">
                  <button
                    onClick={() => generateMessage(influencer)}
                    className="btn-primary flex-1 flex items-center justify-center gap-2 text-sm py-2"
                  >
                    <Send className="w-4 h-4" />
                    Generate Message
                  </button>
                  <a
                    href={`mailto:${influencer.email}`}
                    className="inline-flex items-center justify-center w-10 h-10 rounded-md bg-primary-100 text-primary-900 hover:bg-primary-200 transition-colors"
                    title="Send Email"
                  >
                    <Mail className="w-4 h-4" />
                  </a>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      )}

      {/* Message Generation Modal */}
      {selectedInfluencer && (
        <div className="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center p-4 z-50">
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.2 }}
            className="card max-w-2xl w-full"
          >
            <h3 className="text-2xl font-semibold text-primary-900 mb-6">
              Outreach to {selectedInfluencer.name}
            </h3>
            
            {messageLoading ? (
              <div className="text-center py-12">
                <Loader2 className="w-12 h-12 text-primary-900 animate-spin mx-auto mb-4" />
                <p className="text-primary-600">Generating personalized message...</p>
              </div>
            ) : (
              <>
                <textarea
                  value={generatedMessage}
                  onChange={(e) => setGeneratedMessage(e.target.value)}
                  className="input-field h-64 mb-6 resize-none"
                  placeholder="Generated message will appear here..."
                />
                <div className="flex gap-4">
                  <button
                    onClick={saveOutreach}
                    className="btn-primary flex-1"
                  >
                    Save Campaign
                  </button>
                  <button
                    onClick={() => {
                      setSelectedInfluencer(null);
                      setGeneratedMessage('');
                    }}
                    className="btn-secondary"
                  >
                    Close
                  </button>
                </div>
              </>
            )}
          </motion.div>
        </div>
      )}

      {/* Empty State */}
      {!loading && influencers.length === 0 && city && niche && (
        <div className="card text-center py-12">
          <Sparkles className="w-12 h-12 text-primary-600 mx-auto mb-4" />
          <p className="text-lg text-primary-600">
            No influencers found. Try different search parameters.
          </p>
        </div>
      )}
    </DashboardLayout>
  );
};

export default InfluencerOutreach;
