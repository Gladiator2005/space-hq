import { useState } from "react";
import { useSpacexUpcoming, useSpacexPast, useSpacexRockets } from "@/hooks/useSpaceApi";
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

function Countdown({ dateUtc }: { dateUtc: string }) {
  const diff = new Date(dateUtc).getTime() - Date.now();
  if (diff < 0) return <span className="text-muted-foreground text-xs">Launched</span>;
  const d = Math.floor(diff / 86400000);
  const h = Math.floor((diff % 86400000) / 3600000);
  return <span className="text-xs font-mono text-primary">T-{d}d {h}h</span>;
}

function ExpandableCard({ children, header }: { children: React.ReactNode; header: React.ReactNode }) {
  const [open, setOpen] = useState(false);
  return (
    <GlassPanel hover className="cursor-pointer" onClick={() => setOpen(!open)}>
      {header}
      <AnimatePresence>
        {open && (
          <motion.div initial={{ height: 0, opacity: 0 }} animate={{ height: "auto", opacity: 1 }} exit={{ height: 0, opacity: 0 }} className="overflow-hidden">
            <div className="pt-3 border-t border-border/20 mt-3">{children}</div>
          </motion.div>
        )}
      </AnimatePresence>
    </GlassPanel>
  );
}

export default function SpacexPage() {
  const [tab, setTab] = useState("Upcoming");
  const upcoming = useSpacexUpcoming();
  const past = useSpacexPast();
  const rockets = useSpacexRockets();

  const now = Date.now();
  const futureOnly = (upcoming.data || []).filter((l: any) => new Date(l.date_utc).getTime() > now);
  const latestPast = [...(past.data || [])].reverse().slice(0, 10);

  const isError = upcoming.isError && past.isError && rockets.isError;
  if (isError) return <SignalLost />;

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-heading font-bold gradient-text">SpaceX Launch Tracker</h1>
      <Tabs active={tab} setActive={setTab} tabs={["Upcoming", "Past Launches", "Rockets"]} />

      {tab === "Upcoming" && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {futureOnly.slice(0, 8).map((l: any) => (
            <ExpandableCard key={l.id} header={
              <div className="flex justify-between items-start">
                <div>
                  <h3 className="font-heading font-semibold text-foreground">{l.name}</h3>
                  <p className="text-xs text-muted-foreground">Flight #{l.flight_number} · {new Date(l.date_utc).toLocaleDateString()}</p>
                </div>
                <Countdown dateUtc={l.date_utc} />
              </div>
            }>
              <p className="text-sm text-foreground/70">{l.details || "Details pending..."}</p>
              {l.links?.webcast && <a href={l.links.webcast} target="_blank" rel="noopener" className="text-xs text-primary mt-2 inline-block" onClick={e => e.stopPropagation()}>Watch Live →</a>}
            </ExpandableCard>
          ))}
          {!futureOnly.length && <p className="text-muted-foreground col-span-2">No upcoming launches found.</p>}
        </div>
      )}

      {tab === "Past Launches" && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {latestPast.map((l: any) => (
            <ExpandableCard key={l.id} header={
              <div className="flex justify-between items-start">
                <div className="flex items-center gap-2">
                  <span>{l.success === true ? "✅" : l.success === false ? "❌" : "❓"}</span>
                  <div>
                    <h3 className="font-heading font-semibold text-foreground">{l.name}</h3>
                    <p className="text-xs text-muted-foreground">#{l.flight_number} · {new Date(l.date_utc).toLocaleDateString()}</p>
                  </div>
                </div>
              </div>
            }>
              <p className="text-sm text-foreground/70 mb-2">{l.details || "No details available."}</p>
              {l.links?.patch?.small && <img src={l.links.patch.small} alt="patch" className="w-16 h-16 object-contain" />}
            </ExpandableCard>
          ))}
        </div>
      )}

      {tab === "Rockets" && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {(rockets.data || []).map((r: any) => (
            <ExpandableCard key={r.id} header={
              <div>
                <h3 className="font-heading font-semibold text-foreground">{r.name}</h3>
                <p className="text-xs text-muted-foreground">First flight: {r.first_flight} · Active: {r.active ? "Yes" : "No"}</p>
              </div>
            }>
              <p className="text-sm text-foreground/70 mb-3">{r.description}</p>
              <div className="grid grid-cols-2 gap-2 text-xs text-muted-foreground">
                <span>Success: {r.success_rate_pct}%</span>
                <span>Cost: ${(r.cost_per_launch / 1e6).toFixed(0)}M</span>
                <span>Height: {r.height?.meters}m</span>
                <span>Mass: {(r.mass?.kg / 1000).toFixed(0)}t</span>
              </div>
              {r.flickr_images?.[0] && <img src={r.flickr_images[0]} alt={r.name} className="w-full h-40 object-cover rounded-lg mt-3" />}
            </ExpandableCard>
          ))}
        </div>
      )}
    </div>
  );
}
