import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import { Toaster as Sonner } from "@/components/ui/sonner";
import { Toaster } from "@/components/ui/toaster";
import { TooltipProvider } from "@/components/ui/tooltip";
import DashboardLayout from "@/components/DashboardLayout";
import MissionOverview from "@/pages/MissionOverview";
import ApodPage from "@/pages/ApodPage";
import NeoPage from "@/pages/NeoPage";
import SpacexPage from "@/pages/SpacexPage";
import BharatPage from "@/pages/BharatPage";
import AssistantPage from "@/pages/AssistantPage";
import NotFound from "@/pages/NotFound";

const queryClient = new QueryClient();

const App = () => (
  <QueryClientProvider client={queryClient}>
    <TooltipProvider>
      <Toaster />
      <Sonner />
      <BrowserRouter>
        <Routes>
          <Route element={<DashboardLayout />}>
            <Route path="/" element={<MissionOverview />} />
            <Route path="/apod" element={<ApodPage />} />
            <Route path="/neo" element={<NeoPage />} />
            <Route path="/spacex" element={<SpacexPage />} />
            <Route path="/bharat" element={<BharatPage />} />
            <Route path="/assistant" element={<AssistantPage />} />
          </Route>
          <Route path="*" element={<NotFound />} />
        </Routes>
      </BrowserRouter>
    </TooltipProvider>
  </QueryClientProvider>
);

export default App;
