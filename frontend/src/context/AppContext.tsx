import React, { createContext, useContext, useState } from 'react';

interface Analysis {
  id: number;
  text: string;
  results: any;
  timestamp: string;
}

interface AppContextType {
  analyses: Analysis[];
  addAnalysis: (analysis: Analysis) => void;
  loading: boolean;
  setLoading: (loading: boolean) => void;
  error: string | null;
  setError: (error: string | null) => void;
}

const AppContext = createContext<AppContextType | undefined>(undefined);

export function AppProvider({ children }: { children: React.ReactNode }) {
  const [analyses, setAnalyses] = useState<Analysis[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const addAnalysis = (analysis: Analysis) => {
    setAnalyses(prev => [...prev, analysis]);
  };

  return (
    <AppContext.Provider
      value={{
        analyses,
        addAnalysis,
        loading,
        setLoading,
        error,
        setError
      }}
    >
      {children}
    </AppContext.Provider>
  );
}

export function useApp() {
  const context = useContext(AppContext);
  if (context === undefined) {
    throw new Error('useApp must be used within an AppProvider');
  }
  return context;
}