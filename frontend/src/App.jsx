import React from 'react';
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom';
import Navbar from './components/Navbar';
import Footer from './components/Footer';
import { LanguageProvider } from './services/LanguageContext';
import HomePage from './pages/HomePage';
import NutritionEducationPage from './pages/NutritionEducationPage';
import HealthyFoodPlatePage from './pages/HealthyFoodPlatePage';
import FoodLearningGamesPage from './pages/FoodLearningGamesPage';
import WeeklyMealPlannerPage from './pages/WeeklyMealPlannerPage';
import ParentAwarenessPage from './pages/ParentAwarenessPage';
import WorkerDashboardPage from './pages/WorkerDashboardPage';

export default function App() {
  return (
    <LanguageProvider>
      <BrowserRouter basename={import.meta.env.BASE_URL} future={{ v7_startTransition: true, v7_relativeSplatPath: true }}>
        <Navbar />
        <main>
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/education" element={<NutritionEducationPage />} />
            <Route path="/plate" element={<HealthyFoodPlatePage />} />
            <Route path="/games" element={<FoodLearningGamesPage />} />
            <Route path="/planner" element={<WeeklyMealPlannerPage />} />
            <Route path="/parents" element={<ParentAwarenessPage />} />
            <Route path="/dashboard" element={<WorkerDashboardPage />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </main>
        <Footer />
      </BrowserRouter>
    </LanguageProvider>
  );
}
