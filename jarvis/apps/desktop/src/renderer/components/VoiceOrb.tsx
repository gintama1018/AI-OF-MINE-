import React from 'react';
import { motion } from 'framer-motion';

interface VoiceOrbProps {
  state: 'idle' | 'listening' | 'processing' | 'speaking' | 'error';
}

const VoiceOrb: React.FC<VoiceOrbProps> = ({ state }) => {
  const stateColors = {
    idle: 'from-blue-500 to-cyan-500',
    listening: 'from-green-500 to-emerald-500',
    processing: 'from-yellow-500 to-orange-500',
    speaking: 'from-purple-500 to-pink-500',
    error: 'from-red-500 to-rose-500',
  };

  const pulseAnimation = {
    idle: { scale: [1, 1.05, 1], opacity: [0.8, 1, 0.8] },
    listening: { scale: [1, 1.2, 1], opacity: [1, 0.8, 1] },
    processing: { scale: [1, 1.1, 1.05, 1], opacity: [0.9, 1, 0.9, 1] },
    speaking: { scale: [1, 1.15, 1], opacity: [1, 0.9, 1] },
    error: { scale: [1, 1.1, 1], opacity: [1, 0.7, 1] },
  };

  return (
    <div className="voice-orb-wrapper">
      <motion.div
        className={`voice-orb bg-gradient-to-br ${stateColors[state]}`}
        animate={pulseAnimation[state]}
        transition={{
          duration: state === 'listening' ? 1 : 2,
          repeat: Infinity,
          ease: 'easeInOut',
        }}
      >
        <div className="orb-glow" />
      </motion.div>
    </div>
  );
};

export default VoiceOrb;
