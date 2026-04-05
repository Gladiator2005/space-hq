import { useState } from "react";
import { useIsroLaunches, useGlobalLaunches } from "@/hooks/useSpaceApi";
import GlassPanel from "@/components/GlassPanel";
import SignalLost from "@/components/SignalLost";
import { motion, AnimatePresence } from "framer-motion";

function Tabs({ active, setActive, tabs }: { active: string; setActive: (t: string) => void; tabs: string[] }) {
  return (
    <div className="flex gap-1 glass-panel p-1 w-fit">
      {tabs.map(t => (
        <button key={t} onClick={() => setActive(t)}
          className={`px-4 py-2 text-sm rounded-lg transition-all ${active === t ? "bg-primary/20 text-primary font-medium" : "text-muted-foreground hover:text-foreground"}`}>
          {t}
        </button>
      ))}
    </div>
  );
}

function agencyColor(name: string) {
  const n = name?.toLowerCase() || "";
  if (n.includes("isro")) return "rgba(255,153,51,0.2)";
  if (n.includes("nasa")) return "rgba(102,126,234,0.2)";
  if (n.includes("spacex")) return "rgba(160,160,180,0.2)";
  return "rgba(118,75,162,0.2)";
}

export default function BharatPage() {
  const [tab, setTab] = useState("🇮🇳 ISRO");
  const isro = useIsroLaunches();
  const global = useGlobalLaunches();

  if (isro.isError && global.isError) return <SignalLost />;

  const isroResults = isro.data?.results || [];
  const globalResults = global.data?.results || [];

  // Collect infographic URLs
  const infographics = [...isroResults, ...globalResults]
    .flatMap((l: any) => l.infographic ? [{ url: l.infographic, name: l.name }] : [])
    .slice(0, 8);

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-heading font-bold gradient-text">Bharat & Global Space</h1>
      <Tabs active={tab} setActive={setTab} tabs={["🇮🇳 ISRO", "🌐 Global", "📊 Infographics"]} />

      {tab === "🇮🇳 ISRO" && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {isro.isLoading && <p className="text-muted-foreground animate-pulse col-span-2">Contacting Sriharikota...</p>}
          {isroResults.map((l: any) => (
            <MissionCard key={l.id} launch={l} badgeStyle={{ background: "rgba(255,153,51,0.2)", color: "#ff9933" }} badgeText="ISRO" />
          ))}
        </div>
      )}

      {tab === "🌐 Global" && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {global.isLoading && <p className="text-muted-foreground animate-pulse col-span-2">Scanning global pads...</p>}
          {globalResults.map((l: any) => {
            const agency = l.launch_service_provider?.name || "Unknown";
            return (
              <MissionCard key={l.id} launch={l}
                badgeStyle={{ background: agencyColor(agency), color: "#ccc" }}
                badgeText={agency} />
            );
          })}
        </div>
      )}

      {tab === "📊 Infographics" && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {infographics.length === 0 && <p className="text-muted-foreground col-span-2">No infographics available at this time.</p>}
          {infographics.map((ig, i) => (
            <GlassPanel key={i} delay={i * 0.05}>
              <img src={ig.url} alt={ig.name} className="w-full rounded-lg" loading="lazy" />
              <p className="text-xs text-muted-foreground mt-2">{ig.name}</p>
            </GlassPanel>
          ))}
        </div>
      )}
    </div>
  );
}

function MissionCard({ launch, badgeStyle, badgeText }: { launch: any; badgeStyle: React.CSSProperties; badgeText: string }) {
  const [open, setOpen] = useState(false);
  const mission = launch.mission;
  return (
    <GlassPanel hover className="cursor-pointer" onClick={() => setOpen(!open)}>
      <div className="flex justify-between items-start">
        <div>
          <div className="flex items-center gap-2 mb-1">
            <span className="text-xs px-2 py-0.5 rounded-full font-medium" style={badgeStyle}>{badgeText}</span>
          </div>
          <h3 className="font-heading font-semibold text-foreground">{launch.name}</h3>
          <p className="text-xs text-muted-foreground">{launch.net ? new Date(launch.net).toLocaleDateString() : "TBD"}</p>
        </div>
        {launch.image && <img src={launch.image} alt="" className="w-12 h-12 rounded-lg object-cover ml-2" />}
      </div>
      <AnimatePresence>
        {open && (
          <motion.div initial={{ height: 0, opacity: 0 }} animate={{ height: "auto", opacity: 1 }} exit={{ height: 0, opacity: 0 }} className="overflow-hidden">
            <div className="pt-3 border-t border-border/20 mt-3 text-sm text-foreground/70">
              {mission?.description || launch.name}
              {launch.pad?.location?.name && <p className="text-xs text-muted-foreground mt-2">📍 {launch.pad.location.name}</p>}
              {launch.rocket?.configuration?.name && <p className="text-xs text-muted-foreground">🚀 {launch.rocket.configuration.name}</p>}
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </GlassPanel>
  );
}
