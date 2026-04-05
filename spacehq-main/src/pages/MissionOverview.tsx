import { useMemo } from "react";
import { useApod, useNeo, useSpacexUpcoming, useSpacexPast } from "@/hooks/useSpaceApi";
import KpiCard from "@/components/KpiCard";
import GlassPanel from "@/components/GlassPanel";
import SignalLost from "@/components/SignalLost";
import {
  BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer,
  ScatterChart, Scatter, AreaChart, Area, CartesianGrid,
} from "recharts";

function getDateRange() {
  const end = new Date();
  const start = new Date();
  start.setDate(end.getDate() - 7);
  return {
    start: start.toISOString().split("T")[0],
    end: end.toISOString().split("T")[0],
  };
}

const chartTooltipStyle = { backgroundColor: "rgba(15,12,41,0.9)", border: "1px solid rgba(255,255,255,0.1)", borderRadius: 12, color: "#e0e0ff" };

export default function MissionOverview() {
  const range = useMemo(getDateRange, []);
  const apod = useApod();
  const neo = useNeo(range.start, range.end);
  const upcoming = useSpacexUpcoming();
  const past = useSpacexPast();

  const neoData = neo.data?.near_earth_objects || {};
  const allNeos = Object.values(neoData).flat() as any[];
  const hazardous = allNeos.filter((n: any) => n.is_potentially_hazardous_asteroid);
  const closest = allNeos.length
    ? Math.min(...allNeos.map((n: any) => parseFloat(n.close_approach_data?.[0]?.miss_distance?.kilometers || "999999999"))).toFixed(0)
    : "—";

  const upcomingLaunches = upcoming.data || [];
  const pastLaunches = past.data || [];
  const now = Date.now();
  const futureOnly = upcomingLaunches.filter((l: any) => new Date(l.date_utc).getTime() > now);
  const nextLaunchDays = futureOnly.length
    ? Math.ceil((new Date(futureOnly[0].date_utc).getTime() - now) / 86400000)
    : "—";
  const successRate = pastLaunches.length
    ? ((pastLaunches.filter((l: any) => l.success).length / pastLaunches.length) * 100).toFixed(1)
    : "—";

  // Bar chart: safe vs hazardous per day
  const barData = Object.entries(neoData).map(([date, objs]: [string, any]) => ({
    date: date.slice(5),
    safe: objs.filter((n: any) => !n.is_potentially_hazardous_asteroid).length,
    hazardous: objs.filter((n: any) => n.is_potentially_hazardous_asteroid).length,
  })).sort((a, b) => a.date.localeCompare(b.date));

  // Size distribution
  const sizeBuckets = [
    { name: "<50m", count: 0 }, { name: "50-100m", count: 0 },
    { name: "100-200m", count: 0 }, { name: "200-500m", count: 0 }, { name: "500m+", count: 0 },
  ];
  allNeos.forEach((n: any) => {
    const d = parseFloat(n.estimated_diameter?.meters?.estimated_diameter_max || "0");
    if (d < 50) sizeBuckets[0].count++;
    else if (d < 100) sizeBuckets[1].count++;
    else if (d < 200) sizeBuckets[2].count++;
    else if (d < 500) sizeBuckets[3].count++;
    else sizeBuckets[4].count++;
  });

  // Scatter: velocity vs miss distance
  const scatterData = allNeos.slice(0, 50).map((n: any) => ({
    velocity: parseFloat(n.close_approach_data?.[0]?.relative_velocity?.kilometers_per_hour || "0"),
    distance: parseFloat(n.close_approach_data?.[0]?.miss_distance?.kilometers || "0") / 1e6,
    hazardous: n.is_potentially_hazardous_asteroid,
    diameter: parseFloat(n.estimated_diameter?.meters?.estimated_diameter_max || "10"),
    name: n.name,
  }));

  // Launches per year
  const yearCounts: Record<string, number> = {};
  pastLaunches.forEach((l: any) => {
    const y = new Date(l.date_utc).getFullYear().toString();
    yearCounts[y] = (yearCounts[y] || 0) + 1;
  });
  const areaData = Object.entries(yearCounts).map(([year, count]) => ({ year, count })).sort((a, b) => a.year.localeCompare(b.year));

  if (neo.isError && upcoming.isError) return <SignalLost />;

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-heading font-bold gradient-text">Mission Overview</h1>

      {/* KPI Row */}
      <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
        <KpiCard icon="☄️" value={allNeos.length || "—"} label="Asteroids (7d)" delay={0} />
        <KpiCard icon="⚠️" value={hazardous.length || "0"} label="Hazardous" delay={0.05} />
        <KpiCard icon="📏" value={closest === "999999999" ? "—" : `${(Number(closest) / 1e6).toFixed(1)}M km`} label="Closest Approach" delay={0.1} />
        <KpiCard icon="⏱️" value={nextLaunchDays} label="Days to Launch" delay={0.15} />
        <KpiCard icon="🚀" value={pastLaunches.length || "—"} label="SpaceX Flights" delay={0.2} />
        <KpiCard icon="📸" value={apod.data?.title?.slice(0, 18) || "—"} label="Today's APOD" delay={0.25} />
      </div>

      {/* Row 2 */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <GlassPanel className="lg:col-span-2" delay={0.3}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">Safe vs Hazardous Asteroids (7 Days)</h3>
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={barData}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
              <XAxis dataKey="date" tick={{ fill: "#8888aa", fontSize: 11 }} />
              <YAxis tick={{ fill: "#8888aa", fontSize: 11 }} />
              <Tooltip contentStyle={chartTooltipStyle} />
              <Bar dataKey="safe" stackId="a" fill="#667eea" radius={[4, 4, 0, 0]} />
              <Bar dataKey="hazardous" stackId="a" fill="#ff6b6b" radius={[4, 4, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </GlassPanel>
        <GlassPanel delay={0.35}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">SpaceX Success Rate</h3>
          <div className="flex flex-col items-center justify-center h-[200px]">
            <div className="relative w-36 h-36">
              <svg viewBox="0 0 36 36" className="w-full h-full -rotate-90">
                <circle cx="18" cy="18" r="15.5" fill="none" stroke="rgba(255,255,255,0.05)" strokeWidth="3" />
                <circle cx="18" cy="18" r="15.5" fill="none" stroke="url(#grad)" strokeWidth="3"
                  strokeDasharray={`${Number(successRate) || 0} ${100 - (Number(successRate) || 0)}`} strokeLinecap="round" />
                <defs><linearGradient id="grad" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#667eea" /><stop offset="100%" stopColor="#f093fb" /></linearGradient></defs>
              </svg>
              <span className="absolute inset-0 flex items-center justify-center text-2xl font-heading font-bold gradient-text">{successRate}%</span>
            </div>
          </div>
        </GlassPanel>
      </div>

      {/* Row 3 */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <GlassPanel delay={0.4}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">Asteroid Size Distribution</h3>
          <ResponsiveContainer width="100%" height={200}>
            <BarChart data={sizeBuckets}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
              <XAxis dataKey="name" tick={{ fill: "#8888aa", fontSize: 11 }} />
              <YAxis tick={{ fill: "#8888aa", fontSize: 11 }} />
              <Tooltip contentStyle={chartTooltipStyle} />
              <Bar dataKey="count" fill="#764ba2" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </GlassPanel>
        <GlassPanel delay={0.45}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">Upcoming Launches</h3>
          <div className="overflow-x-auto">
            <table className="w-full text-xs">
              <thead><tr className="text-muted-foreground border-b border-border/30">
                <th className="text-left py-2">Mission</th><th className="text-left py-2">Date</th><th className="text-left py-2">Flight #</th>
              </tr></thead>
              <tbody>
                {futureOnly.slice(0, 6).map((l: any) => (
                  <tr key={l.id} className="border-b border-border/10">
                    <td className="py-2 text-foreground">{l.name}</td>
                    <td className="py-2 text-muted-foreground">{new Date(l.date_utc).toLocaleDateString()}</td>
                    <td className="py-2 text-muted-foreground">#{l.flight_number}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </GlassPanel>
      </div>

      {/* Row 4 */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <GlassPanel delay={0.5}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">NEO Velocity vs Distance</h3>
          <ResponsiveContainer width="100%" height={200}>
            <ScatterChart>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
              <XAxis type="number" dataKey="distance" name="Distance (M km)" tick={{ fill: "#8888aa", fontSize: 10 }} />
              <YAxis type="number" dataKey="velocity" name="Velocity (km/h)" tick={{ fill: "#8888aa", fontSize: 10 }} />
              <Tooltip contentStyle={chartTooltipStyle} />
              <Scatter data={scatterData.filter(d => !d.hazardous)} fill="#667eea" opacity={0.7} />
              <Scatter data={scatterData.filter(d => d.hazardous)} fill="#ff6b6b" opacity={0.9} />
            </ScatterChart>
          </ResponsiveContainer>
        </GlassPanel>
        <GlassPanel delay={0.55}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">SpaceX Launches per Year</h3>
          <ResponsiveContainer width="100%" height={200}>
            <AreaChart data={areaData}>
              <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
              <XAxis dataKey="year" tick={{ fill: "#8888aa", fontSize: 10 }} />
              <YAxis tick={{ fill: "#8888aa", fontSize: 10 }} />
              <Tooltip contentStyle={chartTooltipStyle} />
              <defs><linearGradient id="areaGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#667eea" stopOpacity={0.4} /><stop offset="100%" stopColor="#667eea" stopOpacity={0} /></linearGradient></defs>
              <Area type="monotone" dataKey="count" stroke="#667eea" fill="url(#areaGrad)" />
            </AreaChart>
          </ResponsiveContainer>
        </GlassPanel>
        <GlassPanel delay={0.6}>
          <h3 className="text-sm font-heading font-semibold text-muted-foreground mb-3">Today's APOD</h3>
          {apod.data?.url ? (
            <img src={apod.data.url} alt={apod.data.title} className="w-full h-[180px] object-cover rounded-lg" />
          ) : (
            <div className="w-full h-[180px] rounded-lg bg-muted/20 flex items-center justify-center text-muted-foreground text-sm">Loading...</div>
          )}
          <p className="text-xs text-muted-foreground mt-2 truncate">{apod.data?.title}</p>
        </GlassPanel>
      </div>
    </div>
  );
}
